---
id: "KM-RECON-CONTROLS"
type: "control"
domain: "Data and receivables"
module: "M02"
kpi_ids: ["K08a", "K08b", "K08c"]
aliases: ["đối chiếu sổ sách", "bẫy net-zero", "K08a", "K08b", "K08c", "reconciliation control set"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]"]
constrains: ["[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]", "[[10_Knowledge/Clean and reconcile the spend ledger]]", "[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]", "[[10_Knowledge/Verify a benefits claim against the right baseline]]", "[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
uses_input: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]"]
produces: ["[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]", "[[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Run key-level reconciliation beyond net-zero variance

Never accept a zero net difference between a report and a control ledger as proof of accuracy. Equal and opposite errors across two customers, invoices, or lots cancel out in total while leaving material misstatements hidden. [[40_Sources/S-MGMT-V3#M02-Reconcile|S-MGMT-V3 · M02 · L472–L499]]

## Work through it

Publish all three **K08 Reconciliation Control Set** metrics on every refresh using the same matching key, cutoff, and currency:
- **K08a Net Reconciliation Variance:** `Sum(Report) - Sum(Control)`.
- **K08b Unmatched Record Count:** count of missing, unmatched, or out-of-tolerance keys (with duplicates and orphans shown separately).
- **K08c Sum of Absolute Reconciliation Variances:** `Sum(ABS(Report(key) - Control(key)))` to expose gross unreconciled exposure. [[40_Sources/S-MGMT-METRICS#K08|S-MGMT-METRICS · K08a–K08c]]

## Check the result

Block management release whenever `K08b > 0` or `K08c` exceeds approved tolerance, assign an exception owner, and disclose exact population coverage.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]]
- **Constrains:** [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]] · [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]] · [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]] · [[10_Knowledge/Verify a benefits claim against the right baseline|Verify a benefits claim against the right baseline]] · [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Uses input:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]]
- **Produces:** [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]] · [[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices|Turn recurring work into auditable SOPs, RACI, and control matrices]]
