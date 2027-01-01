---
id: "PM-MOQ-DISCOUNT"
type: "playbook"
domain: "Operations and finance"
module: "M05"
kpi_ids: ["K03", "K04", "K05", "K06"]
aliases: ["MOQ discount gate", "supplier quote gate", "three-gate approval", "P2P O2C trade-off", "chiết khấu theo MOQ"]
source_ids: ["S-B05", "S-B07", "S-L14", "S-MGMT-V3", "P-OPENSTAX-COST", "P-MIT-INV", "P-ACCA-WC"]
requires: ["[[10_Knowledge/Compare total cost over an equivalent service period]]", "[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]"]
constrains: ["[[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]"]
uses_input: ["[[10_Knowledge/Model when cash is needed]]", "[[10_Knowledge/Plan usable supply and work backward from need]]"]
produces: ["[[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation]]", "[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---

# Evaluate a supplier discount with MOQ, shelf-life, and payment trade-offs

Run this three-gate playbook before approving any supplier discount that raises minimum order quantity (`MOQ`) or shortens payable terms (`DPO`). All three gates must pass before Procurement issues a purchase order.

## Gate 1: Operations shelf-life and protection check

Owner: Operations Planner and Warehouse Lead.

1. Add supplier lead time (`L`) and review period (`R`) to compute protection period (`L + R`). [[40_Sources/P-MIT-INV|P-MIT-INV]]
2. Multiply daily usable demand by `(L + R)` to get required cycle stock.
3. Calculate maximum sellable volume inside customer remaining shelf-life limits (`K06`).
4. Compare the quoted `MOQ` against that shelf-life cap.
5. Flag every unit above the cap as projected Recognised Scrap (`K05`).

> [!warning] Gate 1 Stop Rule
> Stop approval when `MOQ` exceeds sellable shelf-life capacity unless a written secondary channel absorbs the surplus safely.

## Gate 2: Commercial usable TCO and contribution check

Owner: Procurement Buyer and Commercial Analyst.

1. Align currency, VAT basis, delivery scope, and service window across quotes.
2. Add full batch purchase cost, variable handling cost, and projected spoilage loss (`K05`). [[40_Sources/P-OPENSTAX-COST|P-OPENSTAX-COST]]
3. Divide total batch purchase cost by sellable units to compute usable unit cost.
4. Compute Batch Contribution (`K04`) for each option and rank by usable contribution.
5. Reject any offer whose headline discount reverses into higher usable unit cost.

## Gate 3: Finance peak funding and cash trough check

Owner: Finance Manager.

1. Place contractual supplier payment dates (`DPO`) and customer receipt dates (`DSO`) on a daily cash calendar. [[40_Sources/P-ACCA-WC|P-ACCA-WC]]
2. Simulate at least two overlapping replenishment batches plus fixed operating outflows.
3. Compute the lowest cumulative cash balance (`K03`) and total Peak Funding.
4. Compare the trough against the approved Minimum Cash floor.
5. Reject shorter payment terms if the funding gap lacks confirmed credit coverage.

## Worked demonstration

See [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]] for a complete numerical test comparing `Supplier Alpha` and `Supplier Beta`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]] · [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]]
- **Constrains:** [[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness|Control perishable lots with FEFO, quality hold, and recall readiness]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]]
- **Uses input:** [[10_Knowledge/Model when cash is needed|Model when cash is needed]] · [[10_Knowledge/Plan usable supply and work backward from need|Plan usable supply and work backward from need]]
- **Produces:** [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]] · [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
