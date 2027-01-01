---
id: "PF-G3-CAPEX"
type: "playbook"
domain: "Capital budgeting"
module: "FN05"
case_id: ""
aliases: ["Gate G3 CapEx review", "phê duyệt đầu tư kho lạnh"]
source_ids: ["P-FIN-07", "P-FIN-08"]
kpi_ids: ["FN-K08", "FN-K09", "FN-K10"]
deliverable_id: "FN-E05"
bridge_ids: ["M05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Appraise CapEx with WACC NPV and IRR]]"
uses_input:
  - "[[40_Sources/P-FIN-07]]"
  - "[[40_Sources/P-FIN-08]]"
produces:
  - "[[30_Cases/Vietnam chilled dairy P&L tax bridge and cold-room CapEx case]]"
tags:
  - fn05
  - playbook
---

# Run Gate G3 CapEx and Tax Readiness Review

Validate WACC weights, incremental cash flows, NPV/IRR hurdles, and downside payback before committing CapEx.

## Key Controls

- Track linked KPIs: `FN-K08`, `FN-K09`, `FN-K10`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Appraise CapEx with WACC NPV and IRR]]
- **Uses Input:** [[40_Sources/P-FIN-07]] · [[40_Sources/P-FIN-08]]
- **Produces:** [[30_Cases/Vietnam chilled dairy P&L tax bridge and cold-room CapEx case]]
