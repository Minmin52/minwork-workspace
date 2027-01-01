---
id: "PROCUREMENTS-KM-DATA-GRAIN"
type: "method"
domain: "procurements"
repo: "procurements"
module: "Cross-functional"
case_id: ""
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - method
  - procurements
---

# PROCUREMENTS-KM-DATA-GRAIN · Define table grain, unique keys, and data quality dimensions

- **Domain / Module:** `procurements` · `Cross-functional`
- **Canonical Vault:** [Open in Procurement Knowledge Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault&file=10_Knowledge/Define%20table%20grain%2C%20unique%20keys%2C%20and%20data%20quality%20dimensions)
- **Pinned Revision:** `2026-12-22.85e7695ba015`

## Summary

Declare what one row represents (table grain) and its unique key before merging or aggregating operational tables. Unchecked joins across mismatched grains multiply rows and silently inflate sales, cash, or inventory totals. S-MGMT-V3 · M02 · L416–L441
