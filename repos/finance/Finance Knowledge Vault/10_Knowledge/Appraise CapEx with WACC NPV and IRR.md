---
id: "KF-CAPEX-NPV"
type: "method"
domain: "Capital budgeting"
module: "FN05"
case_id: ""
aliases: ["CapEx", "WACC", "NPV", "IRR", "thẩm định đầu tư"]
source_ids: ["P-FIN-07", "P-FIN-08", "S-FIN-METRICS"]
kpi_ids: ["FN-K08", "FN-K09", "FN-K10"]
deliverable_id: "FN-E05"
bridge_ids: ["M05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]"
uses_input:
  - "[[40_Sources/P-FIN-07]]"
  - "[[40_Sources/P-FIN-08]]"
produces:
  - "[[20_Playbooks_and_Tools/Run Gate G3 CapEx and tax readiness review]]"
tags:
  - fn05
  - method
---

# Appraise CapEx with WACC, NPV, and IRR

Approve long-term investments only when incremental after-tax cash flows clear WACC with positive NPV.

## Key Controls

- Track linked KPIs: `FN-K08`, `FN-K09`, `FN-K10`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]
- **Uses Input:** [[40_Sources/P-FIN-07]] · [[40_Sources/P-FIN-08]]
- **Produces:** [[20_Playbooks_and_Tools/Run Gate G3 CapEx and tax readiness review]]
