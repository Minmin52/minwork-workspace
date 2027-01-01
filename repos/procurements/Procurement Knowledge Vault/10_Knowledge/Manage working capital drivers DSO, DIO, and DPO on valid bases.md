---
id: "KM-WORKING-CAPITAL"
type: "method"
domain: "Financial management"
module: "M03"
aliases: ["vốn lưu động", "chu kỳ tiền mặt", "DSO", "DIO", "DPO", "cash conversion cycle"]
source_ids: ["S-MGMT-V3", "P-ACCA-WC"]
requires: ["[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]"]
constrains: ["[[10_Knowledge/Model when cash is needed]]", "[[10_Knowledge/Separate cost, profit, cash, and working capital]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
produces: ["[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Manage working capital drivers DSO, DIO, and DPO on valid bases

Link inventory holding days (DIO), receivables collection days (DSO), and payables settlement days (DPO) on matched cutoffs, VAT bases, and denominators to see how operational choices absorb or release cash. [[40_Sources/S-MGMT-V3#M03-WC|S-MGMT-V3 · M03 · L555–L577]]

## Work through it

Match stock balances to COGS (DIO), trade receivables to credit sales on the same tax basis (DSO), and trade payables to credit purchases or COGS consistently (DPO). Treat `Cash Operating Cycle = DIO + DSO - DPO` as a directional diagnostic, not a standalone target. Evaluate trade-offs before stretching DPO (supplier continuity or discount loss) or cutting DIO (stockouts).

## Check the result

Translate every day of DSO, DIO, or DPO movement into VND cash impact and validate whether Finance and Operations agree on the denominator and seasonality.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]]
- **Constrains:** [[10_Knowledge/Model when cash is needed|Model when cash is needed]] · [[10_Knowledge/Separate cost, profit, cash, and working capital|Separate cost, profit, cash, and working capital]]
- **Uses input:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
- **Produces:** [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]]
