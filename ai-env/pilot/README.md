# Pilot: Testing a Tool Group on Codex and Antigravity

To use this set at repo scope, run `env-repo Apply` following the [common home and private groups guide](../docs/REPO-GROUPS.md). The direct install commands below are for testing installations in the client's application profile.

`repo-continuity` is a sample plugin for switching machines. `inspect-repo` determines the branch, commit, and local status. `resume-handoff` uses that result to compare the checkout against `.agents/HANDOFF.md` and identify the next step. Both skills live in the same Agent Plugins 1.0.0 package. The existing `handoff-session` skill in `core/skills/` is still used to write the note on the sending machine. [Codex format](https://developers.openai.com/plugins/build/plugins), [Antigravity format](https://antigravity.google/docs/build-plugins/)

## Install and verify

Run these commands from the `ai-env` root to install the pilot plugin into the CLI's current profile. You can choose one or both installed clients on the machine. Use the same reviewed checkout on both machines.

**Codex**

```powershell
codex plugin marketplace add (Resolve-Path .\pilot).Path
codex plugin add repo-continuity@ai-env-pilot --json
codex plugin list --marketplace ai-env-pilot --json
```

**Antigravity**

```powershell
agy plugin validate .\pilot\plugins\repo-continuity --strict
agy plugin install .\pilot\plugins\repo-continuity
agy plugin list --json
```

On the receiving machine, verify that the plugin is active and matches the sending machine's version. Open a new session in `ai-env`, use `inspect-repo`, then try `resume-handoff` with the repo's handoff note. Compare the branch, commit, and next step across both tools. On Codex, the CLI list verifies plugin status. On Antigravity, the JSON output also shows both loaded skills in the package. [Codex commands](https://learn.chatgpt.com/docs/cli/reference#codex-plugin), [Antigravity commands](https://antigravity.google/docs/marketplace/)

## Testing updates between two machines

1. On machine A, edit a skill, bump `version` in `pilot/plugins/repo-continuity/plugin.json`, then commit and push the reviewed changes to the `ai-env` Git remote.
2. On machine B, pull that commit and re-run `codex plugin add` or `agy plugin install`.
3. Verify the plugin list shows the new version. Open a new session and verify the skill uses the updated content. Acceptance requires both clients on machine B to run the same version and workflow from the selected commit.

We tested both CLIs with disposable profiles on one machine. Installation, pilot update, skill content comparison, and uninstallation all succeeded. See the [repo-scoped automated workflow](../docs/REPO-GROUPS.md) to capture the sample plugin into a group and apply it via Git. Final acceptance on two real machines requires invoking the skills inside a chat session.

**Remove pilot package**

```powershell
codex plugin remove repo-continuity@ai-env-pilot
codex plugin marketplace remove ai-env-pilot
agy plugin uninstall repo-continuity
```

## Adopting after the pilot

Keep `manifests/repos.json` as the repository catalog. When expanding, each workflow group should list its related repos, required plugins or skills, source and version, and supported clients. A plugin installed directly on machine A joins the shared group only after you record and commit its catalog entry. You can use the JSON output from both CLIs to reconcile the catalog with installed state, then apply changes on machine B.

Use the same package for skills that run on both clients. For platform-specific plugins or connectors, record the entry per client and verify sign-in on each machine. Git stores the selected version and group configuration, while tokens, accounts, and login state remain on the machine or in the designated secret store.
