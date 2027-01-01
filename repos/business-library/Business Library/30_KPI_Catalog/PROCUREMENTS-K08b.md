---
id: "PROCUREMENTS-K08b"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M02;M08"
unit: "count"
source_id: "Key-level reconciliation/anti-join"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K08b · Unmatched Record Count

- **Domain / Module:** `procurements` · `M02;M08`
- **Formula:** `Count missing/unmatched/nonzero-difference keys per defined tolerance`
- **Grain:** Approved matching key and Cutoff | **Unit:** count
- **Window / Cutoff:** Every refresh
- **Owner:** DataOwner;Finance
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Trace records and resolve/label exception
- **Source:** `Key-level reconciliation/anti-join` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
