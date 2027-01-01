---
id: "PM-B2B-CASH-GATE"
type: "playbook"
domain: "Commercial pricing and unit economics"
module: "MK05"
aliases: ["B2B upfront cash gate", "kiểm soát vốn lưu động hợp đồng dịch vụ B2B", "120-day service funding gate"]
source_ids: ["P-MKT-07", "P-MKT-10", "S-MKT-METRICS"]
kpi_ids: ["MK-K09", "MK-K12"]
deliverable_id: "MK-E05"
bridge_ids: ["M02", "M03"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]]"
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
constrains:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
uses_input:
  - "[[40_Sources/P-MKT-10]]"
  - "[[40_Sources/S-MKT-VAL]]"
produces:
  - "[[30_Cases/B2B cold-chain QA service buying center and 120-day funding gap case]]"
tags:
  - playbook
  - b2b-cash
---

# Check Upfront Working-Capital Funding on B2B Service Contracts

Prevent profitable B2B service contracts from triggering a cash default when technician payroll precedes client milestone payments.

## Procedure

1. Identify the B2B `Buying Center` roles (`Decider`, `Buyer`, `Financial Influencer`) who control milestone acceptance and invoice release (`P-MKT-07`).
2. Schedule monthly or weekly direct delivery outflows (payroll, travel, consumables) alongside contractual client receipt dates (`P-MKT-10`).
3. Compute `B2B Upfront Contract Peak Cash Gap` (`MK-K09`) across the full mobilization window (`MK-VAL09`).
4. Compare the peak cash trough against the committed working-capital buffer in `procurements` `M03` (13-week rolling cash forecast).
5. Restructure commercial terms before signature when `MK-K09` breaches the cash buffer. Require a 25% to 30% upfront mobilization fee or monthly progress billing.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]] · [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]
- **Constrains:** [[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]
- **Cases:** [[30_Cases/B2B cold-chain QA service buying center and 120-day funding gap case]]
- **Sources:** [[40_Sources/P-MKT-07]] · [[40_Sources/P-MKT-10]] · [[40_Sources/S-MKT-METRICS]]
