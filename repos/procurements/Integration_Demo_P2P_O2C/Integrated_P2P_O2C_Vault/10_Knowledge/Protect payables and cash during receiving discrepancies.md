---
id: "INT-P2P-HOLD"
type: "theory"
domain: "Receiving and P2P controls"
aliases: ["receipt vs acceptance", "invoice hold", "cold-chain discrepancy", "reconciliation controls", "K08"]
procurement_ids: ["K-ACCEPT", "K-INVOICE-MISMATCH", "K-FOOD-SUPPLY", "S-L08", "S-C17"]
management_modules: ["M02", "M05", "M08"]
kpi_ids: ["K05", "K08a", "K08b", "K08c"]
source_ids: ["S-PROC-C17", "S-MGMT-METRICS-CSV", "S-MGMT-VAL-CSV", "S-EXT-FAO-FEFO"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Protect payables and cash during receiving discrepancies

Separate physical arrival from quality acceptance, and hold every mismatched invoice before Accounts Payable releases cash. Paying an unverified invoice transfers supplier quality failures directly onto buyer cash flow. [[40_Sources/S-PROC-C17|S-PROC-C17 · L08 & C17]] · [[40_Sources/S-EXT-FAO-FEFO|S-EXT-FAO-FEFO · L49 & L66]]

## Theoretical foundation

Physical receipt proves only that cartons reached the dock. Acceptance requires an appointed role to inspect quantity, temperature (`2°C to 8°C` for chilled dairy), lot codes, and expiry dates against the purchase order. When a supplier bills more units than the warehouse accepted, Management V3 enforces three reconciliation controls (`K08a`, `K08b`, `K08c`):

$$\text{K08a (Net Variance)} = \sum \text{Invoiced Amount} - \sum \text{Accepted PO Amount}$$

$$\text{K08c (Sum of Absolute Variances)} = \sum \left|\text{Invoiced}_{i} - \text{Accepted}_{i}\right|$$

> [!warning] The Net-Zero Trap (`VAL09`)
> A zero net variance (`K08a = 0`) can mask offsetting errors of `+50` and `-50` across different lines. Always check `K08b` (Unmatched Record Count) and `K08c` (Sum of Absolute Variances) together. [[40_Sources/S-MGMT-VAL-CSV|S-MGMT-VAL-CSV · VAL09]]

## Apply the theory

1. Record arrived cartons on the Goods Receipt Note (`GRN`) as a physical observation.
2. Inspect temperature and expiry dates, and move failing cartons into physical `Quality Hold` quarantine immediately. [[40_Sources/S-EXT-FAO-FEFO|S-EXT-FAO-FEFO · L49]]
3. Post only passing cartons as the accepted quantity against the exact purchase order line and version.
4. Match the supplier invoice against the accepted quantity using `K08a`, `K08b`, and `K08c`.
5. Place any mismatched invoice on `Payment Hold` until the supplier issues a signed Credit Note or corrected invoice.
6. Update `K03` (Forecast Closing Cash) only after authorized discrepancy closure.

## Scope limits

- Expediting replacement cartons never authorizes partial payment or a silent purchase order change.
- Check any supplier bank-account change through an independent trusted callback before releasing payment.

## Related notes

- [[10_Knowledge/Size replenishment across protection period and shelf life|Size replenishment across protection period and shelf life]]
- [[20_Decision_Models/Resolve a cold-chain delivery mismatch before payment|Resolve a cold-chain delivery mismatch before payment]]
- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
