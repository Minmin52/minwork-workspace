---
name: pptx-builder
description: Build and verify editable 16:9 widescreen PowerPoint (.pptx) decks styled with the coach-studio Editorial Navy/Terracotta theme. Supports learner and coach editions (speaker notes, timing cues, coach-only answer slides). Use when creating slide decks for teaching, coaching, workshops, or presentations.
---

# PowerPoint Deck Builder (`pptx-builder`)

Generate polished, editable 16:9 `.pptx` decks with Vietnamese-safe typography (`Segoe UI`, `Cascadia Mono`) via `uv run` (zero global Python installs).

## Workflow

1. Write a UTF-8 JSON deck specification following [references/deck-schema.md](./references/deck-schema.md).
2. Keep slide text scannable: max 4-6 bullets per slide, short action titles, and clear provenance footers.
3. Respect the **60-30-10 Editorial Color Rule**: 60% neutral canvas (`paper`/`surface` + whitespace), 30% structural navy/slate (`navy`/`ink`/`muted`), and <= 10% terracotta accent (`accent`). Mark at most 1–2 elements per slide with `"focal": true` (or a single takeaway `"callout"`).
4. Mark answer slides or debrief slides with `"coach_only": true` so `--edition learner` omits them automatically.
5. Put facilitator cues, timing, and talking points inside `"notes"`. Learner editions omit speaker notes.
6. Run the builder:
   ```powershell
   uv run plugins/coach-office-kit/skills/pptx-builder/scripts/build_pptx.py `
     --spec <deck-spec.json> `
     --out <output-dir-or-file> `
     --edition both
   ```
7. Validate every generated deck:
   ```powershell
   uv run plugins/coach-office-kit/skills/pptx-builder/scripts/verify_pptx.py <learner.pptx> --edition learner
   uv run plugins/coach-office-kit/skills/pptx-builder/scripts/verify_pptx.py <coach.pptx> --edition coach --require-notes
   ```
8. Inspect warnings (overflow, placeholders, missing notes, image DPI < 150) and fix before delivery.

## Visual Layouts (`v0.2.0`)
- `cover`: optional `hero_image` (string path or `{"learner": "...", "coach": "..."}`) renders a 2-zone cover.
- `visual`: full-width framed image with optional `caption` and `callout`.
- `split_visual`: paired bullets + framed image (`visual_side`: `"right"` or `"left"`).

## Output Naming

- When `--out` is a directory, `--edition both` writes:
  - `<slug>_Learner.pptx` (or into `<out>/learner/` when `--split-dirs` is set)
  - `<slug>_Coach.pptx` (or into `<out>/coach/` when `--split-dirs` is set)
