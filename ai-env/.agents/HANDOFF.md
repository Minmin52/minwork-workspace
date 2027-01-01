# Session Handoff

- **Updated:** 2027-01-01 23:18 +07:00
- **Machine:** `minwork` (`LAPTOP-2HUQ91U3`)
- **Agent:** Antigravity
- **Branch:** `main`
- **Base commit:** `a15695c`
- **Tool group:** `default` (Common `handoff-session`, `asd-ste100`, `workspace-harness`, `repo-continuity`)

## Goal

See [GOAL.md](../GOAL.md). Run `ai-env` and the Home-Repo AI Harness in single-machine `minwork` mode at `H:\My Drive\WORKSPACE`. Share with another machine later via GitHub or portable packaging (`scripts/env-pack.ps1`) without live two-machine sync.

## Active State & Verification

- Renamed all `vanvucao` and `vanvu` references to `minwork` across `ai-env` and enrolled repos (`business-library`, `finance`, `general-english`, `markets`, `sales`).
- Configured `config.json`, `manifests/packages.json`, `core/rules/AGENTS.md`, and `core/memory/MEMORY.md` for single-machine `minwork` mode (Tailscale and Syncthing moved to optional).
- Verified `harness.cli check --repo all` (`8/8` passed, `0` issues), `verify-math` (`PASS`), `agy plugin validate --strict` (`5/5` passed), and live Antigravity CLI ACP scope isolation (`ai-env` -> `coach-studio` -> `ai-env`).
- Added portable workspace packaging script `scripts/env-pack.ps1` (excludes secrets, `.env`, caches, and virtualenvs).

## Open Issues

- Install PowerShell 7 (`pwsh`) and prioritize real Python ahead of WindowsApps stub on `PATH` to run `env-repo.ps1` and disposable-profile tests natively.
- Authenticate GitHub CLI (`gh auth login` and `gh auth setup-git`), then set target `origin` remotes and push all 7 workspace Git repos.

## Next Steps

1. Run `gh auth login` and `gh auth setup-git` on `minwork`.
2. Update `origin` remotes to the target GitHub account and push `ai-env` plus the 6 enrolled repos under `repos/`.
3. Install `Microsoft.PowerShell` via `winget` when ready to run `env-repo.ps1` and automated scope tests.
