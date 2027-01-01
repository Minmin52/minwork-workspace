---
id: "KS-COMP-GOV"
type: "control"
domain: "Sales incentives and ethics"
module: "SL05"
case_id: ""
aliases: ["sales commission", "hoa hồng bán hàng", "clawback", "discount authority", "pocket margin incentive"]
source_ids: ["P-SLS-02", "P-SLS-07", "S-SLS-METRICS"]
kpi_ids: ["SL-K04", "SL-K06"]
deliverable_id: "SL-E05"
bridge_ids: ["MK05", "FN03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Govern key account plans and trade promotion ROI]]"
uses_input:
  - "[[40_Sources/P-SLS-02]]"
  - "[[40_Sources/P-SLS-07]]"
produces:
  - "[[20_Playbooks_and_Tools/Design margin-protected commissions and bad-debt clawbacks]]"
tags:
  - sl05
  - control
---

# Align Quotas, Margin-Protected Commissions, and Discount Ethics

Pay variable commissions on collected pocket contribution rather than net invoice revenue to eliminate heavy-rebate selling traps.

## Key Controls

- Track linked KPIs: `SL-K04`, `SL-K06`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Govern key account plans and trade promotion ROI]]
- **Uses Input:** [[40_Sources/P-SLS-02]] · [[40_Sources/P-SLS-07]]
- **Produces:** [[20_Playbooks_and_Tools/Design margin-protected commissions and bad-debt clawbacks]]
