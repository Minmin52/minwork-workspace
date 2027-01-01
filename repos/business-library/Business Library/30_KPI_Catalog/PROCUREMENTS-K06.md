---
id: "PROCUREMENTS-K06"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M05;M06"
unit: "VND; quantities by base unit"
source_id: "Lot balance/expiry/customer shelf-life requirements"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K06 · At-risk Near-expiry Inventory

- **Domain / Module:** `procurements` · `M05;M06`
- **Formula:** `Eligible inventory where remaining selling window < approved SKU/channel threshold`
- **Grain:** SKU-lot-location at Cutoff | **Unit:** VND; quantities by base unit
- **Window / Cutoff:** Daily
- **Owner:** Warehouse;Quality;Sales;Procurement
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Approved stock rotation/transfer/return/stop/replenishment action
- **Source:** `Lot balance/expiry/customer shelf-life requirements` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
