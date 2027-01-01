---
name: xlsx-builder
description: Build and verify Editorial-styled Excel (.xlsx) practice workbooks, quantitative models, and scoring sheets with live formulas and automatic Learner (blanked) vs Coach (solution) editions. Use when creating spreadsheets for teaching or coaching.
---

# Excel Workbook Builder (`xlsx-builder`)

Generate structured `.xlsx` practice templates and models with **live Excel formulas** via `uv run`. Never hardcode calculated outputs.

## Workflow

1. Write a UTF-8 JSON workbook specification following [references/workbook-schema.md](./references/workbook-schema.md).
2. Color conventions follow `editorial-clean.json`:
   - Navy header rows (`#1B365D`, white bold text)
   - Blue font + soft tint (`#EFF6FF`) for raw input cells
   - Dark slate/black font for live formula cells (`=...`)
   - Soft amber (`#FEF9E7`) for cleared learner-exercise cells in the Learner edition
3. List calculated cells that learners must complete in `"learner_clear_cells"` (e.g., `["D6", "D7", "D8"]`). Mark solution/rubric tabs with `"coach_only": true`.
4. Run the builder:
   ```powershell
   uv run plugins/coach-office-kit/skills/xlsx-builder/scripts/build_xlsx.py `
     --spec <workbook-spec.json> `
     --out <output-dir-or-file> `
     --edition both
   ```
5. Verify formulas, error literals, and Learner vs Coach parity:
   ```powershell
   uv run plugins/coach-office-kit/skills/xlsx-builder/scripts/verify_xlsx.py `
     <coach.xlsx> `
     --require-formulas <Sheet!Cell,...> `
     --compare-learner <learner.xlsx> `
     --cleared-cells <Sheet!Cell,...>
   ```
