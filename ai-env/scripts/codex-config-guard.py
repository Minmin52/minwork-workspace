"""Reconcile Codex MCP tables and validate TOML before replacing a local config."""
import argparse
import copy
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import tomllib

BEGIN = "# BEGIN AI-ENV MANAGED MCP SERVERS"
END = "# END AI-ENV MANAGED MCP SERVERS"


def split_managed(text):
    lines = text.splitlines(keepends=True)
    starts = [i for i, line in enumerate(lines) if line.strip() == BEGIN]
    ends = [i for i, line in enumerate(lines) if line.strip() == END]
    if not starts and not ends:
        return text, "", ""
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise ValueError("Invalid managed MCP markers")
    a, b = starts[0], ends[0]
    return "".join(lines[:a]), "".join(lines[a:b+1]), "".join(lines[b+1:])


def mcp_map(doc):
    servers = doc.get("mcp_servers", {})
    if not isinstance(servers, dict):
        raise ValueError("Invalid MCP server map")
    return servers


def reconcile(text, managed, trusted):
    before, old, after = split_managed(text)
    # The old generated block may be invalid because a local ID collided with it.
    # Parse local content independently; never discard a malformed local setting.
    local = tomllib.loads(before + after)
    new = tomllib.loads(managed)
    if set(new) - {"mcp_servers"}:
        raise ValueError("Unexpected generated TOML keys")
    local_servers, shared_servers = mcp_map(local), mcp_map(new)
    duplicates = sorted(local_servers.keys() & shared_servers.keys())

    keep = []
    skip = False
    for line in managed.splitlines(keepends=True):
        stripped = line.strip()
        if stripped in (BEGIN, END):
            skip = False
        elif stripped.startswith("[mcp_servers."):
            # Parse the generated header rather than comparing its quoted spelling.
            header = tomllib.loads(stripped)
            names = list(mcp_map(header))
            if len(names) != 1:
                raise ValueError("Invalid generated MCP header")
            skip = names[0] in duplicates
        if not skip:
            keep.append(line)
    filtered = "".join(keep).rstrip() + "\n"
    expected = copy.deepcopy(local)
    if shared_servers:
        expected.setdefault("mcp_servers", {}).update(
            {k: v for k, v in shared_servers.items() if k not in local_servers}
        )
    if old:
        candidate = before + filtered + after
    else:
        candidate = before.rstrip() + ("\n\n" if before.strip() else "") + filtered

    # Use semantic keys: both TOML basic and literal quoting resolve to the same path.
    added = 0
    projects = local.get("projects", {})
    if not isinstance(projects, dict):
        raise ValueError("Invalid project map")
    for path in dict.fromkeys(trusted):
        if path not in projects:
            candidate = candidate.rstrip() + "\n\n[projects." + json.dumps(path, ensure_ascii=False) + "]\ntrust_level = \"trusted\"\n"
            expected.setdefault("projects", {})[path] = {"trust_level": "trusted"}
            added += 1

    # Semantic equivalence protects every non-managed setting, including nested env.
    # Validation also catches unsupported TOML shapes (e.g. closed inline tables).
    parsed = tomllib.loads(candidate)
    if parsed != expected:
        raise ValueError("Generated config would change machine-local settings")
    return candidate, duplicates, added


def run(config, template, payload, dry_run=False):
    prior = config.read_bytes() if config.exists() else None
    source = prior if prior is not None else template.read_bytes() if template.exists() else b""
    text = source.decode("utf-8")
    result, duplicates, added = reconcile(text, payload["managed"], payload["trusted"])
    desired = result.encode("utf-8")
    if duplicates:
        print("[Warning] Retained machine-local Codex MCP ID(s):", json.dumps(duplicates))
    if dry_run:
        print("[DryRun] Codex TOML candidate valid; no config written.")
        return
    if desired == prior:
        print("[OK] Codex TOML already valid and unchanged.")
        return
    config.parent.mkdir(parents=True, exist_ok=True)
    current = config.read_bytes() if config.exists() else None
    if current != prior:
        raise ValueError("Config changed during rendering")
    if prior is not None:
        # A backup is local only and can contain credentials. Never commit it.
        backup = config.with_name(config.name + ".ai-env-backup-" + str(time.time_ns()))
        with backup.open("xb") as f:
            f.write(prior)
        shutil.copystat(config, backup)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=config.parent, prefix=".ai-env-config-", suffix=".tmp", delete=False) as f:
            tmp = Path(f.name)
            f.write(desired)
            f.flush()
            os.fsync(f.fileno())
        if prior is not None:
            shutil.copystat(config, tmp)
        if (config.read_bytes() if config.exists() else None) != prior:
            raise ValueError("Config changed before replacement")
        os.replace(tmp, config)
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()
    print("[OK] Validated and atomically replaced Codex config.toml; local settings preserved.")
    if added:
        print(f"[OK] Added {added} missing project trust entry/entries.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--template", required=True, type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        run(args.config, args.template, json.loads(sys.stdin.buffer.read().decode("utf-8")), args.dry_run)
    except Exception as exc:
        # Never print TOML contents, exception strings, credentials, or secret values.
        print(f"[Error] Codex config guard failed ({type(exc).__name__}); existing config was not replaced.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
