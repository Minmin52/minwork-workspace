---
name: sales-workflows
description: >-
  Domain playbooks for the sales repository. Use for SL01-SL06 lessons, G1-G3
  commercial gates, B2B deposit negotiations, margin-protected commissions, NRR
  cohorts, or handovers to procurements and finance.
---

# Sales Workflows

Load only the reference file needed for the current task:

- **Pipeline, Territories, and Gates (`SL01` to `SL03`, `G1` to `G2`):** Read [references/pipeline-and-gates.md](./references/pipeline-and-gates.md).
- **Incentives, Promotions, Retention, and Handovers (`SL04` to `SL06`, `G3`):** Read [references/incentives-and-handovers.md](./references/incentives-and-handovers.md).

## Always-Enforced Core Guardrails

- Begin with the target sales decision, audience, and deliverable.
- Preserve exact IDs (`SL01` to `SL06`, `SL-K01` to `SL-K12`, `P-SLS-01` to `P-SLS-10`).
- Label every synthetic quota, pipeline, or cohort number `[SIMULATED]`.
- Keep gates `G1`, `G2`, and `G3` marked `UNASSESSED` until real learner work is reviewed.
- Never contact prospects or approve discounts above authority without explicit authorization.
