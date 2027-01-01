---
id: "CM-AR-RECON"
type: "case"
domain: "Data and receivables"
module: "M02"
kpi_ids: ["K01", "K02", "K08a", "K08b", "K08c"]
aliases: ["case công nợ M02", "VAL03", "VAL04", "VAL05", "VAL06", "VAL07", "VAL08", "VAL09", "VAL10", "VAL21", "VAL22"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]", "[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]"]
constrains: ["[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]", "[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]"]
uses_input: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]"]
produces: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# M02 AR change, unallocated cash, and net-zero reconciliation traps

SIMULATED. Synthesizes Management V3 validation cases `VAL03`–`VAL10` and `VAL21`–`VAL22` to demonstrate how cutoff dates, unallocated receipts, refunds, duplicate keys, net-zero offsets, and many-to-many joins distort receivables reporting. [[40_Sources/S-MGMT-V3#Case-AR|S-MGMT-V3 · L500–L528]] · [[40_Sources/S-MGMT-CASES#AR-Cases|S-MGMT-CASES · VAL03–VAL10, VAL21–VAL22]]

## Work through it

- **T0 to T1 progression (`VAL03`, `VAL04`):** At T0, Open = 16.5, Unallocated = 1.5, Net AR = 15.0, Overdue = 7.0 (Customer A 10 days past due). At T1, +6 new invoices and -2 new cash raise Open to 20.5, Net to 19.0, Overdue to 9.5 while Unallocated stays 1.5.
- **Allocating old cash (`VAL05`):** Applying the existing 1.5 unallocated receipt reduces Open from 20.5 to 19.0 and Unallocated to 0.0; Net AR stays 19.0 and bank cash does **not** increase a second time.
- **Cutoff & refund guards (`VAL06`, `VAL07`, `VAL21`, `VAL22`):** Exclude future allocations from historical snapshots (`Open 40, Unallocated 20, Net 20`); separate `Unknown` due dates (100), `Current` (80), and `Overdue` (40); reject refunds exceeding unallocated cash (`40 > 30 → REJECT`).
- **Structural data traps (`VAL08`, `VAL09`, `VAL10`):** Catch duplicate allocation keys (`1` detected); expose a `Net = 0` trap hiding `Absolute = 100` across `2` unmatched keys; prevent a 6-row many-to-many join from inflating sales from 100 to 300 and cash from 50 to 100.

## Check the result

Require all three `K08a/b/c` metrics and child-table pre-aggregation before releasing any AR aging or collection report.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]] · [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]]
- **Constrains:** [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]] · [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]]
- **Uses input:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]]
- **Produces:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]]
