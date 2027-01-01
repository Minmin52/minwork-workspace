---
id: "KS-TERR-COV"
type: "method"
domain: "Sales architecture and territories"
module: "SL01"
case_id: ""
aliases: ["territory sizing", "phân bổ địa bàn", "sales roles", "order getter", "coverage model"]
source_ids: ["P-SLS-01", "P-SLS-02", "S-SLS-ROADMAP"]
kpi_ids: ["SL-K01", "SL-K12"]
deliverable_id: "SL-E01"
bridge_ids: ["MK03", "M05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  []
uses_input:
  - "[[40_Sources/P-SLS-01]]"
  - "[[40_Sources/P-SLS-02]]"
produces:
  - "[[10_Knowledge/Manage pipeline stages qualification and sales velocity]]"
tags:
  - sl01
  - method
---

# Design Sales Roles, Coverage Models, and Territory Sizing

Match inside, field, and key account roles to channel complexity and workload capacity before you assign quotas.

## Key Controls

- Track linked KPIs: `SL-K01`, `SL-K12`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** Baseline GTM handover from `markets`
- **Uses Input:** [[40_Sources/P-SLS-01]] · [[40_Sources/P-SLS-02]]
- **Produces:** [[10_Knowledge/Manage pipeline stages qualification and sales velocity]]
