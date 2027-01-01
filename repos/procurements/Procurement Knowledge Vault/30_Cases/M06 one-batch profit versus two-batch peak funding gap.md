---
id: "CM-PRODUCT-BATCH"
type: "case"
domain: "Product and category"
module: "M06"
kpi_ids: ["K03", "K04"]
aliases: ["case vòng tiền sản phẩm M06", "một lô có lời nhưng thiếu tiền", "VAL14", "VAL15", "VAL16", "VAL17", "VAL23"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]"]
constrains: ["[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]", "[[10_Knowledge/Decide whether to scale, change, hold, or stop a product]]"]
uses_input: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
produces: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]", "[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# M06 one-batch profit versus two-batch peak funding gap

SIMULATED. Synthesizes `VAL14`–`VAL17` and `VAL23` to show how a profitable product batch creates a major funding deficit when batches overlap, how unsold saleable stock differs from scrap, and how weekly cash totals hide daily troughs. [[40_Sources/S-MGMT-V3#Case-Product|S-MGMT-V3 · L896–L951]] · [[40_Sources/S-MGMT-CASES#Product-Cases|S-MGMT-CASES · VAL14–VAL17, VAL23]]

## Work through it

- **One-batch baseline (`VAL14`):** Net Sales 28.50M VND, COGS 19.00M, Scrap 1.00M, Contribution 7.55M, Trial Result (after setup) **+5.55M VND**, yet **Peak Funding = 22.95M VND** before receipts arrive.
- **Two overlapping batches (`VAL15`, `VAL17`):** Scaling to two overlapping batches lifts ending cash to +13.10M VND, but raises **Peak Funding to 43.90M VND**—creating a **13.90M VND funding gap** against a 30.00M budget (with 0 reserve). Shifting both receipts +14 days leaves Peak Funding at 43.90M because the cash trough already precedes either receipt.
- **Unsold inventory vs P&L/cash (`VAL16`):** Keeping 20 saleable units (400,000 VND inventory asset) raises Trial Result to 5.95M while Cash stays 5.55M because purchase cash was already paid.
- **Intra-week daily trough (`VAL23`):** Opening 10, paying 20 before receiving 20 in the same week ends at `+10` week-end cash while hiding a `-10` daily shortfall (funding gap = 10).

## Check the result

Never approve batch scaling from unit or one-batch profit alone; require dated multi-batch Peak Funding and daily trough checks against approved liquidity.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]]
- **Constrains:** [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]] · [[10_Knowledge/Decide whether to scale, change, hold, or stop a product|Decide whether to scale, change, hold, or stop a product]]
- **Uses input:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
- **Produces:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]] · [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
