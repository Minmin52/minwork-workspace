---
id: "PS-COMP-CLAWBACK"
type: "playbook"
domain: "Sales incentives and ethics"
module: "SL05"
case_id: ""
aliases: ["commission clawback", "chính sách hoa hồng biên ròng", "discount escalation"]
source_ids: ["P-SLS-02", "P-SLS-07", "S-SLS-METRICS"]
kpi_ids: ["SL-K04", "SL-K06"]
deliverable_id: "SL-E05"
bridge_ids: ["FN03", "M02"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]"
uses_input:
  - "[[40_Sources/P-SLS-02]]"
  - "[[40_Sources/P-SLS-07]]"
produces:
  - "[[30_Cases/Vietnam chilled dairy territory quota and commission trap case]]"
tags:
  - sl05
  - playbook
---

# Design Margin-Protected Commissions and Bad-Debt Clawbacks

Replace flat invoice commissions with pocket-contribution rates tied to customer payment collection and compliance checks.

## Key Controls

- Track linked KPIs: `SL-K04`, `SL-K06`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]
- **Uses Input:** [[40_Sources/P-SLS-02]] · [[40_Sources/P-SLS-07]]
- **Produces:** [[30_Cases/Vietnam chilled dairy territory quota and commission trap case]]
