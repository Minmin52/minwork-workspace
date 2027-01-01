---
id: "DM-OPS-PLAN"
type: "playbook"
domain: "Operations and inventory"
module: "M05"
evidence_id: "E05"
kpi_ids: ["K05", "K06", "K07", "K10", "K11"]
aliases: ["kế hoạch vận hành 14 ngày", "E05", "integrated operating plan", "replenishment plan"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness]]", "[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[10_Knowledge/Balance operational capacity load against OTIF service targets]]"]
constrains: ["[[10_Knowledge/Define receiving evidence for food supply in Vietnam]]", "[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
uses_input: ["[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
produces: ["[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[10_Knowledge/Check BATNA feasibility before comparing packages]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Run an integrated 14-day demand, stock, and capacity plan

Synchronize perishable stock status, short-term demand, replenishment orders, warehouse/delivery capacity, and cash payment dates in one 14-day operating cycle. [[40_Sources/S-MGMT-V3#M05-Cap|S-MGMT-V3 · M05 · L662–L756]]

## Work through it

1. Refresh lot-level eligible inventory, `K06` near-expiry stock, and Quality Holds.
2. Combine firm orders and short-term forecast (`K10` WAPE/Bias checked for stockout censoring).
3. Calculate proposed replenishment over `Lead Time + Review Period`, constrained by MOQ, shelf-life, and `E03` cash timing.
4. Check `K11` capacity load across receiving, picking, and dispatch to protect `K07` OTIF.

## Check the result

Approve the `E05 Integrated Operating Plan` with Sales, Warehouse, Quality, and Procurement, logging every stockout, near-expiry rotation, or capacity exception with a named owner.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness|Control perishable lots with FEFO, quality hold, and recall readiness]] · [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]]
- **Constrains:** [[10_Knowledge/Define receiving evidence for food supply in Vietnam|Define receiving evidence for food supply in Vietnam]] · [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Uses input:** [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Produces:** [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[10_Knowledge/Check BATNA feasibility before comparing packages|Check BATNA feasibility before comparing packages]]
