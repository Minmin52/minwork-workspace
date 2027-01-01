---
id: "CS-B2B-SVC-SALES"
type: "case"
domain: "B2B service sales execution"
module: "Cross-functional"
case_id: "CASE-B2B-SVC-SALES-01"
aliases: ["B2B QA deposit case", "case đặt cọc dịch vụ B2B", "NRR LTV CAC case"]
source_ids: ["P-SLS-03", "P-SLS-04", "P-SLS-08", "S-SLS-VAL", "S-CASE-B2B-SVC-SALES"]
kpi_ids: ["SL-K08", "SL-K09", "SL-K10", "SL-K11"]
deliverable_id: "SL-E03"
bridge_ids: ["MK-VAL09", "M03", "FN-K06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Run consultative B2B deals and milestone deposit terms]]"
uses_input:
  - "[[40_Sources/S-CASE-B2B-SVC-SALES]]"
  - "[[40_Sources/S-SLS-VAL]]"
produces:
  - "[[20_Playbooks_and_Tools/Hand over bookings deposits and S&OP commits to operations and finance]]"
tags:
  - cross_functional
  - case
---

# B2B Cold-Chain QA Service Deposit and NRR Cohort Case

Demonstrates how a 30% upfront deposit cuts peak cash trough from -280M to -100M VND while holding 105% NRR.

## Key Controls

- Track linked KPIs: `SL-K08`, `SL-K09`, `SL-K10`, `SL-K11`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Reconciled `[SIMULATED]` Figures

- Contract value: `600,000,000 VND` over 6 months. Delivery outflow: `70,000,000 VND/mo` (`420,000,000 VND` total).
- Baseline Month 4 cash trough: `-280,000,000 VND`. With 30% upfront deposit (`180,000,000 VND`): `-100,000,000 VND`.
- Cohort `NRR`: `105.00%` (`6.0B + 0.9B - 0.3B - 0.3B`). `LTV:CAC`: `4.00x` (`180M / 45M`).

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Run consultative B2B deals and milestone deposit terms]]
- **Uses Input:** [[40_Sources/S-CASE-B2B-SVC-SALES]] · [[40_Sources/S-SLS-VAL]]
- **Produces:** [[20_Playbooks_and_Tools/Hand over bookings deposits and S&OP commits to operations and finance]]
