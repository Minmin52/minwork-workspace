---
id: "DM-CASH-REVIEW"
type: "playbook"
domain: "Financial management"
module: "M03"
evidence_id: "E03"
kpi_ids: ["K03"]
aliases: ["rà soát dòng tiền hàng tuần", "E03", "cash decision pack", "13-week cash review"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]", "[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]", "[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]"]
constrains: ["[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
produces: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]", "[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Run a weekly 13-week rolling cash review

Update the 13-week rolling cash calendar weekly (and daily during tight liquidity) so management acts on funding or timing gaps weeks before cash runs out. [[40_Sources/S-MGMT-V3#M03|S-MGMT-V3 · M03 · L529–L577]]

## Work through it

Roll forward verified opening unrestricted bank cash, reconcile last week's actuals vs forecast, and refresh dated AR collections, AP/PO commitments (counted once), payroll, tax, debt, and CapEx. Run a downside scenario (delayed receipts or higher supplier outlays) and check intra-week daily lows (`VAL23`) against Minimum Cash.

## Check the result

Issue the `E03 Cash Decision Pack` listing every projected breach, the chosen action (collection acceleration, PO rescheduling, or approved credit draw), owner, and deadline.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]] · [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]] · [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]]
- **Constrains:** [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Produces:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]] · [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
