# Test Plan — `cli-anything-vectorcraft`

## Unit Coverage (`test_core.py`)
1. Editorial theme loading, hex normalization, token resolution, and canvas preset lookup.
2. All 12 built-in domain metaphor stencils emit valid multi-layer SVG with expected semantic `<g id="...">` groups.
3. Iconify allowlist enforcement: permits `lucide`, `tabler`, `heroicons`, `feather`, `phosphor`, `mdi-light`; rejects unlisted collections; recolors `currentColor`.
4. Session undo/redo stack, file locking, and atomic JSON persistence.
5. Bounding-box overlap detector in the Layer 3 linter.
6. All 24 vendored MIT stroke icons parse cleanly as valid SVG XML.

## End-to-End Coverage (`test_full_e2e.py`)
1. Real `vectorcraft-cli.exe` headless `project new`, `layer add/toggle`, `draw shape`, `draw text` (Vietnamese diacritics), and `lint`.
2. Stencil compilation (`iceberg-tco` and `cover-hero-16x9`) to native `.vectorcraft` preserving `coach_only` layer.
3. Strict edition export (`export edition --edition both`):
   - `learner` SVG has zero `coach_only` / `COACH KEY` strings.
   - `coach` SVG includes `coach_only` markers.
   - `learner` and `coach` 300 PPI PNGs exist, open with Pillow, have valid dimensions, and differ visually.
4. `preview capture` + `preview latest` emit valid `preview-bundle/v1` manifests and real PNG artifacts.
5. Installed subprocess invocation via `_resolve_cli()` (supports `CLI_ANYTHING_FORCE_INSTALLED=1`).
6. Live GUI `--control` smoke test (`studio launch` -> `auth` -> `ui.inspect` -> `studio detach --stop`). Skips cleanly only if display unavailable.
