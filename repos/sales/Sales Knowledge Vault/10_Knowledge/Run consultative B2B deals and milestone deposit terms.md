---
id: "KS-B2B-DEAL"
type: "method"
domain: "B2B consultative selling"
module: "SL03"
case_id: ""
aliases: ["consultative selling", "bán hàng tư vấn B2B", "buying center", "mobilization deposit", "đặt cọc hợp đồng"]
source_ids: ["P-SLS-03", "P-SLS-04", "S-SLS-METRICS"]
kpi_ids: ["SL-K08", "SL-K09"]
deliverable_id: "SL-E03"
bridge_ids: ["MK04", "M03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Manage pipeline stages qualification and sales velocity]]"
uses_input:
  - "[[40_Sources/P-SLS-03]]"
  - "[[40_Sources/P-SLS-04]]"
produces:
  - "[[20_Playbooks_and_Tools/Negotiate upfront deposits on long-cycle B2B service deals]]"
tags:
  - sl03
  - method
---

# Run Consultative B2B Deals and Milestone Deposit Terms

Map all five Buying Center roles and protect working capital with upfront mobilization deposits before delivery begins.

## Key Controls

- Track linked KPIs: `SL-K08`, `SL-K09`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Manage pipeline stages qualification and sales velocity]]
- **Uses Input:** [[40_Sources/P-SLS-03]] · [[40_Sources/P-SLS-04]]
- **Produces:** [[20_Playbooks_and_Tools/Negotiate upfront deposits on long-cycle B2B service deals]]
