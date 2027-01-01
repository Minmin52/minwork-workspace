"""Exercise two Git repos in the same disposable Codex and Antigravity profiles."""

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
PREFIX = "scope-fixture-"


def write(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(contents, encoding="utf-8")


def write_skill(directory, name):
    write(
        directory / "SKILL.md",
        f"---\nname: {name}\ndescription: Test the scope of {name}.\n---\n\nReport which fixture is active.\n",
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
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25,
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


def expected(repo_label):
    labels = {"common", repo_label}
    skills = {PREFIX + label + suffix for label in labels for suffix in ("-skill", "-bundled")}
    plugins = {PREFIX + label + "-plugin" for label in labels}
    return skills, plugins


def check_codex(repos, env, cwd):
    with Rpc(["codex", "app-server"], cwd, env) as server:
        server.call("initialize", {
            "clientInfo": {"name": "ai-env-scope-test", "version": "1"},
            "capabilities": {"experimentalApi": True},
        })
        server.send("initialized", {})
        for label in ("a", "b", "a"):
            path = str(repos[label])
            server.call("thread/start", {"cwd": path, "ephemeral": True})
            skills = server.call("skills/list", {"cwds": [path], "forceReload": True})
            expected_skills, plugins = expected(label)
            names = {s["name"].rsplit(":", 1)[-1] for row in skills["data"] for s in row["skills"] if s["enabled"]}
            assert {name for name in names if name.startswith(PREFIX)} == expected_skills, names
            market = server.call("plugin/list", {"cwds": [path]})
            installed = {p["name"] for m in market["marketplaces"] for p in m["plugins"]
                         if p["installed"] and p["enabled"] and p["name"].startswith(PREFIX)}
            assert installed == plugins, installed
            assert "handoff-session" in names and "resume-handoff" in names
            print(f"Codex {label}: common and private plugins and skills, sibling tools absent")


def check_antigravity(repos, env, cwd):
    with Rpc(["agy", "acp", "--disable-telemetry", "--process-per-session"], cwd, env) as server:
        server.call("initialize", {"protocolVersion": 1, "clientCapabilities": {},
                                   "clientInfo": {"name": "ai-env-scope-test", "version": "1"}})
        server.call("authenticate", {"methodId": "gemini-api-key"})
        for label in ("a", "b", "a"):
            session = server.call("session/new", {"cwd": str(repos[label]), "mcpServers": []})
            names = {name.rsplit(":", 1)[-1] for name in server.available_commands(session["sessionId"])}
            expected_skills, _ = expected(label)
            assert {name for name in names if name.startswith(PREFIX)} == expected_skills, names
            assert "handoff-session" in names and "resume-handoff" in names
            print(f"Antigravity {label}: common and private standalone and plugin skills, sibling tools absent")
            server.call("session/close", {"sessionId": session["sessionId"]})


def main():
    with tempfile.TemporaryDirectory(prefix="ai-env-scope-", dir=AI_ENV.parent) as scratch:
        scratch = Path(scratch)
        profile = scratch / "profile"
        codex = profile / ".codex"
        agy = profile / ".gemini" / "antigravity-cli"
        env = os.environ.copy()
        for key in ("OPENAI_API_KEY", "GOOGLE_API_KEY", "AGY_ADC_AUTH", "CHATGPT_ACCESS_TOKEN"):
            env.pop(key, None)
        env.update(USERPROFILE=str(profile), CODEX_HOME=str(codex), APPDATA=str(profile / "AppData/Roaming"),
                   LOCALAPPDATA=str(profile / "AppData/Local"), GEMINI_API_KEY="local-scope-fixture",
                   GOOGLE_GEMINI_BASE_URL="http://127.0.0.1:1")
        write(agy / "settings.json", '{"modelProvider":"gemini"}')
        home = scratch / "ai-env"
        home.mkdir()
        for folder in ("scripts", "core", "pilot", ".ai-env"):
            shutil.copytree(AI_ENV / folder, home / folder, ignore=shutil.ignore_patterns("runtime"))
        repos = {label: scratch / f"repo-{label}" for label in ("a", "b")}
        for repo in repos.values():
            repo.mkdir()
            run(["git", "init", "-q", "-b", "main"], repo, env)
            write(repo / "AGENTS.md", "# Existing project rules\n")
        config = "".join(f"[projects.{json.dumps(str(repo))}]\ntrust_level = \"trusted\"\n" for repo in repos.values())
        write(codex / "config.toml", config)
        codex_config = codex / "config.toml"
        original_config = codex_config.read_bytes()
        command = ["pwsh", "-NoProfile", "-NonInteractive", "-File", home / "scripts/env-repo.ps1"]
        common_skill, common_plugin = fixture_tools(scratch, "common")
        rejected = run(command + ["Install", "-Client", "codex", "-SkillPath", common_skill], repos["a"], env, succeeds=False)
        assert "-Scope Common or -Scope Repo" in rejected
        assert not (repos["a"] / ".ai-env").exists()
        run(command + ["Install", "-Client", "codex", "-Scope", "Common", "-SkillPath", common_skill,
                       "-PluginPath", common_plugin], repos["a"], env)
        assert (home / ".ai-env/skills" / common_skill.name / "SKILL.md").exists()
        for label, repo in repos.items():
            skill, plugin = fixture_tools(scratch, label)
            run(command + ["Install", "-Client", "codex", "-Scope", "Repo", "-SkillPath", skill,
                           "-PluginPath", plugin], repo, env)
            assert (repo / ".ai-env/skills" / skill.name / "SKILL.md").exists()
            assert not (home / ".ai-env/skills" / skill.name).exists()
            run(command + ["Apply", "-Client", "antigravity"], repo, env)
            run(command + ["Apply", "-Client", "codex"], repo, env)
            run(["git", "check-ignore", f".agents/skills/{skill.name}/SKILL.md"], repo, env)
            run(command + ["Capture", "-Client", "codex", "-Group", "archived", "-Scope", "Repo",
                           "-Plugin", "repo:" + plugin.name], repo, env)
            archived = json.loads((repo / ".ai-env/groups/archived.json").read_text(encoding="utf-8"))
            assert archived["plugins"][0]["id"] == plugin.name
            rules = (repo / "AGENTS.md").read_text(encoding="utf-8")
            assert rules.startswith("# Existing project rules") and rules.count("BEGIN AI-ENV TOOL SCOPE") == 1
        check_codex(repos, env, scratch)
        check_antigravity(repos, env, scratch)
        global_agy = run(["agy", "plugin", "list", "--json"], repos["a"], env)
        assert PREFIX not in global_agy and codex_config.read_bytes() == original_config
        write(repos["a"] / ".ai-env/groups/common-only.json", '{"schemaVersion":2,"skills":[],"plugins":[]}')
        for client in ("codex", "antigravity"):
            run(command + ["Apply", "-Client", client, "-Group", "common-only"], repos["a"], env)
        assert not (repos["a"] / ".agents/skills/scope-fixture-a-skill").exists()
        assert not (repos["a"] / ".agents/plugins/scope-fixture-a-plugin").exists()
        assert not (repos["a"] / ".ai-env/runtime/codex/scope-fixture-a-plugin").exists()
        assert (repos["b"] / ".agents/skills/scope-fixture-b-skill/SKILL.md").is_file()
        print("Scope choice, capture, repeat Apply, group switching, and global profile checks passed.")


if __name__ == "__main__":
    main()
