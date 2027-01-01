---
id: "KM-AR-CUTOFF"
type: "method"
domain: "Data and receivables"
module: "M02"
kpi_ids: ["K01", "K02"]
aliases: ["công nợ phải thu", "phân bổ thu tiền", "ngày chốt", "K01", "K02", "overdue receivables", "unallocated cash"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]"]
constrains: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]", "[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
uses_input: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]"]
produces: ["[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]", "[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]", "[[10_Knowledge/Model when cash is needed]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Model receivables, allocations, and as-of cutoff snapshots

Separate posted invoices, posted receipts, credit adjustments, and effective allocations at an explicit as-of cutoff date. Mixing open invoice balances with unallocated cash hides true overdue exposure and causes double-counted collections. [[40_Sources/S-MGMT-V3#M02-AR|S-MGMT-V3 · M02 · L442–L471]]

## Work through it

Track **K01 Overdue Receivables** (positive open invoice balances where `Due Date < Cutoff`, keeping missing due dates as `Unknown` and credit balances separate) and **K02 Unallocated Cash** (eligible net posted receipts minus effective cash allocations as of cutoff). Exclude future-dated allocations from historical snapshots, treat refunds from overpayments as reducing unallocated cash only up to the available unallocated balance, and flag duplicate allocation keys before aggregation. [[40_Sources/S-MGMT-METRICS#K01-K02|S-MGMT-METRICS · K01, K02]]

## Check the result

Confirm that allocating an old receipt reduces open invoices and unallocated cash equally without changing net AR or creating new bank cash. Freeze comparable period-end snapshots instead of overwriting history.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]]
- **Constrains:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]] · [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Uses input:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]]
- **Produces:** [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]] · [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]] · [[10_Knowledge/Model when cash is needed|Model when cash is needed]]
