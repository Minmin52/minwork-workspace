"""Verify sub-workspace tool scoping inside the ai-env Git repo on Codex and Antigravity."""

import json
import os
from pathlib import Path
from queue import Queue
import shutil
import subprocess
import tempfile
import threading
import time


AI_ENV = Path(__file__).resolve().parents[1]
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PREFIX = "subscope-"


def write(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(contents, encoding="utf-8")


def write_skill(directory, name):
    write(
        directory / "SKILL.md",
        f"---\nname: {name}\ndescription: Test scope of {name}.\n---\n\nReport active fixture.\n",
    )


def fixture_tools(directory, label):
    skill_name = PREFIX + label + "-skill"
    plugin_name = PREFIX + label + "-plugin"
    skill = directory / skill_name
    plugin = directory / plugin_name
    write_skill(skill, skill_name)
    write(
        plugin / "plugin.json",
        json.dumps({"$schema": SCHEMA, "name": plugin_name, "version": "1.0.0",
                    "description": f"Fixture for {label}."}),
    )
    write_skill(plugin / "skills" / (PREFIX + label + "-bundled"), PREFIX + label + "-bundled")
    return skill, plugin


def run(args, cwd, env, succeeds=True):
    result = subprocess.run(
        [str(arg) for arg in args], cwd=cwd, env=env, stdin=subprocess.DEVNULL,
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30,
    )
    if (result.returncode == 0) != succeeds:
        raise AssertionError(f"{args} exited {result.returncode}\n{result.stdout}\n{result.stderr}")
    return result.stdout + result.stderr


class Rpc:
    def __init__(self, args, cwd, env):
        self.args, self.cwd, self.env = args, cwd, env
        self.lines = Queue()
        self.last_id = 0
        self.events = []

    def __enter__(self):
        self.process = subprocess.Popen(
            self.args, cwd=self.cwd, env=self.env, stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
            encoding="utf-8", errors="replace",
        )
        self.reader = threading.Thread(target=self.read_lines, daemon=True)
        self.reader.start()
        return self

    def read_lines(self):
        for line in self.process.stdout:
            try:
                self.lines.put(json.loads(line))
            except ValueError:
                continue

    def __exit__(self, *_):
        self.process.stdin.close()
        try:
            self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.process.terminate()
            self.process.wait(timeout=5)
        finally:
            self.process.stdout.close()
            self.reader.join(timeout=2)

    def send(self, method, params, identifier=None):
        message = {"jsonrpc": "2.0", "method": method, "params": params}
        if identifier is not None:
            message["id"] = identifier
        self.process.stdin.write(json.dumps(message) + "\n")
        self.process.stdin.flush()

    def call(self, method, params):
        self.last_id += 1
        self.send(method, params, self.last_id)
        limit = time.monotonic() + 20
        while time.monotonic() < limit:
            message = self.lines.get(timeout=max(0.1, limit - time.monotonic()))
            if message.get("id") == self.last_id:
                if "error" in message:
                    raise AssertionError(f"{method}: {message['error']}")
                return message["result"]
            self.events.append(message)
        raise AssertionError(f"Timed out waiting for {method}")

    def available_commands(self, session_id):
        def extract(message):
            params = message.get("params", {})
            update = params.get("update", {})
            if params.get("sessionId") == session_id and update.get("sessionUpdate") == "available_commands_update":
                return {command["name"] for command in update["availableCommands"]}
            return None

        for event in self.events:
            result = extract(event)
            if result is not None:
                return result
        limit = time.monotonic() + 15
        while time.monotonic() < limit:
            result = extract(self.lines.get(timeout=max(0.1, limit - time.monotonic())))
            if result is not None:
                return result
        raise AssertionError(f"No available commands for session {session_id}")


def expected(extra_labels):
    labels = {"common"} | set(extra_labels)
    skills = {PREFIX + label + suffix for label in labels for suffix in ("-skill", "-bundled")}
    plugins = {PREFIX + label + "-plugin" for label in labels}
    return skills, plugins


def check_codex(targets, env, cwd):
    codex_exe = shutil.which("codex")
    with Rpc([codex_exe, "app-server"], cwd, env) as server:
        server.call("initialize", {
            "clientInfo": {"name": "ai-env-subscope-test", "version": "1"},
            "capabilities": {"experimentalApi": True},
        })
        server.send("initialized", {})
        for name, path, extra in targets:
            server.call("thread/start", {"cwd": str(path), "ephemeral": True})
            skills = server.call("skills/list", {"cwds": [str(path)], "forceReload": True})
            expected_skills, expected_plugins = expected(extra)
            names = {s["name"].rsplit(":", 1)[-1] for row in skills["data"] for s in row["skills"] if s["enabled"]}
            got_skills = {n for n in names if n.startswith(PREFIX)}
            assert got_skills == expected_skills, f"Codex {name} skills mismatch: got={got_skills} want={expected_skills}"
            market = server.call("plugin/list", {"cwds": [str(path)]})
            got_plugins = {
                p["name"] for m in market["marketplaces"] for p in m["plugins"]
                if p["installed"] and p["enabled"] and p["name"].startswith(PREFIX)
            }
            assert got_plugins == expected_plugins, f"Codex {name} plugins mismatch: got={got_plugins} want={expected_plugins}"
            print(f"Codex {name}: skills={sorted(got_skills)} plugins={sorted(got_plugins)}")


def check_antigravity(targets, env, cwd):
    agy_exe = shutil.which("agy")
    with Rpc([agy_exe, "acp", "--disable-telemetry", "--process-per-session"], cwd, env) as server:
        server.call("initialize", {
            "protocolVersion": 1, "clientCapabilities": {},
            "clientInfo": {"name": "ai-env-subscope-test", "version": "1"},
        })
        server.call("authenticate", {"methodId": "gemini-api-key"})
        for name, path, extra in targets:
            session = server.call("session/new", {"cwd": str(path), "mcpServers": []})
            names = {n.rsplit(":", 1)[-1] for n in server.available_commands(session["sessionId"])}
            expected_skills, _ = expected(extra)
            got_skills = {n for n in names if n.startswith(PREFIX)}
            assert got_skills == expected_skills, f"Antigravity {name} commands mismatch: got={got_skills} want={expected_skills}"
            print(f"Antigravity {name}: commands={sorted(got_skills)}")
            server.call("session/close", {"sessionId": session["sessionId"]})


def main():
    with tempfile.TemporaryDirectory(prefix="ai-env-subscope-", dir=AI_ENV.parent) as scratch:
        scratch = Path(scratch)
        profile = scratch / "profile"
        codex = profile / ".codex"
        agy = profile / ".gemini" / "antigravity-cli"
        env = os.environ.copy()
        for key in ("OPENAI_API_KEY", "GOOGLE_API_KEY", "AGY_ADC_AUTH", "CHATGPT_ACCESS_TOKEN"):
            env.pop(key, None)
        env.update(
            USERPROFILE=str(profile), CODEX_HOME=str(codex),
            APPDATA=str(profile / "AppData/Roaming"), LOCALAPPDATA=str(profile / "AppData/Local"),
            GEMINI_API_KEY="local-scope-fixture", GOOGLE_GEMINI_BASE_URL="http://127.0.0.1:1",
        )
        write(agy / "settings.json", '{"modelProvider":"gemini"}')

        home = scratch / "ai-env"
        home.mkdir()
        for folder in ("scripts", "core", "pilot", ".ai-env"):
            shutil.copytree(AI_ENV / folder, home / folder, ignore=shutil.ignore_patterns("runtime"))
        run(["git", "init", "-q", "-b", "main"], home, env)
        write(home / "AGENTS.md", "# Disposable ai-env root\n")

        sub = home / "sub-studio"
        sub.mkdir()
        write(sub / "AGENTS.md", "# Disposable sub-studio\n")

        repo_b = scratch / "repo-b"
        repo_b.mkdir()
        run(["git", "init", "-q", "-b", "main"], repo_b, env)
        write(repo_b / "AGENTS.md", "# Disposable sibling repo\n")

        trust = "".join(
            f'[projects.{json.dumps(str(p))}]\ntrust_level = "trusted"\n'
            for p in (home, sub, repo_b)
        )
        write(codex / "config.toml", trust)

        cmd = ["pwsh", "-NoProfile", "-NonInteractive", "-File", home / "scripts/env-repo.ps1"]
        common_skill, common_plugin = fixture_tools(scratch, "common")
        sub_skill, sub_plugin = fixture_tools(scratch, "sub")
        b_skill, b_plugin = fixture_tools(scratch, "b")

        run(cmd + ["Install", "-Client", "codex", "-Scope", "Common", "-SkillPath", common_skill, "-PluginPath", common_plugin], home, env)
        run(cmd + ["Install", "-Client", "codex", "-Scope", "Repo", "-Subworkspace", "-SkillPath", sub_skill, "-PluginPath", sub_plugin], sub, env)
        run(cmd + ["Install", "-Client", "codex", "-Scope", "Repo", "-SkillPath", b_skill, "-PluginPath", b_plugin], repo_b, env)

        # Auto-detection after initial -Subworkspace install must keep targeting sub-studio.
        for path in (home, sub, repo_b):
            run(cmd + ["Apply", "-Client", "antigravity"], path, env)
            run(cmd + ["Apply", "-Client", "codex"], path, env)

        # Confirm root and sub-studio maintain separate exclude blocks in ai-env/.git/info/exclude.
        exclude_text = (home / ".git/info/exclude").read_text(encoding="utf-8")
        assert "# BEGIN AI-ENV GENERATED TOOLS\n" in exclude_text or "# BEGIN AI-ENV GENERATED TOOLS\r\n" in exclude_text, exclude_text
        assert "# BEGIN AI-ENV GENERATED TOOLS: sub-studio" in exclude_text, exclude_text
        run(["git", "check-ignore", f".agents/skills/{common_skill.name}/SKILL.md"], home, env)
        run(["git", "check-ignore", f"sub-studio/.agents/skills/{sub_skill.name}/SKILL.md"], home, env)
        run(["git", "check-ignore", "sub-studio/.ai-env/runtime/skills.json"], home, env)
        run(["git", "check-ignore", "sub-studio/.codex/config.toml"], home, env)

        # Confirm no generated runtime files pollute git status.
        status_lines = run(["git", "status", "--porcelain"], home, env).splitlines()
        leaked = [ln for ln in status_lines if ".ai-env/runtime" in ln or ".agents/skills/" in ln or ".agents/plugins/" in ln or ".codex/config.toml" in ln]
        assert not leaked, f"Generated runtime files leaked into git status: {leaked}"

        targets = [
            ("ai-env-root", home, []),
            ("sub-studio", sub, ["sub"]),
            ("repo-b", repo_b, ["b"]),
        ]
        check_codex(targets, env, scratch)
        check_antigravity(targets, env, scratch)
        print("Sub-workspace scoping, exclude blocks, and client isolation checks passed.")


if __name__ == "__main__":
    main()
