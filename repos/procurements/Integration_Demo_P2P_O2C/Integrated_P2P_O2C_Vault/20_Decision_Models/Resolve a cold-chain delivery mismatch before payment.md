---
id: "MOD-COLD-HOLD"
type: "decision_model"
domain: "Receiving and P2P controls"
aliases: ["cold-chain discrepancy", "quality hold procedure", "invoice mismatch hold", "three-way match"]
procurement_ids: ["K-ACCEPT", "K-INVOICE-MISMATCH", "K-FOOD-SUPPLY", "S-L08", "S-C17"]
management_modules: ["M02", "M05", "M08"]
kpi_ids: ["K03", "K05", "K08a", "K08b", "K08c"]
source_ids: ["S-PROC-C17", "S-MGMT-METRICS-CSV", "S-MGMT-VAL-CSV", "S-EXT-FAO-FEFO"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Resolve a cold-chain delivery mismatch before payment

Run this procedure when chilled food arrives with missing units, short shelf life, or temperatures outside specification (`2°C to 8°C`). This control keeps unsafe stock out of `FEFO` inventory and blocks overpayment in Accounts Payable.

## Step 1: Isolate goods and record physical receipt

Owner: Receiving Clerk and Quality Inspector.

1. Count arrived cartons and record the exact physical arrival on the Goods Receipt Note (`GRN`).
2. Measure pulp or core carton temperature and record lot numbers and expiry dates. [[40_Sources/S-EXT-FAO-FEFO|S-EXT-FAO-FEFO · L49 & L66]]
3. Move warm, damaged, or expired cartons into a marked `Quality Hold` quarantine zone immediately.
4. Post only passing cartons into usable `FEFO` inventory as the accepted quantity.

## Step 2: Reconcile invoice against accepted quantity

Owner: Accounts Payable Clerk.

1. Match the supplier invoice line against the purchase order line, contract price, and accepted quantity.
2. Compute `K08a` (Net Variance), `K08b` (Unmatched Record Count), and `K08c` (Sum of Absolute Variances). [[40_Sources/S-MGMT-METRICS-CSV|S-MGMT-METRICS-CSV · K08a–K08c]]
3. Place the invoice on `Payment Hold` whenever `K08b > 0` or `K08c` exceeds zero tolerance.

## Step 3: Close discrepancy and update cash forecast

Owner: Procurement Buyer and Finance Manager.

1. Send a written discrepancy notice with temperature logs and signed `GRN` evidence to the supplier.
2. Require a signed Credit Note or a re-issued invoice that matches the accepted quantity.
3. Close the `Payment Hold` only after Finance checks the Credit Note against the original invoice reference.
4. Update the dated payable amount in `K03` (Forecast Closing Cash) after formal closure. [[10_Knowledge/Protect payables and cash during receiving discrepancies|Protect payables and cash during receiving discrepancies]]

> [!important] Authority Boundary
> Warehouse inspection never changes purchase order prices, and Procurement expediting never authorizes partial payment without Finance sign-off.

## Worked demonstration

See Stage 5 of [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]] for a `40`-carton temperature breach (`1,000,000 VND` invoice hold).
