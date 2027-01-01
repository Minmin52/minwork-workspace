# Sales

## Continuity and Language
- Read [.agents/HANDOFF.md](.agents/HANDOFF.md) and [GOAL.md](GOAL.md) before you plan edits.
- Keep [.agents/HANDOFF.md](.agents/HANDOFF.md) in English within a 2 KB rolling limit. Record finished milestones in `Records/Delivery_History.md`.
- Write repository files, schemas, code, commits, and vault notes in English under ASD-STE100 rules.
- Reply in clear Vietnamese when prompted in Vietnamese. Keep exact English terms, module codes, metric IDs, and source IDs.
- Begin each response with the target decision, audience, and deliverable. State assumptions first.

## Domain Scope and Cross-Repo Handshakes
- Cover sales coverage, territory sizing, pipeline velocity, B2B `MEDDPICC` selling, key account plans, sales compensation, and retention (`SL01` to `SL06`).
- Consume approved `SOM`, list price, net invoice price, and rebate rules from sibling `markets` (`MK03` to `MK06`).
- Pass signed orders, mobilization deposits, and `S&OP` demand commits to `procurements` (`M02`, `M03`, `M05`).
- Pass commission accruals, `CAC`, and `NRR` cohort figures to `finance` (`FN01` to `FN06`).
- Do not redefine macro market sizing (`markets`), supplier `RFx` controls (`procurements`), or statutory tax filings (`finance`).

## Folders, Vault, and Harness
- Root guide: [START_HERE.md](START_HERE.md).
- Curriculum and metrics: `Sources/00_Curriculum_Blueprint/` and `Sources/01_Shared/Master_Source_Register.csv`.
- Reconciled `[SIMULATED]` datasets: `Sources/02_Cases/`.
- Learner diagnostics: `Learning/` (never store assessor solutions or private negotiation cards in learner folders).
- Knowledge vault: [Sales Knowledge Vault](<Sales Knowledge Vault/START_HERE.md>) and [LLM_ACCESS.md](<Sales Knowledge Vault/LLM_ACCESS.md>).
- Contract file: [harness.json](harness.json). Verify edits with `D:\Workspace\ai-env\scripts\env-harness.ps1 Check -Repo sales`.

## Hard Guardrails
- Never invent win rates, conversion benchmarks, commission norms, or statutory sales-promotion caps.
- Label every synthetic dataset, quota figure, and cohort table `[SIMULATED]`.
- Cite registered `source_id`, publication date, locator, and jurisdiction limits for every factual claim.
- Ask user confirmation before you distill external research sources into `Sales Knowledge Vault/`.
- Keep gates `G1`, `G2`, and `G3` marked `UNASSESSED` until you review real learner work.
- Never contact prospects, publish prices, approve discounts above authority limits, or commit contracts without authorization.

## Workflow Playbooks
- Load the repo-scoped `sales-workflows` skill for `SL01` to `SL06` lessons, `G1` to `G3` gates, deposit negotiations, margin-protected commissions, and cross-repo handovers.

<!-- BEGIN AI-ENV TOOL SCOPE -->
## Tool Scope (`ai-env`)
- Ask `Common` vs `Repo` scope before adding any skill/plugin; manage via `env-repo.ps1 Install|Capture|Apply` and keep credentials out of Git.
<!-- END AI-ENV TOOL SCOPE -->
