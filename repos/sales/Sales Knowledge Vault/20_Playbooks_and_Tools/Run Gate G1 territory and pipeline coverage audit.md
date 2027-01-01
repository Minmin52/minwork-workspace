---
id: "PS-G1-PIPE-GATE"
type: "playbook"
domain: "Pipeline and forecasting"
module: "SL02"
case_id: ""
aliases: ["Gate G1 pipeline audit", "kiểm định pipeline G1", "territory readiness"]
source_ids: ["P-SLS-02", "P-SLS-03", "S-SLS-METRICS"]
kpi_ids: ["SL-K01", "SL-K02", "SL-K03"]
deliverable_id: "SL-E02"
bridge_ids: ["MK03", "M05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Design sales roles coverage models and territory sizing]]"
  - "[[10_Knowledge/Manage pipeline stages qualification and sales velocity]]"
uses_input:
  - "[[40_Sources/P-SLS-02]]"
  - "[[40_Sources/P-SLS-03]]"
produces:
  - "[[30_Cases/Vietnam chilled dairy territory quota and commission trap case]]"
tags:
  - sl02
  - playbook
---

# Run Gate G1 Territory and Pipeline Coverage Audit

Verify rep workload balance, qualified pipeline coverage above 3x, and operational delivery readiness before scaling quota.

## Key Controls

- Track linked KPIs: `SL-K01`, `SL-K02`, `SL-K03`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Design sales roles coverage models and territory sizing]] · [[10_Knowledge/Manage pipeline stages qualification and sales velocity]]
- **Uses Input:** [[40_Sources/P-SLS-02]] · [[40_Sources/P-SLS-03]]
- **Produces:** [[30_Cases/Vietnam chilled dairy territory quota and commission trap case]]
