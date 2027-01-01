---
id: "PROCUREMENTS-PM-COLD-HOLD"
type: "playbook"
domain: "procurements"
repo: "procurements"
module: "Cross-functional"
case_id: ""
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - playbook
  - procurements
---

# PROCUREMENTS-PM-COLD-HOLD · Resolve a cold-chain delivery mismatch before payment

- **Domain / Module:** `procurements` · `Cross-functional`
- **Canonical Vault:** [Open in Procurement Knowledge Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault&file=20_Playbooks_and_Tools/Resolve%20a%20cold-chain%20delivery%20mismatch%20before%20payment)
- **Pinned Revision:** `2026-12-22.85e7695ba015`

## Summary

Run this playbook when chilled food arrives with missing units, short shelf life, or temperatures outside specification (`2°C to 8°C` for the simulated pasteurized milk case). This control blocks unsafe stock from `FEFO` inventory and blocks overpayment in Acc
