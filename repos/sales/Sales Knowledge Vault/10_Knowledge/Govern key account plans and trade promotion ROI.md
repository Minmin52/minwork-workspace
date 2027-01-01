---
id: "KS-KAM-PROMO"
type: "control"
domain: "Key accounts and promotions"
module: "SL04"
case_id: ""
aliases: ["key account management", "KAM", "trade promotion ROI", "khuyến mãi thương mại", "JBP"]
source_ids: ["P-SLS-05", "P-SLS-06", "P-SLS-10", "S-SLS-METRICS"]
kpi_ids: ["SL-K05", "SL-K07"]
deliverable_id: "SL-E04"
bridge_ids: ["MK05", "FN01"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Manage pipeline stages qualification and sales velocity]]"
uses_input:
  - "[[40_Sources/P-SLS-05]]"
  - "[[40_Sources/P-SLS-06]]"
  - "[[40_Sources/P-SLS-10]]"
produces:
  - "[[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]"
tags:
  - sl04
  - control
---

# Govern Key Account Plans and Trade Promotion ROI

Approve trade promotions only when incremental pocket contribution exceeds rebate cost and Vietnam disclosure rules are met.

## Key Controls

- Track linked KPIs: `SL-K05`, `SL-K07`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Manage pipeline stages qualification and sales velocity]]
- **Uses Input:** [[40_Sources/P-SLS-05]] · [[40_Sources/P-SLS-06]] · [[40_Sources/P-SLS-10]]
- **Produces:** [[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]
