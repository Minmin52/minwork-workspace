---
id: "KM-BUYING-CENTER"
type: "method"
domain: "Customer value and B2B buying"
module: "MK04"
aliases: ["Value Proposition Canvas", "Buying Center", "Decision-Making Unit", "hội đồng mua hàng B2B", "systems selling", "hành vi mua B2B"]
source_ids: ["P-MKT-06", "P-MKT-07", "S-MKT-ROADMAP"]
kpi_ids: ["MK-K03"]
deliverable_id: "MK-E04"
bridge_ids: ["R1", "R2", "M06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]"
constrains:
  - "[[20_Playbooks_and_Tools/Check upfront working-capital funding on B2B service contracts]]"
uses_input:
  - "[[40_Sources/P-MKT-06]]"
  - "[[40_Sources/P-MKT-07]]"
produces:
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
tags:
  - mk04
  - b2b
---

# Map Value Propositions Across B2C Triggers and B2B Buying Centers

Align commercial offers with verified customer jobs and map every stakeholder role inside organizational accounts.

## Core Method

1. Build one Value Proposition profile per target segment across `Jobs`, `Pains`, and `Gains`. Treat fit as an unverified hypothesis until real purchase or pilot commitment occurs (`P-MKT-06`).
2. Classify B2B accounts into one of four buy classes (`P-MKT-07`):
   - `Straight Rebuy` (routine reorder under existing terms).
   - `Modified Rebuy` (changed spec, packaging, or price review).
   - `New-Task Buy` (first-time purchase requiring full spec and vendor proof).
   - `Systems Selling` (bundled end-to-end solution replacing fragmented vendors).
3. Map all six `Buying Center` roles (`P-MKT-07`): `Initiator`, `Influencer` (technical or financial), `Gatekeeper`, `Buyer`, `Decider`, and `User`.
4. Mirror `procurements` buyer controls (`R1` to `R2`): equip the `User` and `Influencer` with measurable spec evidence while giving the `Buyer` and `Decider` clean `TCO` and compliance proof.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Size bottoms-up SOM and qualify segments with ADAMS]]
- **Produces:** [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]
- **Cases:** [[30_Cases/B2B cold-chain QA service buying center and 120-day funding gap case]]
- **Sources:** [[40_Sources/P-MKT-06]] · [[40_Sources/P-MKT-07]]
