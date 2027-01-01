---
id: "PF-G2-CASH-STRESS"
type: "playbook"
domain: "Treasury and working capital"
module: "FN04"
case_id: ""
aliases: ["Gate G2 liquidity stress", "kiểm định thanh khoản"]
source_ids: ["P-FIN-06", "S-FIN-METRICS"]
kpi_ids: ["FN-K05", "FN-K06", "FN-K07"]
deliverable_id: "FN-E04"
bridge_ids: ["M03", "SL03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]"
uses_input:
  - "[[40_Sources/P-FIN-06]]"
  - "[[40_Sources/S-FIN-METRICS]]"
produces:
  - "[[30_Cases/B2B cold-chain QA service accrual vs cash and interest case]]"
tags:
  - fn04
  - playbook
---

# Run Gate G2 CCC and B2B Deposit Liquidity Stress Test

Compare revolving credit draws and interest savings before approving front-loaded B2B service contracts.

## Key Controls

- Track linked KPIs: `FN-K05`, `FN-K06`, `FN-K07`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]
- **Uses Input:** [[40_Sources/P-FIN-06]] · [[40_Sources/S-FIN-METRICS]]
- **Produces:** [[30_Cases/B2B cold-chain QA service accrual vs cash and interest case]]
