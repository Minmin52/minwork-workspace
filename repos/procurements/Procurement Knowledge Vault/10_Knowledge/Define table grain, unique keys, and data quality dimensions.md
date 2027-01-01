---
id: "KM-DATA-GRAIN"
type: "method"
domain: "Data and receivables"
module: "M02"
aliases: ["độ mịn dữ liệu", "khóa chính", "chất lượng dữ liệu", "many-to-many join", "master data"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Define the spend question and control total]]"]
constrains: ["[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]", "[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
uses_input: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]", "[[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution]]"]
produces: ["[[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]", "[[10_Knowledge/Clean and reconcile the spend ledger]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Define table grain, unique keys, and data quality dimensions

Declare what one row represents (table grain) and its unique key before merging or aggregating operational tables. Unchecked joins across mismatched grains multiply rows and silently inflate sales, cash, or inventory totals. [[40_Sources/S-MGMT-V3#M02-Data|S-MGMT-V3 · M02 · L416–L441]]

## Work through it

Check six data quality dimensions: completeness, uniqueness, consistency, validity, accuracy, and timeliness. Assign a master-data owner for customer, SKU, and supplier codes. Always aggregate child tables (such as allocations or invoice lines) to the parent key before joining. [[40_Sources/S-MGMT-CASES#VAL10|S-MGMT-CASES · VAL10]]

## Check the result

Compare pre-join and post-join row counts and monetary control totals. Reject any refresh that introduces duplicate keys or unexplained row multiplication.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define the spend question and control total|Define the spend question and control total]]
- **Constrains:** [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]] · [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Uses input:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]] · [[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution|M06 pilot cohort maturity and multi-SKU invoice cash attribution]]
- **Produces:** [[10_Knowledge/Model receivables, allocations, and as-of cutoff snapshots|Model receivables, allocations, and as-of cutoff snapshots]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]] · [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]]
