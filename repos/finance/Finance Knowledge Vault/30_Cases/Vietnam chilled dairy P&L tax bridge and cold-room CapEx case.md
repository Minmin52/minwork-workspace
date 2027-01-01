---
id: "CF-VN-DAIRY-FIN"
type: "case"
domain: "Physical goods corporate finance"
module: "Cross-functional"
case_id: "CASE-VN-DAIRY-FIN-01"
aliases: ["dairy finance case", "case báo cáo tài chính sữa lạnh", "VAS 521 CIT CapEx case"]
source_ids: ["P-FIN-04", "P-FIN-06", "P-FIN-08", "P-FIN-10", "S-FIN-VAL", "S-CASE-DAIRY-FIN"]
kpi_ids: ["FN-K01", "FN-K03", "FN-K05", "FN-K10", "FN-K11"]
deliverable_id: "FN-E05"
bridge_ids: ["MK-VAL05", "SL-VAL05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]"
  - "[[10_Knowledge/Appraise CapEx with WACC NPV and IRR]]"
uses_input:
  - "[[40_Sources/S-CASE-DAIRY-FIN]]"
  - "[[40_Sources/S-FIN-VAL]]"
produces:
  - "[[20_Playbooks_and_Tools/Run Decree 70 e-invoice and CIT reconciliation]]"
tags:
  - cross_functional
  - case
---

# Vietnam Chilled Dairy P&L, Tax Bridge, and Cold-Room CapEx Case

Reconciles VAS 511/521 net revenue (17.75B), 8% commissions (319.8M), EBIT, 20% CIT, CCC, and cold-room NPV/IRR.

## Key Controls

- Track linked KPIs: `FN-K01`, `FN-K03`, `FN-K05`, `FN-K10`, `FN-K11`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Reconciled `[SIMULATED]` Figures

- `VAS 511`: `19,097,820,000 VND` | `VAS 521`: `-1,346,940,000 VND` | Accounting Net Revenue: `17,750,880,000 VND`.
- Economic pocket bridge (`markets`): `129,496,800 VND` implicit credit financing cost.
- `COGS`: `11,880,000,000 VND` | `CTS`: `1,743,600,000 VND` | Margin-protected commissions (`sales`): `319,822,656 VND`.
- Fixed overhead: `2,160,000,000 VND` | `EBIT`: `1,647,457,344 VND` | Non-deductible add-back: `100,000,000 VND` | `CIT` (20%): `349,491,469 VND` (`21.21%` effective).
- `CCC`: `6.75` days (`DSO 24.75 + DIO 12.0 - DPO 30.0`).
- Cold-room `CapEx` (`-1.8B` outlay, `12%` `WACC`): `NPV 330,364,266 VND` | `IRR 18.82%`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]] · [[10_Knowledge/Appraise CapEx with WACC NPV and IRR]]
- **Uses Input:** [[40_Sources/S-CASE-DAIRY-FIN]] · [[40_Sources/S-FIN-VAL]]
- **Produces:** [[20_Playbooks_and_Tools/Run Decree 70 e-invoice and CIT reconciliation]]
