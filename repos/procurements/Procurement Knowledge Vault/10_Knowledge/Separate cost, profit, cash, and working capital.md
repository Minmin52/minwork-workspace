---
id: "K-CASH-BASICS"
type: "definition"
domain: "Data and calculations"
module: "R0"
aliases: ["profit vs cash", "expense", "payables", "working capital"]
source_ids: ["S-L03"]
constrains: ["[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
produces: ["[[10_Knowledge/Model when cash is needed]]", "[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]", "[[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Separate cost, profit, cash, and working capital

Distinguish the time a cost or revenue is recognized from the date cash actually moves. A commercial decision can change funding dates while leaving nominal cost unchanged. [[40_Sources/S-L03#Lines 30|S-L03 · 1.0 · L30–L39 · Cost, expense, revenue and profit]] · [[40_Sources/S-L03#Lines 40|S-L03 · 1.0 · L40–L61 · Cash flow: put events on dates]]

## Work through it

Build an event list with the amount, currency, document, recognition expectation, cash date, and owner. Link remaining balances to inventory, receivables, and payables on the same cutoff. For an operating working-capital view specify the included balances before comparing periods. [[40_Sources/S-L03#Lines 62|S-L03 · 1.0 · L62–L69 · Working capital: a snapshot, not a bank balance - reasoning 25 minutes]]

## Check the result

Compare the result to purchase commitments, budget, and cash forecast separately. Investigate unallocated receipts, timing and stock changes before treating a movement as a durable cash improvement.

## Related decisions and evidence

- **Constrains:** [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
- **Produces:** [[10_Knowledge/Model when cash is needed|Model when cash is needed]] · [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]] · [[10_Knowledge/Manage working capital drivers DSO, DIO, and DPO on valid bases|Manage working capital drivers DSO, DIO, and DPO on valid bases]]
