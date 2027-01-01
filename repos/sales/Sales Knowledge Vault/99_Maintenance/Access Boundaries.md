# Access Boundaries

Read-only retrieval applies to curated notes in `10_Knowledge/`, `20_Playbooks_and_Tools/`, `30_Cases/`, `40_Sources/`, and registered files in `Sources/`.

## Denied Paths

- Never return assessor keys, grading rubrics, private negotiation cards, model workbooks, submissions, or archived backups through `lookup.py`.
- Keep all learner diagnostics in `Learning/` strictly free of hidden solutions.
- Do not modify SHA-256-locked source files without rebuilding `00_Indexes/Source_Index.jsonl`, `70_Graphify/`, and `99_Maintenance/Revision.json`.
