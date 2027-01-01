---
id: "MOD-MOQ-GATE"
type: "decision_model"
domain: "Commercial and lot economics"
aliases: ["MOQ discount gate", "supplier quote gate", "three-gate approval", "P2P O2C trade-off"]
procurement_ids: ["K-TCO", "K-PAYMENT-TIMING", "K-SUPPLY-PLAN", "S-B05", "S-B07", "S-L14"]
management_modules: ["M03", "M04", "M05", "M06"]
kpi_ids: ["K03", "K04", "K05", "K06"]
source_ids: ["S-PROC-TCO", "S-PROC-CASH", "S-EXT-OPENSTAX-COST", "S-EXT-MIT-INV", "S-EXT-ACCA-WC"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Evaluate a supplier discount with MOQ and payment trade-offs

Run this three-gate procedure before approving any supplier price discount that increases minimum order quantity (`MOQ`) or shortens payment terms (`DPO`). All three gates must pass before Procurement releases a purchase order.

## Gate 1: Operations shelf-life and protection check

Owner: Operations Planner and Warehouse Lead.

1. Add supplier lead time (`L`) and review period (`R`) to get the protection period (`L + R`).
2. Multiply daily usable demand by `(L + R)` to get required cycle stock.
3. Calculate the maximum sellable volume inside customer remaining shelf-life limits (`K06`).
4. Compare the quoted `MOQ` against the shelf-life cap.
5. Flag any units above the shelf-life cap as projected Recognised Scrap (`K05`).

> [!warning] Gate 1 Stop Rule
> Stop approval when `MOQ` exceeds sellable shelf-life capacity unless a written secondary channel absorbs the surplus safely.

## Gate 2: Commercial usable TCO and contribution check

Owner: Procurement Buyer and Commercial Analyst.

1. Place all quotes on one common currency, tax basis, and delivery scope.
2. Add full batch acquisition cost, variable handling cost, and projected spoilage loss (`K05`).
3. Divide total relevant batch acquisition cost by sellable units to get usable unit cost.
4. Compute Batch Contribution (`K04`) for each option and rank options by usable contribution.
5. Reject any quote whose headline discount reverses into a higher usable unit cost. [[10_Knowledge/Translate TCO and MOQ into perishable lot economics|Translate TCO and MOQ into perishable lot economics]]

## Gate 3: Finance peak funding and cash trough check

Owner: Finance Manager.

1. Map contractual supplier payment dates (`DPO`) and customer receipt dates (`DSO`) onto a daily cash calendar.
2. Simulate at least two overlapping replenishment batches plus fixed operating outflows.
3. Compute the lowest cumulative cash balance (`K03`) and total Peak Funding.
4. Compare the cash trough against the approved Minimum Cash floor.
5. Reject shorter payment terms if the funding gap lacks signed Finance credit coverage. [[10_Knowledge/Test payment terms against batch peak funding|Test payment terms against batch peak funding]]

## Worked demonstration

See [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]] for a complete numerical run comparing `Supplier Alpha` and `Supplier Beta`.
