# Session Handoff — `coach-studio`

- **Updated:** 2026-12-31 22:30 UTC+07:00
- **Machine:** `minwork`
- **Agent:** Antigravity
- **Enclosing repo:** `D:\Workspace\ai-env` (`main`, base commit `4eefb85bf67b1966e995414fb3ad571f4e1e7033`)
- **Tool group:** `default` (`-Scope Repo -Subworkspace`: 5 visual skills + `coach-office-kit` `0.2.0`, `coach-pedagogy` `0.1.0`, `coach-vector-kit` `0.1.1`)
- **Deliverables root (Syncthing):** `D:\Workspace\local\coach-studio`

## Goal
See [GOAL.md](../GOAL.md). Author verified, editorial-grade teaching deliverables (`pptx`, `docx`, `xlsx`, web slides, diagrams, VectorCraft visuals) under the 60-30-10 color standard with read-only source provenance.

## Active State & Verification
- Portable VectorCraft `v0.27.0` installed and SHA-256 verified at `D:\Antigravity\tools\vectorcraft\current\`. Editable CLI venv lives at `D:\Antigravity\tools\venvs\coach-vector-kit\`.
- `coach-vector-kit` (`0.1.1`) passes 9/9 unit and E2E tests (`CLI_ANYTHING_FORCE_INSTALLED=1`), including Vietnamese text, `learner/` vs `coach/` layer export, `preview-bundle/v1`, and live `--control` GUI smoke test.
- `coach-office-kit` (`0.2.0`) adds `hero_image`, `visual`, `split_visual` (PPTX), `figure` (DOCX), effective DPI checks, and learner image leak checks.
- PoC package at `D:\Workspace\local\coach-studio\packages\procurements\tco-basics-poc\` passed `lint`, `verify_pptx.py`, `verify_docx.py`, and visual PNG inspection.

## Next Steps
1. On `oaoa`, run `env-sync`, then run `coach-studio/scripts/install-vectorcraft.ps1` and install `coach-vector-kit` editable venv under `D:\Antigravity\tools\venvs\coach-vector-kit\`.
2. Author `SL01-SL06` and `FN01-FN06` lessons in English into `D:\Workspace\local\coach-studio`.
