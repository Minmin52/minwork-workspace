# Properties and Relations

Record IDs remain stable when a note moves. Every note in `10_Knowledge/`, `20_Playbooks_and_Tools/`, and `30_Cases/` uses one YAML frontmatter schema.

## Required Metadata

- **Identity:** `id`, `type` (`method`, `control`, `procedure`, `definition`, `exception`, `playbook`, `tool`, `case`, `source`, or `index`), `domain`, `module` (`MK01` to `MK06` or `Cross-functional`), and `aliases` (English and Vietnamese lookup phrases).
- **Evidence:** `source_ids`, `review_status`, and `last_verified`. Include `kpi_ids` (`MK-K01` to `MK-K12`), `deliverable_id` (`MK-E01` to `MK-E06`), `bridge_ids` (`M02` to `M06` or `R2` to `R4`), and `case_id` when applicable.

## Canonical Relations

Store relation targets as YAML lists of vault wikilinks and repeat them in the `## Related decisions and evidence` section:

- `requires` — prerequisite concept, baseline check, or stage gate.
- `constrains` — legal limit, margin floor, risk rule, or scope boundary.
- `uses_input` — consumed dataset, market assumption, or upstream record.
- `produces` — downstream commercial artifact, decision gate, or cross-repo input for `procurements`.

## Provenance Labels

- `EXTRACTED` marks direct support from an indexed primary source at a cited locator.
- `INFERRED` marks a reviewed synthesis across multiple records or a cross-repo bridge.
- `AMBIGUOUS` flags an unresolved claim that requires primary evidence before operational use.

## Source Record Metadata

Each file in `40_Sources/` records title, publisher, language, publication date, path or URL, and access date. It also records locator scope, AI eligibility (`sections`, `workbook`, `full`, `reference`, or `public-pointer`), jurisdiction limits, and local SHA-256 hash.
