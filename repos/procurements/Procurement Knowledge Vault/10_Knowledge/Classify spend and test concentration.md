---
id: "K-SPEND-PATTERNS"
type: "method"
domain: "Data and calculations"
module: "R3"
aliases: ["category spend", "concentration", "Pareto", "supplier grouping"]
source_ids: ["S-B03"]
requires: ["[[10_Knowledge/Clean and reconcile the spend ledger]]"]
constrains: ["[[10_Knowledge/Choose competition, lots, and fallback deliberately]]", "[[10_Knowledge/Test competition and deliverable capacity]]"]
uses_input: ["[[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it]]"]
produces: ["[[10_Knowledge/Build a shortlist and use Kraljic at category level]]", "[[10_Knowledge/Turn market research into a sourcing decision]]", "[[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization]]", "[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Classify spend and test concentration

Group the reconciled spend at the category and supplier/entity grain that matches the decision. Keep unmapped spend and cases with incomplete evidence visible. [[40_Sources/S-B03#Lines 21|S-B03 · 1.0 · L21–L34 · 5. Explanation]] · [[40_Sources/S-B03#Lines 35|S-B03 · 1.0 · L35–L46 · 6. Workflow]]

## Work through it

Check mapping and entity keys, total the relevant spend, calculate share with the declared denominator, and investigate high concentrations or recurring small transactions. Validate a sample back to ledger lines. [[40_Sources/S-B03#Lines 47|S-B03 · 1.0 · L47–L54 · 7. Worked example — 30 analysis minutes]]

## Check the result

Give stakeholders the amount, denominator, evidence, risk hypothesis, and follow-up question. A large share can trigger investigation while supplier capacity and market alternatives still need separate evidence.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]]
- **Constrains:** [[10_Knowledge/Choose competition, lots, and fallback deliberately|Choose competition, lots, and fallback deliberately]] · [[10_Knowledge/Test competition and deliverable capacity|Test competition and deliverable capacity]]
- **Uses input:** [[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it|Read the R3 100-row spend input and reconcile it]]
- **Produces:** [[10_Knowledge/Build a shortlist and use Kraljic at category level|Build a shortlist and use Kraljic at category level]] · [[10_Knowledge/Turn market research into a sourcing decision|Turn market research into a sourcing decision]] · [[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization|Review existing SKU assortment using relevant costs and cannibalization]] · [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]]
