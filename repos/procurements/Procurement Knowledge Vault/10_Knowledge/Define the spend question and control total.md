---
id: "K-SPEND-SCOPE"
type: "method"
domain: "Data and calculations"
module: "R3"
aliases: ["spend analysis", "period", "net spend", "scope of spend"]
source_ids: ["S-B01"]
constrains: ["[[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it]]", "[[10_Knowledge/Classify spend and test concentration]]"]
uses_input: ["[[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it]]"]
produces: ["[[10_Knowledge/Keep raw data and reconcile a clean analysis]]", "[[10_Knowledge/Clean and reconcile the spend ledger]]", "[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Define the spend question and control total

Define the decision, period, business unit, transaction grain, statuses, currency, and tax basis before aggregating spend. [[40_Sources/S-B01#Lines 25|S-B01 · 1.0 · L25–L38 · 5. Explanation: establish meaning before adding]] · [[40_Sources/S-B01#Lines 39|S-B01 · 1.0 · L39–L50 · 6. Workflow]]

## Work through it

Read the data dictionary and reconcile to a stated control total. Decide how returns, canceled documents, intercompany lines, and missing evidence should be treated for the question. Document exclusions by reason. 

## Check the result

Deliver a qualified scope note, source register, and initial control totals. Separate opportunity hypotheses from an approved action or realized benefit.

## Related decisions and evidence

- **Constrains:** [[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it|Read the R3 100-row spend input and reconcile it]] · [[10_Knowledge/Classify spend and test concentration|Classify spend and test concentration]]
- **Uses input:** [[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it|Read the R3 100-row spend input and reconcile it]]
- **Produces:** [[10_Knowledge/Keep raw data and reconcile a clean analysis|Keep raw data and reconcile a clean analysis]] · [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]] · [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]]
