---
id: "K-SUPPLY-PLAN"
type: "method"
domain: "Requirements and planning"
module: "R2"
aliases: ["demand planning", "lead time", "MOQ", "minimum order", "pack multiple", "make buy lease"]
source_ids: ["S-L14"]
requires: ["[[10_Knowledge/Clarify the need before selecting the solution]]"]
constrains: ["[[10_Knowledge/Balance operational capacity load against OTIF service targets]]", "[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
produces: ["[[10_Knowledge/Complete the sourcing plan before issuing the request]]", "[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Plan usable supply and work backward from need

Plan against usable demand by date. Exclude stock that fails availability, compatibility, or quality checks from the usable quantity. [[40_Sources/S-L14#Lines 30|S-L14 · 1.0 · L30–L37 · Demand and usable supply]] · [[40_Sources/S-L14#Lines 38|S-L14 · 1.0 · L38–L51 · MOQ is not a pack increment]]

## Work through it

Net the requirement against supported supply. Apply minimum quantity and pack increment as distinct constraints. Work backward through acceptance, deployment or mobilization, delivery, ordering and approvals. State elapsed or business days and their start trigger. [[40_Sources/S-L14#Lines 70|S-L14 · 1.0 · L70–L77 · Preliminary make/buy/lease hypotheses]] · [[40_Sources/S-L14#Lines 78|S-L14 · 1.0 · L78–L88 · Repeatable planning workflow]]

## Check the result

Show the normal and contingency routes with assumptions, owner, decision deadline, and commercial exposure. Reconfirm feasibility before relying on an alternative.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Clarify the need before selecting the solution|Clarify the need before selecting the solution]]
- **Constrains:** [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]] · [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Uses input:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
- **Produces:** [[10_Knowledge/Complete the sourcing plan before issuing the request|Complete the sourcing plan before issuing the request]] · [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]]
