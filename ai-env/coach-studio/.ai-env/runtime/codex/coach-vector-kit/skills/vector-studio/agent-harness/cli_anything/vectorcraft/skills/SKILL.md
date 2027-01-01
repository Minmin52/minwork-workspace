---
name: cli-anything-vectorcraft
description: Packaged skill for cli-anything-vectorcraft (coach-vector-kit). Create, lint, preview, and export editable editorial VectorCraft visuals with learner/coach layer separation.
---

# `cli-anything-vectorcraft`

Invoke `cli-anything-vectorcraft --json <group> <command>` to author VectorCraft visuals headlessly or drive a live `--control` window.

## Command Groups
- `project`: `presets`, `new`, `open`, `info`, `save`, `undo`, `redo`
- `layer`: `list`, `add`, `toggle`
- `stencil`: `list`, `place`, `save`, `search-icon`, `fetch-icon`
- `draw`: `shape`, `path`, `text`, `callout`, `boolean`, `blend`
- `lint`: validate palette tokens, 60-30-10 ratios, and text bounding-box collisions
- `preview`: `recipes`, `capture`, `latest` (`preview-bundle/v1`)
- `export`: `edition` (separates `learner/` without `coach_only` layers and `coach/` with full master)
- `studio`: `launch`, `status`, `attach`, `exec`, `screenshot`, `detach`

Inspect preview bundles with `cli-hub previews inspect <bundle_dir>` when installed.
