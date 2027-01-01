---
id: "PM-COLD-HOLD"
type: "playbook"
domain: "P2P and exceptions"
module: "M05"
kpi_ids: ["K03", "K05", "K08a", "K08b", "K08c"]
aliases: ["cold-chain discrepancy", "quality hold procedure", "invoice mismatch hold", "lỗi chuỗi lạnh", "chặn thanh toán hàng lạnh"]
source_ids: ["S-L08", "S-C17", "S-MGMT-METRICS", "S-MGMT-CASES", "P-LOG-FEFO", "P-FAO-GHP"]
requires: ["[[10_Knowledge/Distinguish physical receipt from acceptance]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Define receiving evidence for food supply in Vietnam]]"]
constrains: ["[[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness]]", "[[10_Knowledge/Run key-level reconciliation beyond net-zero variance]]"]
uses_input: ["[[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation]]"]
produces: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---

# Resolve a cold-chain delivery mismatch before payment

Run this playbook when chilled food arrives with missing units, short shelf life, or temperatures outside specification (`2°C to 8°C` for the simulated pasteurized milk case). This control blocks unsafe stock from `FEFO` inventory and blocks overpayment in Accounts Payable. [[40_Sources/P-FAO-GHP|P-FAO-GHP]] · [[40_Sources/P-LOG-FEFO|P-LOG-FEFO]]

## Step 1: Isolate goods and record physical receipt

Owner: Receiving Clerk and Quality Inspector.

1. Count arrived cartons and log physical arrival on the Goods Receipt Note (`GRN`).
2. Measure pulp or core carton temperature and record lot numbers and expiry dates.
3. Move warm, damaged, or expired cartons into a marked `Quality Hold` quarantine zone.
4. Post only passing cartons into usable `FEFO` inventory as the accepted quantity.

## Step 2: Reconcile invoice against accepted quantity

Owner: Accounts Payable Clerk.

1. Match the supplier invoice line against the purchase order line, contract price, and accepted quantity. [[40_Sources/S-C17|S-C17]]
2. Compute `K08a` (Net Variance), `K08b` (Unmatched Record Count), and `K08c` (Sum of Absolute Variances). [[40_Sources/S-MGMT-METRICS#K08|S-MGMT-METRICS · K08]]
3. Place the invoice on `Payment Hold` whenever `K08b > 0` or `K08c` exceeds approved tolerance.

## Step 3: Close discrepancy and update cash forecast

Owner: Procurement Buyer and Finance Manager.

1. Send a written discrepancy notice with temperature logs and signed `GRN` evidence to the supplier.
2. Require a signed Credit Note or a re-issued invoice matching the accepted quantity.
3. Release the `Payment Hold` only after Finance matches the Credit Note to the original invoice reference.
4. Update the dated payable amount in `K03` (Forecast Closing Cash) after formal closure.

> [!important] Authority Boundary
> Warehouse inspection never changes purchase order prices. Procurement expediting never authorizes partial payment without Finance approval.

## Worked demonstration

See Stage 5 of [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]] for a `40`-carton temperature breach (`1,000,000 VND` invoice hold).

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Define receiving evidence for food supply in Vietnam|Define receiving evidence for food supply in Vietnam]]
- **Constrains:** [[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness|Control perishable lots with FEFO, quality hold, and recall readiness]] · [[10_Knowledge/Run key-level reconciliation beyond net-zero variance|Run key-level reconciliation beyond net-zero variance]]
- **Uses input:** [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
- **Produces:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[20_Playbooks_and_Tools/Run a weekly 13-week rolling cash review|Run a weekly 13-week rolling cash review]]
