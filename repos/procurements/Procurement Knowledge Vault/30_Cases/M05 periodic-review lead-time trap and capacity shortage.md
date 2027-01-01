---
id: "CM-REPLENISH-CAP"
type: "case"
domain: "Operations and inventory"
module: "M05"
kpi_ids: ["K07", "K10", "K11"]
aliases: ["case bổ sung hàng M05", "bẫy lead time", "VAL12", "VAL13", "protection period counterexample"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[10_Knowledge/Balance operational capacity load against OTIF service targets]]"]
constrains: ["[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[10_Knowledge/Balance operational capacity load against OTIF service targets]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
produces: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# M05 periodic-review lead-time trap and capacity shortage

SIMULATED. Synthesizes `VAL12` and `VAL13` to demonstrate why ordering only for Lead Time under periodic review causes severe stockouts, and why an inventory plan must also clear a capacity feasibility check. [[40_Sources/S-MGMT-V3#Case-Replenish|S-MGMT-V3 · L731–L756]] · [[40_Sources/S-MGMT-CASES#Ops-Cases|S-MGMT-CASES · VAL12, VAL13]]

## Work through it

- **Periodic-review protection period (`VAL12`):** Under deterministic daily demand with Protection Period `L + R = 9 days`, the target inventory position is 900 units, requiring an order of **700 units** to achieve `0` shortage. Using Lead Time alone produces a naive order of `0` and causes a **700-unit stockout** before the next review cycle arrives.
- **Capacity feasibility (`VAL13`):** Even when stock is available, required workload of **20.0 qualified productive hours** against **18.0 available hours** leaves a **2.0-hour capacity gap** (`K11 = 111%`), threatening `K07` OTIF unless labor, cutoffs, or schedule are adjusted.

## Check the result

Treat the 700-unit formula output as a *proposed* order only—validate it against perishable expiry, MOQ, cash timing, and the 2.0-hour capacity bottleneck before release.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]]
- **Constrains:** [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[10_Knowledge/Balance operational capacity load against OTIF service targets|Balance operational capacity load against OTIF service targets]]
- **Uses input:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
- **Produces:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
