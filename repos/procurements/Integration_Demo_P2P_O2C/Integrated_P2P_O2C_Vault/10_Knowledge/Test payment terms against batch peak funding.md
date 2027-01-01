---
id: "INT-CASH-PEAK"
type: "theory"
domain: "Working capital and cash"
aliases: ["peak funding", "payment terms", "overlapping batches", "daily cash trough", "funding gap"]
procurement_ids: ["K-PAYMENT-TIMING", "K-CASH-BASICS", "S-B07", "S-L03"]
management_modules: ["M03", "M06"]
kpi_ids: ["K03"]
source_ids: ["S-PROC-CASH", "S-MGMT-V3-PDF", "S-MGMT-VAL-CSV", "S-EXT-ACCA-WC"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Test payment terms against batch peak funding

Model dated cash inflows and outflows across overlapping replenishment batches before signing shorter supplier payment terms. Profitable batches still break liquidity when supplier payments fall due before customer receipts clear. [[40_Sources/S-PROC-CASH|S-PROC-CASH · B07]] · [[40_Sources/S-MGMT-VAL-CSV|S-MGMT-VAL-CSV · VAL14, VAL15 & VAL23]]

## Theoretical foundation

Procurement payment terms (`Net 15`, `Net 30`, or advance deposits) anchor the exact calendar date of each cash outflow. When weekly replenishment overlaps with long customer receivables (`DSO`), a distributor funds two or more batches before collecting revenue from Batch 1:

$$\text{Cash}_{t} = \text{Cash}_{t-1} + \text{AR Inflows}_{t} - \text{AP Outflows}_{t} - \text{Operating Outflows}_{t}$$

$$\text{Peak Funding} = \text{Cash}_{0} - \min_{t}(\text{Cash}_{t})$$

$$\text{Funding Gap} = \max\!\left(0,\, \text{Minimum Cash Floor} - \min_{t}(\text{Cash}_{t})\right)$$

> [!warning] Weekly Closing Balances Hide Daily Shortfalls (`VAL23`)
> A week can end with positive cash even when a supplier payment hits mid-week before customer cash arrives. Always test daily dates during tight cash windows. [[40_Sources/S-MGMT-VAL-CSV|S-MGMT-VAL-CSV · VAL23]]

## Apply the theory

1. Build a daily or event-dated cash ledger from contractual payment triggers and accepted delivery dates.
2. Separate unrestricted bank cash from restricted or conditional funds under `K03` (Forecast Closing Cash).
3. Record each purchase obligation once, and avoid double-counting an open purchase order and its posted invoice.
4. Model at least two overlapping replenishment batches alongside payroll, rent, and fixed cold-room costs.
5. Escalate any negative trough below the approved Minimum Cash floor to Finance before approving the supplier quote.

## Scope limits

- Shifting every customer receipt later does not always raise peak funding if the cash trough already occurs before the first inflow (`VAL17`).
- Check tax cash timing and credit facilities with Finance before treating modeled cash as available liquidity.

## Related notes

- [[10_Knowledge/Link P2P commitments to O2C cash conversion|Link P2P commitments to O2C cash conversion]]
- [[20_Decision_Models/Evaluate a supplier discount with MOQ and payment trade-offs|Evaluate a supplier discount with MOQ and payment trade-offs]]
- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
