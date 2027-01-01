---
id: "KM-FIN-STATEMENTS"
type: "method"
domain: "Financial management"
module: "M01"
evidence_id: "E01"
aliases: ["báo cáo tài chính", "lợi nhuận và dòng tiền", "P&L balance sheet cash flow", "E01"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Separate cost, profit, cash, and working capital]]"]
constrains: ["[[10_Knowledge/Translate operational evidence into a 90-day plan and business case]]", "[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]"]
uses_input: ["[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
produces: ["[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]", "[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]", "[[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Read P&L, balance sheet, and cash flow as one linked system

Interpret income, asset balances, and cash movements together before diagnosing operational performance. Profit does not equal cash because inventory purchases, customer credit, and payable timing separate recognition from cash settlement. [[40_Sources/S-MGMT-V3#M01|S-MGMT-V3 · M01 · L390–L415]]

## Work through it

State the reporting period, cutoff date, currency, unit, and VAT basis first. Reconcile opening balances plus period flows to closing balances (`Assets = Liabilities + Equity`). Separate cash inflows/outflows from revenue and COGS so working-capital absorption (AR and inventory) stays visible. [[40_Sources/S-MGMT-CASES#VAL01|S-MGMT-CASES · VAL01]]

## Check the result

Verify control totals across all three statements and confirm whether an apparent profit improvement actually freed unrestricted cash. Flag local Vietnam Accounting Standards (VAS) and tax treatments with Finance before finalizing external or statutory interpretations.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Separate cost, profit, cash, and working capital|Separate cost, profit, cash, and working capital]]
- **Constrains:** [[10_Knowledge/Translate operational evidence into a 90-day plan and business case|Translate operational evidence into a 90-day plan and business case]] · [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]]
- **Uses input:** [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Produces:** [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]] · [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]] · [[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge|Explain budget variance using flexed budget and price-volume-cost bridge]]
