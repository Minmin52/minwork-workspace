---
id: "KM-CASH-FORECAST"
type: "method"
domain: "Financial management"
module: "M03"
kpi_ids: ["K03"]
aliases: ["dự báo dòng tiền 13 tuần", "tiền tối thiểu", "K03", "E03", "rolling cash forecast", "intraday shortfall"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]", "[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]"]
constrains: ["[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
produces: ["[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]", "[[10_Knowledge/Connect procurement commitments to cash and service]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Build a 13-week rolling cash forecast with daily minimum checks

Forecast unrestricted cash by actual expected settlement date across a rolling 13-week horizon, and test intra-week daily troughs whenever large outflows precede inflows. A positive week-end balance can conceal a mid-week cash shortfall. [[40_Sources/S-MGMT-V3#M03|S-MGMT-V3 · M03 · L529–L554]]

## Work through it

Compute **K03 Forecast Closing Cash** as `Opening Unrestricted Cash + Expected Inflows - Expected Outflows` across bank balances, AR collections, AP/PO obligations, payroll, tax, debt service, and CapEx. Keep restricted or conditional funds separate, and count each PO-to-AP obligation exactly once. Compare against the company-approved Minimum Cash threshold across base and downside scenarios. [[40_Sources/S-MGMT-CASES#VAL23|S-MGMT-CASES · VAL23]]

## Check the result

Reconcile weekly actual cash against prior forecast, classify variances (timing vs permanent vs omission), and trigger funding, collection, or rescheduling actions before cash breaches minimum reserve.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]] · [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]]
- **Constrains:** [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
- **Produces:** [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]] · [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]]
