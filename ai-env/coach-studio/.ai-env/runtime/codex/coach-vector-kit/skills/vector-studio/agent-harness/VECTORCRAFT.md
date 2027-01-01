# VectorCraft Harness Architecture (`cli-anything-vectorcraft`)

## Target Software
- **Application:** VectorCraft (`storytold/vectorcraft`, `v0.27.0` portable Windows x64)
- **Install root:** `D:\Antigravity\tools\vectorcraft\current\` (`vectorcraft.exe`, `vectorcraft-cli.exe`, `portable.txt`, `fonts\`)
- **Plugin scope:** Repo-scoped portable plugin in `D:\Workspace\ai-env\coach-studio\plugins\coach-vector-kit\`

## Verified Backend Capabilities
1. **Headless CLI (`vectorcraft-cli.exe`):**
   - `commands`: dumps 1,740 command IDs and parameter schemas as JSON.
   - `run`: executes JSON command batches (`file.new`, `layer.new`, `layer.setProps`, `layer.delete`, `shape.*`, `path.create`, `text.create`, `paint.setFill`, `paint.setStroke`, `appearance.setNewArt`, `document.inspect`, `object.setProps`) and exports `.vectorcraft`, `.svg`, `.png`, `.pdf`.
   - `convert`: converts multi-layer `.svg` into native `.vectorcraft` preserving every `<g id="layer_name">` as a real native VectorCraft layer.
   - DirectWrite font rendering handles Vietnamese diacritics cleanly with `Segoe UI`, `Be Vietnam Pro`, and `Cascadia Mono`.
2. **Edition Layer Separation:**
   - `--hidden-objects omit` is ignored for SVG exports in `v0.27.0`.
   - Reliable omission requires toggling `layer.setProps {"visible": false}` and/or deleting `coach_only` layers in memory (`layer.delete`) before exporting `learner` `.svg` and `.png`. Master `.vectorcraft` files remain untouched.
3. **Live GUI Control Channel (`--control <port>`):**
   - Loopback TCP JSON-lines protocol authenticated via 64-hex `VECTORCRAFT_CONTROL_TOKEN`.
   - Confined to `--automation-read-root` and `--automation-write-root`.
   - `agent-desktop` handles window placement, OS dialogs, first-run preferences, and recovery only.

## 3-Layer Editorial Design
1. **Layer 1 (Grids, Icons, Stencils):** Canvas presets, 24 MIT stroke icons, 12 domain metaphor stencils, Syncthing user stencil vault, and allowlisted Iconify fetcher with provenance recording.
2. **Layer 2 (VectorCraft Primitives):** Real `vectorcraft-cli` command batches for shapes, Bézier paths, Pathfinder booleans, Live Blends, and typography.
3. **Layer 3 (Guardrails & Previews):** Automated 60-30-10 palette/focal linter, text bounds/collision checks, and `preview-bundle/v1` renders.
