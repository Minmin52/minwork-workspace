---
id: "CS-VN-DAIRY-SALES"
type: "case"
domain: "Physical goods sales execution"
module: "Cross-functional"
case_id: "CASE-VN-DAIRY-SALES-01"
aliases: ["dairy sales case", "case hoa hồng sữa lạnh", "MT vs GT incentive trap"]
source_ids: ["P-SLS-02", "P-SLS-06", "P-SLS-07", "S-SLS-VAL", "S-CASE-DAIRY-SALES"]
kpi_ids: ["SL-K01", "SL-K02", "SL-K04", "SL-K05"]
deliverable_id: "SL-E05"
bridge_ids: ["MK-VAL06", "FN-K01"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]"
uses_input:
  - "[[40_Sources/S-CASE-DAIRY-SALES]]"
  - "[[40_Sources/S-SLS-VAL]]"
produces:
  - "[[20_Playbooks_and_Tools/Hand over bookings deposits and S&OP commits to operations and finance]]"
tags:
  - cross_functional
  - case
---

# Vietnam Chilled Dairy Territory Quota and Commission Trap Case

Reconciles 49,500 annual cases from markets and exposes how 3% Net-Invoice pay overpays low-margin MT deals.

## Key Controls

- Track linked KPIs: `SL-K01`, `SL-K02`, `SL-K04`, `SL-K05`.
- Preserve exact `[SIMULATED]` labels for all synthetic dataset calculations.
- Confirm upstream `markets` baselines and pass approved figures downstream to `procurements` and `finance`.

## Reconciled `[SIMULATED]` Figures

- Total volume: `49,500` cases (`GT` 16,800, `MT` 21,000, `HoReCa` 11,700).
- Gross list revenue: `20,790,000,000 VND`. Net invoice revenue: `19,097,820,000 VND`.
- Off-invoice rebates: `1,346,940,000 VND`. Economic pocket revenue: `17,621,383,200 VND`.
- Pocket contribution: `3,997,783,200 VND` (`GT` `1,835,551,200 VND` vs `MT` `1,006,740,000 VND`).
- Naive 3% Net-Invoice payout pays `MT` `238,140,000 VND` (`23.65%` of `MT` profit) vs `GT` `194,745,600 VND`.
- Margin-protected 8% Pocket-Contribution payout totals `319,822,656 VND` across all three channels.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Align quotas margin-protected commissions and discount ethics]]
- **Uses Input:** [[40_Sources/S-CASE-DAIRY-SALES]] · [[40_Sources/S-SLS-VAL]]
- **Produces:** [[20_Playbooks_and_Tools/Hand over bookings deposits and S&OP commits to operations and finance]]
