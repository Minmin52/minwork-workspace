---
id: "KF-CCC-LIQ"
type: "control"
domain: "Treasury and working capital"
module: "FN04"
case_id: ""
aliases: ["cash conversion cycle", "CCC", "chu kỳ tiền mặt", "DSO DIO DPO", "liquidity headroom"]
source_ids: ["P-FIN-06", "S-FIN-METRICS"]
kpi_ids: ["FN-K05", "FN-K06", "FN-K07"]
deliverable_id: "FN-E04"
bridge_ids: ["M03", "SL03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Build flexed FP&A budgets and variance bridges]]"
uses_input:
  - "[[40_Sources/P-FIN-06]]"
  - "[[40_Sources/S-FIN-METRICS]]"
produces:
  - "[[10_Knowledge/Appraise CapEx with WACC NPV and IRR]]"
tags:
  - fn04
  - control
---

# Manage Treasury, CCC, Liquidity, and Debt Covenants

Keep cash conversion days tight and maintain positive liquidity headroom and interest coverage across downside tests.

## Key Controls

- Track linked KPIs: `FN-K05`, `FN-K06`, `FN-K07`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Build flexed FP&A budgets and variance bridges]]
- **Uses Input:** [[40_Sources/P-FIN-06]] · [[40_Sources/S-FIN-METRICS]]
- **Produces:** [[10_Knowledge/Appraise CapEx with WACC NPV and IRR]]
