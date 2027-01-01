---
id: "KS-NRR-SNOP"
type: "method"
domain: "Retention and S&OP commit"
module: "SL06"
case_id: ""
aliases: ["NRR", "net revenue retention", "LTV CAC", "giữ chân khách hàng", "S&OP demand commit"]
source_ids: ["P-SLS-08", "P-SLS-09", "S-SLS-METRICS"]
kpi_ids: ["SL-K10", "SL-K11", "SL-K12"]
deliverable_id: "SL-E06"
bridge_ids: ["M05", "FN04"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]"
uses_input:
  - "[[40_Sources/P-SLS-08]]"
  - "[[40_Sources/P-SLS-09]]"
produces:
  - "[[20_Playbooks_and_Tools/Hand over bookings deposits and S&OP commits to operations and finance]]"
tags:
  - sl06
  - method
---

# Drive Customer Retention, NRR, and S&OP Demand Commits

Protect recurring cohort revenue above 100% NRR and lock unbiased monthly unit commits with Operations.

## Key Controls

- Track linked KPIs: `SL-K10`, `SL-K11`, `SL-K12`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]
- **Uses Input:** [[40_Sources/P-SLS-08]] · [[40_Sources/P-SLS-09]]
- **Produces:** [[20_Playbooks_and_Tools/Hand over bookings deposits and S&OP commits to operations and finance]]
