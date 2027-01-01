# Goal

Build and operate `coach-studio` as a dedicated teaching, coaching, and multi-format document authoring sub-workspace inside `D:\Workspace\ai-env\coach-studio`. Turn verified data from local repositories, Obsidian vaults, loose documents, web pages, external GitHub repositories, and YouTube transcripts into polished, reusable educational deliverables synced via Syncthing at `D:\Workspace\local\coach-studio`.

## Approved Input Channels (Read-Only)

1. Local repositories and folders under `D:\Workspace` (`D:\Workspace\repos\*`, `D:\Workspace\local\*`, Obsidian vaults).
2. Loose documents and web URLs (PDF, DOCX, XLSX, PPTX, HTML, web articles) via `markitdown` / `defuddle`.
3. External GitHub repositories and releases via `gh` CLI.
4. YouTube video and audio transcripts via `uv run` (`youtube-transcript-api` + `yt-dlp`).

## Version 1 Output Formats

1. Editable PowerPoint decks (`.pptx`, 16:9 widescreen) and web/HTML slide decks (`frontend-slides`, `slidev`).
2. Word handouts, study guides, case briefs, SOPs, and rubrics (`.docx`).
3. Excel practice templates, quantitative models, and scoring sheets with live formulas (`.xlsx`).
4. Structured explanations and visual diagrams (`diagram-design`, `antv-g2-chart`, `antv-g6-graph`, Obsidian Canvas).

## Acceptance Criteria

- Teaching skills and plugins load **only** inside `D:\Workspace\ai-env\coach-studio` on both Antigravity and Codex, keeping `D:\Workspace\ai-env` root and `D:\Workspace\repos\*` lean.
- Generated binary deliverables, lesson packages, and temporary source caches live exclusively under `D:\Workspace\local\coach-studio\` (Syncthing P2P), keeping `ai-env` Git history clean.
- Dual-mode authoring works smoothly: Quick Single File (`quick/YYYY-MM-DD_<slug>/`) and Full Lesson Package (`packages/<course>/<lesson>/`) with strict `learner/` vs `coach/` separation.
- Every deliverable records verifiable source provenance (`provenance.json` / `SOURCES.md`), explicitly marks simulated data (`[SIMULATED DATA]`), and passes automated verification (`verify_pptx.py`, `verify_docx.py`, `verify_xlsx.py`).
- All decks, documents, workbooks, and diagrams follow the shared Editorial & Clean Professional theme (`theme/editorial-clean.json` and `theme/diagram-profile.md`) with full Vietnamese diacritic support.
