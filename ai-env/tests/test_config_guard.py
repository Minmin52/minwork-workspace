"""Regression tests for the env-sync renderer on two disposable Windows profiles."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / "scripts" / "render-configs.ps1"
BEGIN = "# BEGIN AI-ENV MANAGED MCP SERVERS"
END = "# END AI-ENV MANAGED MCP SERVERS"
MARKITDOWN = "markitdown"


def render(profile, *, dry_run=False, valid=True):
    codex, agy = profile / "codex", profile / "antigravity"
    env = dict(os.environ, USERPROFILE=str(profile), CODEX_HOME=str(codex))
    args = ["pwsh", "-NoProfile", "-File", str(RENDER), "-SkipSecrets",
            "-SkipCodexSkillsJunction", "-WorkspaceRoot", str(profile / "workspace"),
            "-AntigravityConfigDir", str(agy)]
    if dry_run:
        args.append("-DryRun")
    result = subprocess.run(args, env=env, text=True, encoding="utf-8",
                            errors="replace", capture_output=True, timeout=60)
    assert (result.returncode == 0) == valid, result.stdout + result.stderr
    return result.stdout + result.stderr


def main():
    with tempfile.TemporaryDirectory(prefix="ai-env-config-test-") as tmp:
        root = Path(tmp).resolve()
        a, b = root / "oaoa", root / "minwork"
        for profile in (a, b):
            (profile / "codex").mkdir(parents=True)
            (profile / "antigravity").mkdir()
        ac = a / "codex/config.toml"
        bc = b / "codex/config.toml"
        agy = a / "antigravity/mcp_config.json"
        local = (
            '# user settings\nmodel = "test-model"\n'
            '[mcp_servers.markitdown]\ncommand = "old-local-markitdown"\n'
            '[mcp_servers.markitdown.env]\nFAKE = "not-a-real-secret"\n'
            '[mcp_servers.local_only]\ncommand = "local-only"\n'
            '[projects."existing-project"]\ntrust_level = "untrusted"\n'
        )
        # Reproduce OaOa: legacy managed duplicate made the original invalid.
        generated = (f"\n{BEGIN}\n[mcp_servers.\"markitdown\"]\n"
                     f'command = "different-generated-command"\n{END}\n')
        ac.write_text(local + generated, encoding="utf-8")
        baseline = ac.read_bytes()
        bc.write_text('model = "other-model"\n', encoding="utf-8")
        agy.write_text(json.dumps({"mcpServers": {
            MARKITDOWN: {"command": "agy-local"},
            "other": {"command": "agy-other"}}, "localFlag": True}), encoding="utf-8")
        try:
            tomllib.loads(ac.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError:
            pass
        else:
            raise AssertionError("Expected startup failure from duplicate table")
        render(a, dry_run=True)
        assert ac.read_bytes() == baseline
        render(a)
        new = tomllib.loads(ac.read_text(encoding="utf-8"))
        assert new["model"] == "test-model"
        assert new["mcp_servers"][MARKITDOWN] == {
            "command": "old-local-markitdown", "env": {"FAKE": "not-a-real-secret"}}
        assert new["mcp_servers"]["local_only"]["command"] == "local-only"
        assert new["projects"]["existing-project"]["trust_level"] == "untrusted"
        assert len(new["mcp_servers"]) >= 2
        backups = list(ac.parent.glob("config.toml.ai-env-backup-*"))
        assert len(backups) == 1 and backups[0].read_bytes() == baseline
        fixed = ac.read_bytes()
        agy_doc = json.loads(agy.read_text(encoding="utf-8"))
        assert agy_doc["mcpServers"][MARKITDOWN]["command"] == "agy-local"
        assert agy_doc["mcpServers"]["other"]["command"] == "agy-other"
        assert agy_doc["localFlag"] is True
        assert MARKITDOWN not in json.loads((agy.parent / ".ai-env-managed-mcp.json").read_text(encoding="utf-8"))
        render(a)
        assert ac.read_bytes() == fixed
        assert len(list(ac.parent.glob("config.toml.ai-env-backup-*"))) == 1
        assert json.loads(agy.read_text(encoding="utf-8")) == agy_doc
        render(b)
        other = tomllib.loads(bc.read_text(encoding="utf-8"))
        assert other["model"] == "other-model"
        assert other["mcp_servers"][MARKITDOWN]["command"] != "old-local-markitdown"
        assert "local_only" not in other["mcp_servers"]
        # A nested-only local table can combine with a generated parent in valid
        # TOML. Preserve the whole local server, not a mix of the two profiles.
        bc.write_text('[mcp_servers.markitdown.env]\nFAKE = "only-local"\n',
                      encoding="utf-8")
        render(b)
        nested = tomllib.loads(bc.read_text(encoding="utf-8"))
        assert nested["mcp_servers"][MARKITDOWN] == {"env": {"FAKE": "only-local"}}
        bc.write_text('[mcp_servers."markitdown"]\nenabled = false\n',
                      encoding="utf-8")
        render(b)
        disabled = tomllib.loads(bc.read_text(encoding="utf-8"))
        assert disabled["mcp_servers"][MARKITDOWN] == {"enabled": False}
        assert not (a / ".codex/config.toml").exists()
        assert not (b / ".codex/config.toml").exists()
        malformed = b'config_a = 1\nconfig_a = 2\n'
        bc.write_bytes(malformed)
        render(b, valid=False)
        assert bc.read_bytes() == malformed
        print("PASS: duplicate repair, local precedence, two profiles, dry-run, idempotence, backup, nested/disabled local entries, custom CODEX_HOME, invalid input protection")


if __name__ == "__main__":
    main()
