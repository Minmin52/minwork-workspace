---
id: "CF-B2B-SVC-FIN"
type: "case"
domain: "B2B service corporate finance"
module: "Cross-functional"
case_id: "CASE-B2B-SVC-FIN-01"
aliases: ["B2B service accrual cash case", "case tài sản hợp đồng IFRS 15"]
source_ids: ["P-FIN-03", "P-FIN-04", "P-FIN-06", "S-FIN-VAL", "S-CASE-B2B-SVC-FIN"]
kpi_ids: ["FN-K01", "FN-K06"]
deliverable_id: "FN-E04"
bridge_ids: ["MK-VAL09", "SL-VAL07"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]"
uses_input:
  - "[[40_Sources/S-CASE-B2B-SVC-FIN]]"
  - "[[40_Sources/S-FIN-VAL]]"
produces:
  - "[[20_Playbooks_and_Tools/Run Gate G2 CCC and B2B deposit liquidity stress test]]"
tags:
  - cross_functional
  - case
---

# B2B Cold-Chain QA Service Accrual vs Cash and Interest Case

Links IFRS 15 over-time profit (+30M/mo) with the 400M contract asset and revolver interest savings from the 30% deposit.

## Key Controls

- Track linked KPIs: `FN-K01`, `FN-K06`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Reconciled `[SIMULATED]` Figures

- `IFRS 15` over-time revenue: `100,000,000 VND/mo` | Direct cost: `70,000,000 VND/mo` | Gross profit: `30,000,000 VND/mo`.
- Month 4 unbilled contract asset (no deposit): `400,000,000 VND` | Cash trough: `-280,000,000 VND`.
- With `sales` 30% deposit (`180M`), Month 4 cash trough cuts to `-100,000,000 VND` and revolver interest saves `4,750,000 VND` at `10%/yr`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]
- **Uses Input:** [[40_Sources/S-CASE-B2B-SVC-FIN]] · [[40_Sources/S-FIN-VAL]]
- **Produces:** [[20_Playbooks_and_Tools/Run Gate G2 CCC and B2B deposit liquidity stress test]]
