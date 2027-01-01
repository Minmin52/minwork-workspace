---
id: "TM-EXCEL-ERP-CTRL"
type: "tool"
domain: "Data and receivables"
module: "M09"
evidence_id: "E09"
aliases: ["kiểm soát Excel và Power Query", "ERP literacy", "E09", "trigger condition action", "automation control"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]", "[[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices]]"]
constrains: ["[[10_Knowledge/Clean and reconcile the spend ledger]]", "[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]"]
uses_input: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]"]
produces: ["[[10_Knowledge/Pilot AI document extraction with Finance controls]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Control Excel, Power Query, and ERP-assisted workflows

Use structured Excel Tables, Power Query profiling/merges, ERP document-state literacy, and bounded Trigger–Condition–Action automation only after the underlying process is reconciled and controlled. [[40_Sources/S-MGMT-V3#M09|S-MGMT-V3 · M09 · L1210–L1256]]

## Work through it

Keep raw source extracts immutable and separate from transformation queries and reporting tabs. Profile full columns (not just the first 1,000 rows), test join cardinality before merging, and embed `K08a/b/c` control totals on every refresh. For any automated flow or AI assistant (`E09`), document input source, cutoff, duplicate guard, data permissions, human reviewer, and rollback recovery path.

## Check the result

Pass the `E09` Assistant/Automation Test Log on held-out and adverse cases (duplicates, missing keys, permission limits) before allowing recurring operational use; add SQL or Power BI only when a verified data or JD trigger requires them.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]] · [[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices|Turn recurring work into auditable SOPs, RACI, and control matrices]]
- **Constrains:** [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]] · [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]]
- **Uses input:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]]
- **Produces:** [[10_Knowledge/Pilot AI document extraction with Finance controls|Pilot AI document extraction with Finance controls]]
