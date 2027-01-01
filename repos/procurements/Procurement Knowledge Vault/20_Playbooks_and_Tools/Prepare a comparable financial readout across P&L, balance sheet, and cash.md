---
id: "PM-FIN-READOUT"
type: "playbook"
domain: "Financial management"
module: "M01"
evidence_id: "E01"
aliases: ["financial readout", "E01", "P&L readout", "báo cáo tài chính so sánh", "profit vs cash readout"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Separate cost, profit, cash, and working capital]]", "[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]"]
constrains: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]"]
uses_input: ["[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
produces: ["[[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline]]", "[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---

# Prepare a comparable financial readout across P&L, balance sheet, and cash

Build deliverable `E01` before diagnosing receivables, budget variance, or product profitability. One readout links profit, asset balances, and unrestricted cash on the same cutoff basis. [[40_Sources/S-MGMT-V3#M01|S-MGMT-V3 · M01 · L390–L415]]

## Required field blueprint (`E01`)

Follow `Template_Fields_V3.csv` (`FIELD_BLUEPRINT_ONLY_NOT_FORMULA_WORKBOOK`):

| Field group | Required metadata |
| --- | --- |
| Identity and scope | `Report`, `Period`, `Cutoff`, `Unit`, `VAT basis`, `Source`, `Owner` |
| Comparison logic | `Definition`, `Comparison`, `Variance` |
| Decision follow-up | `Question`, `Evidence`, `Action` |

## Work through it

1. State the reporting period, cutoff date, currency, unit, and VAT basis on line 1.
2. Link each figure to its source ledger or extract and name the data owner.
3. Reconcile opening balances plus period flows to closing balances (`Assets = Liabilities + Equity`).
4. Separate cash receipts and payments from revenue, cost of goods sold, and inventory balances. [[40_Sources/S-MGMT-CASES#VAL01|S-MGMT-CASES · VAL01]]
5. Compare actuals against one stated baseline and label whether each variance affects profit, cash, or both.
6. Write one clear management question, attach supporting evidence, and assign one owner action.

## Check the result

Confirm that control totals tie across all three statements before presenting the readout. For `VAL01`, closing cash `20`, inventory `40`, and receivables `60` equal total assets `120` and equity `120` while profit is `20`. Flag Vietnam Accounting Standards (`VAS`) and tax interpretations for Finance review.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Separate cost, profit, cash, and working capital|Separate cost, profit, cash, and working capital]] · [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]]
- **Constrains:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]]
- **Uses input:** [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Produces:** [[20_Playbooks_and_Tools/Build a reconciled 30-day AR baseline|Build a reconciled 30-day AR baseline]] · [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
