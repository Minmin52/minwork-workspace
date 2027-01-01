---
id: "PROCUREMENTS-K03"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M03"
unit: "VND"
source_id: "Bank/AR/AP/commitments/payroll/tax/debt/CapEx"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K03 · Forecast Closing Cash

- **Domain / Module:** `procurements` · `M03`
- **Formula:** `Opening unrestricted cash + inflows - outflows`
- **Grain:** Cash event/day/week | **Unit:** VND
- **Window / Cutoff:** Weekly rolling, daily when needed
- **Owner:** Finance;Manager
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Act before shortfall; define funding/reschedule/collection action
- **Source:** `Bank/AR/AP/commitments/payroll/tax/debt/CapEx` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
