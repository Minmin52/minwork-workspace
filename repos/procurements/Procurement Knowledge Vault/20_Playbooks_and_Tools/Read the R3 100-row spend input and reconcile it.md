---
id: "T-SPEND"
type: "tool"
domain: "Data and calculations"
module: "R3"
aliases: ["spend file", "spend dataset", "data cleanup"]
source_ids: ["S-SPEND", "S-B01", "S-B02"]
requires: ["[[10_Knowledge/Define the spend question and control total]]", "[[10_Knowledge/Keep raw data and reconcile a clean analysis]]"]
constrains: ["[[10_Knowledge/Clean and reconcile the spend ledger]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]"]
uses_input: ["[[10_Knowledge/Clean and reconcile the spend ledger]]"]
produces: ["[[10_Knowledge/Classify spend and test concentration]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Read the R3 100-row spend input and reconcile it

Use the R3 raw learner CSV to practice lineage, dispositions, duplicate review, and a qualified spend total. This synthetic data represents classroom transactions. [[40_Sources/S-SPEND|S-SPEND · R3 100-row learner input; byte pin · all]] · [[40_Sources/S-B01#Lines 25|S-B01 · 1.0 · L25–L38 · 5. Explanation: establish meaning before adding]]

## Work through it

Import a separate working copy. Apply B02's documented corrections or hold a row when evidence is insufficient. Keep IDs, amounts and currencies immutable in the raw sheet. [[40_Sources/S-B02#Lines 35|S-B02 · 1.0 · L35–L48 · 6. Step-by-step workflow]]

## Check the result

Deliver a corrected table with a disposition for every row, per-currency totals and a check log.

## Related work

- [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define the spend question and control total|Define the spend question and control total]] · [[10_Knowledge/Keep raw data and reconcile a clean analysis|Keep raw data and reconcile a clean analysis]]
- **Constrains:** [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]]
- **Uses input:** [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]]
- **Produces:** [[10_Knowledge/Classify spend and test concentration|Classify spend and test concentration]]
