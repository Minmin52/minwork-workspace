---
name: docx-builder
description: Build and verify Editorial-styled Word (.docx) teaching documents (handouts, study guides, case briefs, SOPs, rubrics) with learner and coach editions. Use when creating printable or editable Word documents for coaching or training.
---

# Word Document Builder (`docx-builder`)

Generate clean, editable `.docx` handouts, guides, and rubrics with Editorial Navy/Terracotta styling and Vietnamese-safe fonts (`Segoe UI`, `Cascadia Mono`) via `uv run`.

## Workflow

1. Write a UTF-8 JSON document specification following [references/doc-schema.md](./references/doc-schema.md).
2. Mark facilitator answer keys, debrief prompts, and scoring guidance with `"coach_only": true`.
3. For learner worksheets, use `"blank_in_learner": true` on table answer rows/columns so learners receive blank response spaces while coaches see model answers.
4. Run the builder:
   ```powershell
   uv run plugins/coach-office-kit/skills/docx-builder/scripts/build_docx.py `
     --spec <doc-spec.json> `
     --out <output-dir-or-file> `
     --edition both
   ```
5. Validate both editions:
   ```powershell
   uv run plugins/coach-office-kit/skills/docx-builder/scripts/verify_docx.py <learner.docx> --forbid-image-pattern _coach
   uv run plugins/coach-office-kit/skills/docx-builder/scripts/verify_docx.py <coach.docx>
   ```
   Pass `--forbid-text "<answer marker>"` and `--require-images` when verifying visual handouts for zero leakage.

## Figures (`v0.2.0`)
- Add `{ "type": "figure", "image": { "learner": "...", "coach": "..." }, "width_inches": 6.2, "caption": "...", "source_note": "...", "alt_text": "..." }`.
