---
id: "K-FRAMEWORK"
type: "procedure"
domain: "Purchasing controls"
module: "R1"
aliases: ["framework agreement", "call-off", "PR", "PO"]
source_ids: ["S-L07", "S-CASE-FA"]
requires: ["[[10_Knowledge/Confirm decision authority for the whole exposure]]", "[[10_Knowledge/Verify the contract release state before ordering]]"]
constrains: ["[[30_Cases/Existing-site Cedar computer framework]]", "[[30_Cases/Existing-site ClearPath cleaning framework]]", "[[10_Knowledge/Assess an urgent change before updating commitments]]"]
uses_input: ["[[30_Cases/Existing-site Cedar computer framework]]", "[[30_Cases/Existing-site ClearPath cleaning framework]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Release an order under an existing framework

Use an existing framework only for an eligible requirement with current terms, quantity, price and authority. A framework is evidence of governing terms for the call-off. [[40_Sources/S-L07#Lines 30|S-L07 · 1.0 · L30–L37 · What an approved framework permits]] · [[40_Sources/S-L07#Lines 38|S-L07 · 1.0 · L38–L45 · Build the requisition before the order]]

## Work through it

Prepare a requisition with the requirement, pricing basis, site, selected contract, funding and approvals. Verify the release role and include item, complete quantity, unit, net price, delivery, and acceptance instructions on the purchase order. [[40_Sources/S-L07#Lines 46|S-L07 · 1.0 · L46–L53 · Make the PO unambiguous]] · [[40_Sources/S-L07#Lines 54|S-L07 · 1.0 · L54–L68 · Worked calculation and release workflow - 25 minutes]] · [[40_Sources/S-CASE-FA#Lines 24|S-CASE-FA · Part A 1.0 · L24–L31 · Separate activity streams]]

## Check the result

Capture the PO version and supplier acknowledgment. Treat out-of-scope additions or departures as a new controlled decision. Keep FA-G01 and FA-S01 in their original Northstar branches.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Confirm decision authority for the whole exposure|Confirm decision authority for the whole exposure]] · [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]]
- **Constrains:** [[30_Cases/Existing-site Cedar computer framework|Existing-site Cedar computer framework]] · [[30_Cases/Existing-site ClearPath cleaning framework|Existing-site ClearPath cleaning framework]] · [[10_Knowledge/Assess an urgent change before updating commitments|Assess an urgent change before updating commitments]]
- **Uses input:** [[30_Cases/Existing-site Cedar computer framework|Existing-site Cedar computer framework]] · [[30_Cases/Existing-site ClearPath cleaning framework|Existing-site ClearPath cleaning framework]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
