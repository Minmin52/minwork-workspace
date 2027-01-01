# Working in `coach-studio`

- Read [GOAL.md](GOAL.md) and [.agents/HANDOFF.md](.agents/HANDOFF.md). Studio tools are repo-scoped via `env-repo.ps1 -Scope Repo -Subworkspace`.
- **Read-Only Sources:** `D:\Workspace\repos\*` (including `procurements` and its vaults) are strictly read-only unless explicitly asked to export. Record provenance with `record_provenance.py`.
- **Output Storage:** Write all deliverables to `D:\Workspace\local\coach-studio\` (`quick\YYYY-MM-DD_<topic-slug>\`, `packages\<course>\<lesson-slug>\`, temp cache `sources-cache\` deleted after drafting). Never commit binaries in `D:\Workspace\ai-env`.
- **Language:** Write all deliverables in English by default, even when the user writes in Vietnamese. Use Vietnamese only when the user explicitly requests it for a deliverable. Apply that request only to the specified content. Follow the global rule for chat replies. Keep code, comments, and internal files in English.
- **Pedagogy & QA:** Support Quick Single File and Full Lesson Package (`learner/` free of answers/notes/rubrics. `coach/` holds speaker notes, solutions, rubrics). Label synthetic numbers `[SIMULATED DATA]`. Localize the label only for explicitly requested translations. Use live Excel formulas (`=SUM`, `=IF`). Use Vietnamese-safe fonts (`Segoe UI`, `Be Vietnam Pro`, `Cascadia Mono`, `Geist`, `Noto Serif`). Always run `verify_pptx.py`, `verify_docx.py`, or `verify_xlsx.py` before reporting done.
- **VectorCraft Visuals:** Use `coach-vector-kit` (`scripts/install-vectorcraft.ps1` puts portable binaries in `D:\Antigravity\tools\vectorcraft\current\`) for visual metaphors, covers, icons, and freeform infographics. Keep statistical charts in `antv-g2-chart` and template diagrams in `diagram-design`. Run headless by default and use `--live` with `agent-desktop` only for requested GUI co-editing.
- **60-30-10 Editorial Color Rule (`coach-studio` only):**
  - `60%` neutral canvas and `>=35%` whitespace: `paper #FAF9F6`, `surface #FFFFFF` (cover/divider dark inversion allowed on `navy #1B365D`).
  - `30%` structural hierarchy: `navy #1B365D` and slate ink/borders.
  - `<=10%` focal accent: `accent #B34A1C`, capped at `1–2` focal elements per slide/view (`focal: true`). Never paint full columns, all step labels, or non-focal cards in accent.
  - No raw saturated primaries, neon gradients, heavy drop shadows, or rainbow palettes. Keep WCAG AA (`>=4.5:1` text, `>=3:1` large text/marks). Full tokens live in [theme/editorial-clean.json](theme/editorial-clean.json) and [theme/diagram-profile.md](theme/diagram-profile.md) (`profile: coach-editorial`).

<!-- BEGIN AI-ENV TOOL SCOPE -->
## Tool Scope (`ai-env`)
- Ask `Common` vs `Repo` scope before adding any skill/plugin; manage via `env-repo.ps1 Install|Capture|Apply` and keep credentials out of Git.
<!-- END AI-ENV TOOL SCOPE -->
