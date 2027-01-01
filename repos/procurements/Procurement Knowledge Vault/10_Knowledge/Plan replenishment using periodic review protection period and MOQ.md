---
id: "KM-REPLENISHMENT"
type: "method"
domain: "Operations and inventory"
module: "M05"
kpi_ids: ["K10"]
aliases: ["kế hoạch bổ sung hàng", "chu kỳ đặt hàng", "protection period", "MOQ", "K10", "WAPE", "periodic review"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]"]
constrains: ["[[10_Knowledge/Choose competition, lots, and fallback deliberately]]", "[[10_Knowledge/Evaluate a concession as a whole package]]", "[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]", "[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
produces: ["[[10_Knowledge/Balance operational capacity load against OTIF service targets]]", "[[10_Knowledge/Connect procurement commitments to cash and service]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Plan replenishment using periodic review protection period and MOQ

Select the replenishment review policy before applying any ordering formula. Under periodic review, the order must cover the full **Protection Period** (`Lead Time L + Review Period R`), not Lead Time alone, or stockouts occur before the next order arrives. [[40_Sources/S-MGMT-V3#M05-Demand|S-MGMT-V3 · M05 · L685–L706]]

## Work through it

Measure forecast accuracy with **K10 Forecast WAPE & Bias** (`sum ABS(Forecast - Actual) / sum Actual`, noting stockout-censored demand). Calculate `Inventory Position = On-hand Eligible + On-order - Backorders`, set target stock over `L + R` plus approved buffer, and test the resulting order quantity against supplier MOQ, perishable shelf-life limits, warehouse space, and cash availability. [[40_Sources/S-MGMT-CASES#VAL12|S-MGMT-CASES · VAL12]]

## Check the result

Simulate day-by-day arrivals and demand over `L + R` to verify zero unintended shortage and confirm that MOQ does not force near-expiry write-offs or cash breaches. Test supplier `MOQ` against the customer remaining shelf-life cap (`max sellable cartons = shelf-life days × daily demand`) using [[20_Playbooks_and_Tools/Evaluate a supplier discount with MOQ, shelf-life, and payment trade-offs|Evaluate a supplier discount with MOQ, shelf-life, and payment trade-offs]] and Stage 1–2 of [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]]. [[40_Sources/P-MIT-INV|P-MIT-INV]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness|Control perishable lots with FEFO, quality hold, and recall readiness]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]]
- **Constrains:** [[10_Knowledge/Choose competition, lots, and fallback deliberately|Choose competition, lots, and fallback deliberately]] · [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]] · [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Uses input:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]] · [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Produces:** [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]] · [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]]
