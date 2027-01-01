---
id: "K-SPEND-CLEAN"
type: "method"
domain: "Data and calculations"
module: "R3"
aliases: ["spend cleaning", "100-row case", "credit signs", "disposition"]
source_ids: ["S-B02", "S-L04"]
requires: ["[[10_Knowledge/Define the spend question and control total]]", "[[10_Knowledge/Keep raw data and reconcile a clean analysis]]", "[[10_Knowledge/Put packs and eaches on a common basis]]"]
constrains: ["[[10_Knowledge/Classify spend and test concentration]]", "[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
uses_input: ["[[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it]]"]
produces: ["[[10_Knowledge/Classify spend and test concentration]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Clean and reconcile the spend ledger

Process the spend file at its documented transaction grain. Assign an explicit keep, correct, or hold disposition backed by the original record. [[40_Sources/S-B02#Lines 21|S-B02 · 1.0 · L21–L34 · 5. Explanation]] · [[40_Sources/S-B02#Lines 35|S-B02 · 1.0 · L35–L48 · 6. Step-by-step workflow]]

## Work through it

Keep raw values, recognize credits with their proper sign, test duplicates and approved corrections, apply permitted currency and supplier mappings, and total by disposition. Compare row counts and amounts per currency before translation. [[40_Sources/S-B02#Lines 49|S-B02 · 1.0 · L49–L58 · 7. Worked examples — 30 analysis minutes]] · [[40_Sources/S-L04#Lines 46|S-L04 · 1.0 · L46–L58 · A controlled workflow - 25-minute planning block]]

## Check the result

Require a traceable raw-to-clean bridge and a concise open-issues list. Report whether the result supports the stated analysis or still depends on unresolved exceptions.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define the spend question and control total|Define the spend question and control total]] · [[10_Knowledge/Keep raw data and reconcile a clean analysis|Keep raw data and reconcile a clean analysis]] · [[10_Knowledge/Put packs and eaches on a common basis|Put packs and eaches on a common basis]]
- **Constrains:** [[10_Knowledge/Classify spend and test concentration|Classify spend and test concentration]] · [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Uses input:** [[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it|Read the R3 100-row spend input and reconcile it]]
- **Produces:** [[10_Knowledge/Classify spend and test concentration|Classify spend and test concentration]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]]
