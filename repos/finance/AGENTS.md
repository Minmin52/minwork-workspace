# Finance

## Continuity and Language
- Read [.agents/HANDOFF.md](.agents/HANDOFF.md) and [GOAL.md](GOAL.md) before you plan edits.
- Keep [.agents/HANDOFF.md](.agents/HANDOFF.md) in English within a 2 KB rolling limit. Record finished milestones in `Records/Delivery_History.md`.
- Write repository files, schemas, code, commits, and vault notes in English under ASD-STE100 rules.
- Reply in clear Vietnamese when prompted in Vietnamese. Keep exact English terms, module codes, metric IDs, and source IDs.
- Begin each response with the target decision, audience, and deliverable. State assumptions first.

## Domain Scope and Cross-Repo Handshakes
- Cover accrual accounting (`IFRS 15`/`VAS`), costing, `FP&A` variance bridges, treasury/`CCC`, `CapEx` (`NPV`/`IRR`), internal controls (`COSO`), and Vietnam tax/e-invoice compliance (`FN01` to `FN06`).
- Reconcile upstream commercial figures from `markets` (`MK05`), `sales` (`SL03` to `SL06`), and `procurements` (`M01` to `M06`).
- Never duplicate macro market sizing (`markets`), pipeline selling (`sales`), or supplier `RFx` execution (`procurements`).

## Folders, Vault, and Harness
- Root guide: [START_HERE.md](START_HERE.md).
- Curriculum and metrics: `Sources/00_Curriculum_Blueprint/` and `Sources/01_Shared/Master_Source_Register.csv`.
- Reconciled `[SIMULATED]` datasets: `Sources/02_Cases/`.
- Learner diagnostics: `Learning/` (never store assessor keys or model sheets in learner folders).
- Knowledge vault: [Finance Knowledge Vault](<Finance Knowledge Vault/START_HERE.md>) and [LLM_ACCESS.md](<Finance Knowledge Vault/LLM_ACCESS.md>).
- Contract file: [harness.json](harness.json). Verify edits with `D:\Workspace\ai-env\scripts\env-harness.ps1 Check -Repo finance`.

## Hard Guardrails
- Never invent tax rates, statutory thresholds, interest rates, discount rates, or accounting standards.
- Label every synthetic ledger row, budget, and `CapEx` forecast `[SIMULATED]`.
- Distinguish international frameworks (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Cite registered `source_id`, publication date, locator, and jurisdiction limits for every factual claim.
- Ask user confirmation before you distill external research sources into `Finance Knowledge Vault/`.
- Keep gates `G1`, `G2`, and `G3` marked `UNASSESSED` until you review real learner work.
- Never file taxes, approve payments, issue e-invoices, alter bank details, or give binding tax/legal advice without authorization.

## Workflow Playbooks
- Load the repo-scoped `finance-workflows` skill for `FN01` to `FN06` lessons, `G1` to `G3` gates, `VAS 511`/`521` bridges, `CCC`, `NPV`/`IRR`, or Vietnam tax/e-invoice audits.

<!-- BEGIN AI-ENV TOOL SCOPE -->
## Tool Scope (`ai-env`)
- Ask `Common` vs `Repo` scope before adding any skill/plugin; manage via `env-repo.ps1 Install|Capture|Apply` and keep credentials out of Git.
<!-- END AI-ENV TOOL SCOPE -->
