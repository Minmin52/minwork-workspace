---
id: "CM-B2B-SVC-GTM"
type: "case"
domain: "B2B service GTM"
module: "Cross-functional"
case_id: "CASE-B2B-SVC-GTM-01"
aliases: ["B2B QA service GTM case", "case dịch vụ B2B 120 ngày vốn lưu động", "systems selling buying center case"]
source_ids: ["P-MKT-06", "P-MKT-07", "P-MKT-10", "S-MKT-VAL"]
kpi_ids: ["MK-K09", "MK-K12"]
deliverable_id: "MK-E05"
bridge_ids: ["R1", "R2", "M02", "M03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]]"
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
constrains:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
uses_input:
  - "[[40_Sources/S-MKT-VAL]]"
produces:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
tags:
  - case
  - simulated
  - service
---

# B2B Cold-Chain QA Service Buying Center and 120-Day Funding Gap Case

> [!important] Simulation Label
> Dataset `Sources/02_Cases/CASE_B2B_SVC_GTM_01_Dataset.csv` and validation row `MK-VAL09` are `[SIMULATED]`.

## Verified Findings (`[SIMULATED]`)

1. **Multi-Role `Buying Center` (`MK04`, `P-MKT-07`):** Selling a `600,000,000 VND` six-month cold-chain calibration and `QA` `Systems Selling` package requires coordinated proof across five client roles:
   - `Cold-Chain QA Lead` (`Initiator` and `User`): audit pass rates and sensor turnaround.
   - `Plant Engineering Head` (`Technical Influencer`): calibration standard traceability.
   - `Procurement Specialist` (`Buyer` and `Gatekeeper`): scope matrix and `SLA` penalty caps.
   - `Finance Controller` (`Financial Influencer`): milestone acceptance evidence.
   - `Operations Director` (`Decider`): outage risk reduction and final contract sign-off.
2. **Upfront Payroll Funding Trap (`MK-VAL09`, `MK-K09`):** The contract earns a `30%` full-term operating margin (`180,000,000 VND` net cash over 6 months at `70,000,000 VND/month` technician outflow). Under a 120-day first milestone receipt, cumulative cash hits `-280,000,000 VND` in Month 4.
3. **Commercial Fix for `M03` Handover:** Require a `30%` upfront mobilization payment (`180,000,000 VND`) or monthly progress billing so the peak cash trough drops within the SME's 13-week cash ceiling.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]] · [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]
- **Playbooks:** [[20_Playbooks_and_Tools/Check upfront working-capital funding on B2B service contracts]] · [[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]
- **Sources:** [[40_Sources/P-MKT-07]] · [[40_Sources/P-MKT-10]] · [[40_Sources/S-MKT-VAL]]
