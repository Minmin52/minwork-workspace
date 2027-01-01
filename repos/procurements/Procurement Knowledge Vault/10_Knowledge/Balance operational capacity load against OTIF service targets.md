---
id: "KM-CAPACITY-OTIF"
type: "method"
domain: "Operations and inventory"
module: "M05"
kpi_ids: ["K07", "K11"]
aliases: ["năng lực vận hành", "điểm nghẽn", "giao hàng đúng hạn đủ lượng", "K07", "K11", "OTIF", "capacity load"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]"]
constrains: ["[[10_Knowledge/Define a usable supplier performance measure]]", "[[10_Knowledge/Check scope, price adjustment, and delivery before release]]", "[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]", "[[30_Cases/M05 periodic-review lead-time trap and capacity shortage]]"]
produces: ["[[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix]]", "[[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Balance operational capacity load against OTIF service targets

Check whether qualified productive hours can actually execute the demand and replenishment plan before committing to service promises. Unchecked capacity bottlenecks convert planned sales into late deliveries, rework, and customer claims. [[40_Sources/S-MGMT-V3#M05-Cap|S-MGMT-V3 · M05 · L707–L730]]

## Work through it

Measure **K11 Capacity Load** (`Required Productive Hours / Available Qualified Productive Hours`, excluding unavailable time and tracking waiting/rework separately) and **K07 OTIF** (`Orders Both In-Full and On-Time / Eligible Orders Due`, including open overdue orders with an explicit split/cancel policy). Identify the binding constraint across receiving, picking, packing, cold-chain dispatch, or quality release. [[40_Sources/S-MGMT-CASES#VAL13|S-MGMT-CASES · VAL13]]

## Check the result

When required hours exceed available qualified hours (`K11 > 100%`), explicitly choose between shifting volume, adding qualified backup capacity, adjusting cutoff promises, or removing process bottlenecks.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]]
- **Constrains:** [[10_Knowledge/Define a usable supplier performance measure|Define a usable supplier performance measure]] · [[10_Knowledge/Check scope, price adjustment, and delivery before release|Check scope, price adjustment, and delivery before release]] · [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Uses input:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]] · [[30_Cases/M05 periodic-review lead-time trap and capacity shortage|M05 periodic-review lead-time trap and capacity shortage]]
- **Produces:** [[10_Knowledge/Delegate outcomes with decision rights, checkpoints, and skills matrix|Delegate outcomes with decision rights, checkpoints, and skills matrix]] · [[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills|Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]
