---
name: finance-workflows
description: >-
  Domain playbooks for the finance repository. Use for FN01-FN06 lessons, G1-G3
  gates, VAS 511/521 bridges, CCC liquidity stress tests, WACC/NPV/IRR CapEx
  reviews, or Vietnam CIT and Decree 70/2025 e-invoice checks.
---

# Finance Workflows

Load only the reference file needed for the current task:

- **Accounting, Costing, and FP&A (`FN01` to `FN03`):** Read [references/accounting-and-fpa.md](./references/accounting-and-fpa.md).
- **Treasury, CapEx, Tax, and Controls (`FN04` to `FN06`):** Read [references/capex-tax-and-controls.md](./references/capex-tax-and-controls.md).

## Always-Enforced Core Guardrails

- Begin with the target financial decision, audience, and deliverable.
- Preserve exact IDs (`FN01` to `FN06`, `FN-K01` to `FN-K12`, `P-FIN-01` to `P-FIN-10`).
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label every synthetic ledger, budget, or forecast figure `[SIMULATED]`.
- Keep gates `G1`, `G2`, and `G3` marked `UNASSESSED` until real learner work is reviewed.
