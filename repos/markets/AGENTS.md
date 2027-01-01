# Markets

## Continuity and Language
- Read [.agents/HANDOFF.md](.agents/HANDOFF.md) and [GOAL.md](GOAL.md) before you plan edits.
- Keep [.agents/HANDOFF.md](.agents/HANDOFF.md) in English within a 2 KB rolling limit. Archive finished milestones in `Records/Delivery_History.md`.
- Write repository files, schemas, code, commits, and vault notes in English under ASD-STE100 structural rules.
- Reply in clear Vietnamese when prompted in Vietnamese. Keep exact English lookup terms, file names, module codes, metric IDs, and source IDs.
- Begin each response with the target decision, audience, and deliverable. State assumptions first. Ask questions only when missing facts change the decision or scope.

## Domain Scope and Handshake Boundaries
- Cover external business environments, industry competition, customer demand, market sizing, segmentation, commercial pricing, trade terms, and distribution channels (`MK01` to `MK06`).
- Support cross-model Small and Medium-sized Enterprise (`SME`) cases across physical goods and B2B or B2C services.
- Pass net price, trade discounts, payment terms, and channel volume outputs to the sibling `procurements` repo (`M02` to `M06` Order-to-Cash controls).
- Do not duplicate Accounts Receivable ledger reconciliation (`M02`), warehouse lot rotation (`M05`), or supplier `RFx` execution (`procurements` Parts A to E).

## Folders, Vault, and Sources
- Root guide: [START_HERE.md](START_HERE.md).
- Canonical curriculum and data blueprints: `Sources/00_Curriculum_Blueprint/` and `Sources/01_Shared/Master_Source_Register.csv`.
- Practice materials: `Learning/` (separate learner inputs from assessor solutions).
- Audit records: `Records/` (delivery history, change logs, and verification reports).
- Knowledge harness: [Market Knowledge Vault](<Market Knowledge Vault/START_HERE.md>) and [LLM_ACCESS.md](<Market Knowledge Vault/LLM_ACCESS.md>).
- Follow [Properties and Relations](<Market Knowledge Vault/99_Maintenance/Properties and Relations.md>) and [Access Boundaries](<Market Knowledge Vault/99_Maintenance/Access Boundaries.md>).

## Hard Guardrails
- Never invent market sizes, growth rates, competitor shares, statutory rules, or industry benchmarks.
- Label every synthetic dataset, case figure, and practice transaction `[SIMULATED]`.
- Cite registered `source_id`, publication date, locator, and jurisdiction limits for every factual claim.
- Ask user confirmation before you distill external research sources into `Market Knowledge Vault/`.
- Never expose solutions, grading rubrics, model workbooks, or private negotiation cards before the learner saves an attempt.
- Keep gates `G1`, `G2`, and `G3` marked `UNASSESSED` until you review real learner submissions.
- Never publish prices externally, contact customers or competitors, sign commercial terms, or give binding legal or tax advice without explicit authorization.

## Workflow Playbooks
- Load the repo-scoped `market-workflows` skill for `MK01` to `MK06` lesson design, `G1` to `G3` readiness gates, `SOM` and price-waterfall checks, or `procurements` `M02` to `M06` Order-to-Cash handovers.

<!-- BEGIN AI-ENV TOOL SCOPE -->
## Tool Scope (`ai-env`)
- Ask `Common` vs `Repo` scope before adding any skill/plugin; manage via `env-repo.ps1 Install|Capture|Apply` and keep credentials out of Git.
<!-- END AI-ENV TOOL SCOPE -->
