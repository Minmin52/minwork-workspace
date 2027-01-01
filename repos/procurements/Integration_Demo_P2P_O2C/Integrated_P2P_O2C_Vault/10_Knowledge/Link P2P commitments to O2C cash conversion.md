---
id: "INT-P2P-O2C"
type: "theory"
domain: "Working capital and cash"
aliases: ["P2P to O2C", "cash conversion cycle", "cash operating cycle", "working capital bridge"]
procurement_ids: ["K-CASH-BASICS", "K-OPERATIONS-CASH", "S-L03", "S-B07"]
management_modules: ["M01", "M02", "M03"]
kpi_ids: ["K01", "K02", "K03"]
source_ids: ["S-PROC-CASH", "S-MGMT-V3-PDF", "S-MGMT-METRICS-CSV", "S-EXT-ACCA-WC"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Link P2P commitments to O2C cash conversion

Translate every purchase commitment into dated inventory, payable, and cash events across one shared cutoff. Profit does not equal cash, so Procurement and Finance must track timing together. [[40_Sources/S-PROC-CASH|S-PROC-CASH · L03 & B07]] · [[40_Sources/S-EXT-ACCA-WC|S-EXT-ACCA-WC · L539–L558]]

## Theoretical foundation

Procure-to-Pay (`P2P`) sets supplier lead time, order quantity, and payment terms. Order-to-Cash (`O2C`) sets customer delivery, invoicing, and receivable collection dates. Both flows meet inside the Cash Conversion Cycle (`CCC`):

$$\text{CCC} = \text{DIO} + \text{DSO} - \text{DPO}$$

- `DIO` (Days Inventory Outstanding) measures days that stock sits in storage before sale.
- `DSO` (Days Sales Outstanding) measures days until customers pay accepted invoices.
- `DPO` (Days Payable Outstanding) measures days until the buyer pays accepted supplier invoices.

> [!note] ACCA Liquidity and Profitability Trade-Off
> A longer cash conversion cycle ties up cash and increases insolvency risk. Cutting stock too sharply harms service levels and lowers sales. [[40_Sources/S-EXT-ACCA-WC|S-EXT-ACCA-WC · L465–L480]]

## Apply the theory

1. Set one cutoff date for inventory, receivables (`AR`), and payables (`AP`).
2. List every purchase order commitment, expected acceptance date, and contractual payment date.
3. Pair supplier outflow dates (`DPO`) with warehouse holding days (`DIO`) and customer receipt dates (`DSO`).
4. Separate accounting expense recognition from actual bank settlement dates.
5. Check `K01` (Overdue Receivables), `K02` (Unallocated Cash), and `K03` (Forecast Closing Cash) on the same calendar. [[40_Sources/S-MGMT-METRICS-CSV|S-MGMT-METRICS-CSV · K01–K03]]

## Scope limits

- Period-end ratios approximate average balances and can hide intraday or intraweek funding gaps.
- Always pair `CCC` ratios with dated cash forecasts from [[10_Knowledge/Test payment terms against batch peak funding|Test payment terms against batch peak funding]].

## Related notes

- [[10_Knowledge/Test payment terms against batch peak funding|Test payment terms against batch peak funding]]
- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
