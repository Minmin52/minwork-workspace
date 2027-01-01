# Properties and relations

IDs stay stable when a note moves. Every curated note in `10_Knowledge/`, `20_Playbooks_and_Tools/`, and `30_Cases/` uses one canonical frontmatter schema:

- **Identity:** `id`, `type` (`method`, `control`, `procedure`, `definition`, `exception`, `playbook`, `tool`, `case`, `source`, or `index`), `domain`, `module` (`R0`–`R8`, `M01`–`M10`, or `Cross-functional`), `aliases` (English and Vietnamese lookup phrases).
- **Evidence:** `source_ids`, `review_status`, `last_verified`, plus optional `kpi_ids` (`K01`–`K12`), `evidence_id` (`E01`–`E10`), and `case_id`.
- **Canonical relations (YAML lists of wikilinks and `## Related decisions and evidence` footer):**
  - `requires` — mandatory prerequisite concept, gate, or control.
  - `constrains` — decision condition, risk mitigation, or boundary rule.
  - `uses_input` — consumed input, reference case, or downstream application target.
  - `produces` — downstream artifact, decision, playbook, or stage.
- **Graph-only citation/revision edges:** `supported_by` links a note to its `40_Sources/` record. `supersedes` marks a revision replacement. `semantically_similar_to` marks a reviewed methodological analogy (always `INFERRED`).

Provenance labels: `EXTRACTED` marks explicit source support or an exact indexed citation. `INFERRED` marks a reviewed cross-document inference or analogy. `AMBIGUOUS` reserves uncertain edges for review. Verify the exact source, scope, case, and version separately from any confidence label.

## Source record metadata

Source records in `40_Sources/` identify original title, owner, language, edition, project-relative path or authorized URL, access date, locator scope, AI eligibility (`sections`, `workbook`, `full`, `reference`, or `public-pointer`), and SHA-256 fingerprint where available.
