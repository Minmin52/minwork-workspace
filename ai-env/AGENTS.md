# Working in `ai-env`

- Read [GOAL.md](GOAL.md) and [.agents/HANDOFF.md](.agents/HANDOFF.md) before planning changes.
- Edit shared rules/memory in `core/rules/AGENTS.md` and `core/memory/MEMORY.md`, then run `env-sync`. Manage tool groups via `scripts/env-repo.ps1`.
- Test changes in disposable Codex/Antigravity profiles (`tests/test_repo_scopes.py`, `tests/test_subworkspace_scopes.py`, `tests/test_config_guard.py`) before changing daily setups.
- Audit third-party skills/plugins before publishing. Keep credentials and machine-local state outside Git.
- Use [docs/AI-HARNESS.md](docs/AI-HARNESS.md) and `scripts/env-harness.ps1` (`Doctor`, `Check`, `VerifyMath`, `RebuildLibrary`) to govern all enrolled repos.

<!-- BEGIN AI-ENV TOOL SCOPE -->
## Tool Scope (`ai-env`)
- Ask `Common` vs `Repo` scope before adding any skill/plugin; manage via `env-repo.ps1 Install|Capture|Apply` and keep credentials out of Git.
<!-- END AI-ENV TOOL SCOPE -->
