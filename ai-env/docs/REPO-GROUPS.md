# Managing Common and Per-Repo Tools

Place one checkout of `ai-env` on each machine, for example `D:\Workspace\ai-env`. `ai-env` stores common tools. Each project remains its own Git repository and stores its own private tool group.

| Scope | Source committed to Git | When applied |
|---|---|---|
| Common | `.ai-env/shared.json` manifest and packages inside the `ai-env` checkout | Every repo that applies a group receives common tools. The starter set includes the `handoff-session` skill and the `repo-continuity` plugin. |
| Repo | `.ai-env/groups/<group>.json` manifest and packages inside the project repo | Only repos with this group receive private tools. If both layers use the same name, the repo copy wins for the active client. |

## Adding a skill or plugin

Before installing or capturing a new tool, answer: **common to all projects, or private to this repo?** `Install` and `Capture` prompt in the terminal when you omit `-Scope`. Agents in the repo also read the matching rule in `AGENTS.md` and ask before proceeding. If you installed a tool directly through a client UI, use `Capture` to record it in the selected manifest.

Run with PowerShell 7.2 or later. Run the commands below from the repo you want to manage, pointing to your `ai-env` checkout.

    $aiEnv = 'D:\Workspace\ai-env\scripts\env-repo.ps1'
    & $aiEnv Inventory -Client codex
    & $aiEnv Install -Client codex -SkillPath D:\Tools\review-repo
    & $aiEnv Install -Client antigravity -PluginPath D:\Tools\notes-plugin
    & $aiEnv Capture -Client codex -Plugin 'plugin-name@marketplace' -Scope Repo

`Install` accepts a skill folder containing `SKILL.md` or a plugin folder containing a manifest. `Capture` records an already-installed version. Prefix the ID with `repo:` when selecting a plugin applied at the repo level. Use `-Group` to select a private group other than `default`. `-Scope` applies to the entire command, so run two commands if you have both common and private items.

Commit the source manifests, reviewed packages, and project rules. Running `Capture` or `Install` with `-Publish` can commit and push just the newly written source files to upstream if local `HEAD` matches upstream. Preview with `-DryRun`. Application profiles and credentials stay machine-local.

## Syncing and opening a project

    & $aiEnv Apply -Client codex -PullHome -Pull
    & $aiEnv Apply -Client antigravity

- `Apply` merges common tools with the repo's selected group. `-PullHome` pulls the `ai-env` checkout, and `-Pull` pulls the current repo branch. Omit either flag if the checkout is already up to date.
- Both clients load skills from `.agents/skills/`. Codex uses the marketplace and `.codex/config.toml` of a trusted repo. `ai-env` stages packages in the Codex cache per checkout and plugin set, while the repo config controls plugin enablement. Antigravity loads plugins from `.agents/plugins/` in the repo. [Codex](https://developers.openai.com/plugins/build/plugins#enable-or-disable-a-plugin-for-a-repo), [Antigravity](https://antigravity.google/docs/customization-discovery/)
- Open a new session at the project root after `Apply`. With Antigravity CLI, open each repo separately. With ACP, run `agy acp --process-per-session`. On CLI 1.5.30, shared-process ACP mode can merge tools from sessions opened on the same server. [Antigravity ACP](https://antigravity.google/docs/ide/extensions/acp/#flags)
- If you move a global tool to repo scope, verify the repo copy first. Then disable or remove the global copy in that client. Tools you keep in the global profile stay globally scoped.

`Apply` tracks the folders it creates and removes managed copies when switching groups. It reports a conflict if it would overwrite a file or folder you created manually. Generated artifacts under `.ai-env/runtime`, tool folders created by `Apply`, and marked auto-generated config entries can be regenerated on the receiving machine. Repos that used an older `Capture` version may contain source skills directly in `.agents/skills`. To move such a skill into a toggleable group, re-record it with `Capture`, then review and move the old source out of the auto-loaded folder. Legacy plugins that only stored a marketplace ID must be re-captured with their installed package.

## Re-running the test suite

    python D:\Workspace\ai-env\tests\test_repo_scopes.py

The test creates two temporary Git repos and shares one test profile per client. It verifies the `A → B → A` sequence via the Codex App Server plugin and skill lists and the Antigravity ACP command list with isolated worker processes. Antigravity uses a test config pointing at loopback and opens sessions only to read the tool list.
