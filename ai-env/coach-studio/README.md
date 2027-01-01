# `coach-studio`

Dedicated teaching, coaching, and multi-format document authoring sub-workspace inside `D:\Workspace\ai-env`.

- **Authoring Hub (Git-tracked):** `D:\Workspace\ai-env\coach-studio` — rules, theme tokens, portable plugins (`coach-office-kit`, `coach-pedagogy`), and repo-scoped skill selections.
- **Deliverables Root (Syncthing P2P):** `D:\Workspace\local\coach-studio` — generated `.pptx`, `.docx`, `.xlsx`, HTML decks, SVG/PNG diagrams, and lesson packages synced between `minwork` and `oaoa` without bloating Git.

## Quickstart

Open Antigravity or Codex directly at `D:\Workspace\ai-env\coach-studio` so the studio skills and plugins load automatically without adding context overhead to `D:\Workspace\ai-env` root or `D:\Workspace\repos\*`.

```powershell
# Move to studio root
cd D:\Workspace\ai-env\coach-studio

# Apply repo-scoped tools for both clients
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-repo.ps1 Apply -Client antigravity -RepoRoot D:\Workspace\ai-env\coach-studio
pwsh -NoProfile -File D:\Workspace\ai-env\scripts\env-repo.ps1 Apply -Client codex -RepoRoot D:\Workspace\ai-env\coach-studio
```

## Included Tools (`Scope: Repo`)

### Staged Visual & Slide Skills (from `D:\Workspace\ai-env\library\skills\`)
- `frontend-slides` — Self-contained 16:9 animated HTML slide decks and PPTX-to-Web conversion.
- `slidev` — Markdown/Vue slide decks for technical walkthroughs.
- `diagram-design` — 54 editorial HTML/SVG/PNG diagram types bound to `profile: coach-editorial`.
- `antv-g2-chart` — Statistical charts with AntV G2 v5.
- `antv-g6-graph` — Concept maps and network graphs with AntV G6 v5.

### Custom Portable Plugins (`plugins/`)
- `coach-office-kit` (`v0.2.0`): `pptx-builder` (`hero_image`, `visual`, `split_visual`), `docx-builder` (`figure` block), and `xlsx-builder` (all run via `uv run` with PEP 723 metadata — zero global Python installs).
- `coach-pedagogy` (`v0.1.0`): `source-harvester` (local repos, Web/PDF via MarkItDown/Defuddle, GitHub `gh`, YouTube transcripts) and `lesson-packager` (Quick Single File + Full Lesson Package modes with `learner/` vs `coach/` separation).
- `coach-vector-kit` (`v0.1.1`): `vector-studio` (`cli-anything-vectorcraft` wrapping portable VectorCraft `v0.27.0` at `D:\Antigravity\tools\vectorcraft\current\`). Includes 24 MIT stroke icons, 12 domain metaphor stencils, allowlisted Iconify provenance lookup, 60-30-10 linter, `preview-bundle/v1`, `learner/` vs `coach/` layer export, and opt-in `--live` GUI co-editing.

### Bootstrap Portable VectorCraft (Per Machine)
```powershell
pwsh -NoProfile -File D:\Workspace\ai-env\coach-studio\scripts\install-vectorcraft.ps1
```

## Syncing Across `minwork` and `oaoa`

1. Run `env-sync` on the receiving machine — it pulls `ai-env`, syncs `theme/diagram-profile.md` into `%USERPROFILE%\.diagram-design\profiles\coach-editorial.md`, ensures Codex trust for `D:\Workspace\ai-env\coach-studio`, and applies `coach-studio` tools for both Antigravity and Codex.
2. Deliverables appear automatically under `D:\Workspace\local\coach-studio` via Syncthing.
