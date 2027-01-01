# Properties and Relations

Every note in `10_Knowledge/`, `20_Playbooks_and_Tools/`, and `30_Cases/` uses one YAML frontmatter schema.

## Required Metadata

- **Identity:** `id`, `type`, `domain`, `module` (`SL01` to `SL06` or `Cross-functional`), and `aliases`.
- **Evidence:** `source_ids`, `kpi_ids`, `deliverable_id`, `bridge_ids`, `review_status`, and `last_verified`.

## Canonical Relations

- `requires` — prerequisite concept or upstream `markets` gate.
- `constrains` — margin floor, authority limit, or legal boundary.
- `uses_input` — consumed dataset or primary source note.
- `produces` — downstream playbook or handover to `procurements` and `finance`.
