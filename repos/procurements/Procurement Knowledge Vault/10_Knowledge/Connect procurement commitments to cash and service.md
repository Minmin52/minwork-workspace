---
id: "K-OPERATIONS-CASH"
type: "method"
domain: "Operations and finance"
module: "Cross-functional"
aliases: ["cash cycle", "payables", "inventory", "material lead time", "budget", "service impact"]
source_ids: ["S-MGMT-V3", "S-B07", "S-C13", "P-ACCA-WC"]
requires: ["[[10_Knowledge/Model when cash is needed]]", "[[10_Knowledge/Plan usable supply and work backward from need]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]"]
constrains: ["[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[10_Knowledge/Evaluate a concession as a whole package]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]", "[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
produces: ["[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]", "[[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge]]", "[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Connect procurement commitments to cash and service

Translate procurement changes into dated cash events, inventory exposure and service risk before choosing a response. Review authority and full obligation with Finance and Operations. [[40_Sources/S-MGMT-V3#Lines 555|S-MGMT-V3 · V3, November 10, 2026 · L555–L577 · M03 — Working Capital & Forecast Variance]] · [[40_Sources/S-MGMT-V3#Lines 603|S-MGMT-V3 · V3, November 10, 2026 · L603–L630 · M04 — Budget Control & Variance Bridge]]

## Work through it

Use the same cutoffs for inventory, payables and receivables. Where relevant, cash operating cycle equals inventory days plus receivables days minus payables days. Reconcile expected and actual cash by date, then show budget amounts and committed exposure separately. [[40_Sources/S-MGMT-V3#Lines 685|S-MGMT-V3 · V3, November 10, 2026 · L685–L706 · M05 — Demand Planning & Replenishment]] · [[40_Sources/S-MGMT-V3#Lines 1359|S-MGMT-V3 · V3, November 10, 2026 · L1359–L1382 · Procurement Integration — Reuse the Same Work]] · [[40_Sources/S-B07#Lines 37|S-B07 · 1.0 · L37–L49 · 6. Workflow and workbook route]] · [[40_Sources/S-C13#Lines 15|S-C13 · 1.0 · L15–L20 · 2. Specify the population and units]] · [[40_Sources/P-ACCA-WC|P-ACCA-WC · Public technical article · Cash operating cycle]]

## Check the result

Compare lead time, order and pack constraints, useable inventory and rejected supply with the service schedule. Meter outcomes with a named owner and data source. Apply sector timing and quality evidence for actual decisions.

## P2P-to-O2C operational bridge

Run the cash conversion cycle formula ($\text{CCC} = \text{DIO} + \text{DSO} - \text{DPO}$) on aligned cutoffs alongside daily cash troughs. Shorter supplier payment terms (`DPO`) raise overlapping batch Peak Funding even when unit price drops. See [[20_Playbooks_and_Tools/Evaluate a supplier discount with MOQ, shelf-life, and payment trade-offs|Evaluate a supplier discount with MOQ, shelf-life, and payment trade-offs]] and [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]].

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Model when cash is needed|Model when cash is needed]] · [[10_Knowledge/Plan usable supply and work backward from need|Plan usable supply and work backward from need]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]]
- **Constrains:** [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]] · [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
- **Produces:** [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]] · [[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge|Explain budget variance using flexed budget and price-volume-cost bridge]] · [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
