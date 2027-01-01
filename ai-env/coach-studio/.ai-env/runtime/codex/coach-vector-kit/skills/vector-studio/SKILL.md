---
name: vector-studio
description: Build, lint, preview, and export editable editorial-grade VectorCraft (.vectorcraft, .svg, 300 PPI .png) visual metaphors, covers, icons, and freeform infographics for coach-studio. Supports strict learner/coach layer separation, 60-30-10 guardrails, Iconify provenance, and opt-in live GUI co-editing.
---

# VectorCraft Visual Studio (`vector-studio`)

Create deterministic, editable vector artwork via `cli-anything-vectorcraft` backed by portable `storytold/vectorcraft` (`D:\Antigravity\tools\vectorcraft\current\vectorcraft-cli.exe`).

## Scope & Role Split
- **Use `vector-studio` for:** visual metaphors (`iceberg-tco`, `conversion-funnel`, `value-bridge`, etc.), 16:9 cover art, custom badges/icons, and freeform editorial infographics.
- **Keep `diagram-design` for:** standard 54 structural diagram templates.
- **Keep `antv-g2-chart` for:** data-driven statistical charts.

## Quick Commands (Headless Default)

Run via installed venv binary (`D:\Antigravity\tools\venvs\coach-vector-kit\Scripts\cli-anything-vectorcraft.exe`) or zero-install launcher:

```powershell
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json stencil list
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json stencil place iceberg-tco --out <path>.vectorcraft --params '{"title":"TCO Iceberg"}'
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json lint <path>.vectorcraft
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json preview capture <path>.vectorcraft --recipe editions
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json export edition <path>.vectorcraft --out <package-dir> --ppi 300
```

## 3-Layer Authoring Rules
1. **Layer 1 (Grids, Stencils, Icons):** Start from `project new --preset cover-16x9|slide-split|card-4x3|figure-a4|icon-1x1` or `stencil place`. Save reusable custom visuals to `D:\Workspace\local\coach-studio\stencils\`. Fetch missing open-license icons with `stencil fetch-icon lucide:<name> --package-dir <pkg>` so `provenance.json` and `SOURCES.md` record attribution automatically.
2. **Layer 2 (Primitives):** Refine with `draw shape`, `draw path`, `draw boolean`, `draw blend`, `draw text`, and `draw callout`. Keep facilitator answers and debrief benchmarks exclusively on the `coach_only` layer.
3. **Layer 3 (Guardrails):** Always run `lint` and `preview capture` before `export edition`. Visually inspect the exported learner and coach PNGs.

## Edition Layer Separation
- `export edition --edition both` writes:
  - `<package-dir>/learner/assets/<stem>_learner.png` and `.svg` (with `coach_only` layers hidden AND deleted in memory — zero leakage).
  - `<package-dir>/coach/assets/<stem>_coach.png`, `.svg`, and master `<stem>.vectorcraft`.

## Opt-In `--live` GUI Co-Editing & `agent-desktop` Companion Playbook
Run headless by default. Launch the live GUI only when the user asks to co-edit visually:
```powershell
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json studio launch --port 7979 --open <path>.vectorcraft
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json studio exec ui.inspect
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json studio screenshot --out <preview>.png
uv run plugins/coach-vector-kit/skills/vector-studio/scripts/vectorcraft_studio.py --json studio detach --stop
```
- **When to use `agent-desktop` (headless UIA only):** arrange/focus the VectorCraft window, dismiss OS file/security dialogs, toggle first-run *Edit › Preferences › AI Integrations*, or recover from a modal blocking `--control`.
- **Never** use `agent-desktop` to draw Bézier paths or click canvas coordinates when `vectorcraft-cli` or `studio exec` covers the task.
