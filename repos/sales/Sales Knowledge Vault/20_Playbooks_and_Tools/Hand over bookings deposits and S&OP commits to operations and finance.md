---
id: "PS-G3-O2C-FIN-HANDOVER"
type: "playbook"
domain: "Retention and S&OP commit"
module: "SL06"
case_id: ""
aliases: ["Gate G3 sales handover", "bàn giao bán hàng sang vận hành tài chính"]
source_ids: ["P-SLS-08", "P-SLS-09", "S-SLS-ROADMAP", "S-SLS-METRICS"]
kpi_ids: ["SL-K04", "SL-K08", "SL-K10", "SL-K12"]
deliverable_id: "SL-E06"
bridge_ids: ["M02", "M03", "M05", "FN01", "FN03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Drive customer retention NRR and S&OP demand commits]]"
uses_input:
  - "[[40_Sources/P-SLS-08]]"
  - "[[40_Sources/S-SLS-ROADMAP]]"
produces:
  []
tags:
  - sl06
  - playbook
---

# Hand Over Bookings, Deposits, and S&OP Commits to Operations and Finance

Transfer signed orders, deposit schedules, commission accruals, and unbiased unit commits across sibling repositories.

## Key Controls

- Track linked KPIs: `SL-K04`, `SL-K08`, `SL-K10`, `SL-K12`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Drive customer retention NRR and S&OP demand commits]]
- **Uses Input:** [[40_Sources/P-SLS-08]] · [[40_Sources/S-SLS-ROADMAP]]
- **Produces:** Verified handover package to sibling repos
