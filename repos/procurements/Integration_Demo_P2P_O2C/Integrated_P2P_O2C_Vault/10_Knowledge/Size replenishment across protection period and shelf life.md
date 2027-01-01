---
id: "INT-REPLENISH-FEFO"
type: "theory"
domain: "Supply and inventory"
aliases: ["protection period", "periodic review", "order-up-to", "FEFO", "shelf life cap"]
procurement_ids: ["K-SUPPLY-PLAN", "K-FOOD-SUPPLY", "S-L14"]
management_modules: ["M05"]
kpi_ids: ["K06", "K07", "K10"]
source_ids: ["S-PROC-PLAN", "S-MGMT-V3-PDF", "S-MGMT-VAL-CSV", "S-EXT-MIT-INV", "S-EXT-FAO-FEFO"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Size replenishment across protection period and shelf life

Calculate periodic replenishment demand across lead time plus review period, then cap each order at usable shelf-life capacity. Ordering only for lead time causes stockouts before the next review arrives. [[40_Sources/S-EXT-MIT-INV|S-EXT-MIT-INV · L44–L51]] · [[40_Sources/S-MGMT-VAL-CSV|S-MGMT-VAL-CSV · VAL12]]

## Theoretical foundation

In a periodic review (`R, S`) system, planners check stock once every `R` days and wait `L` days for delivery. An order placed today must cover demand until the following cycle arrives. MIT supply chain models define this exposure window as the Protection Period:

$$\text{Protection Period} = L + R$$

$$\text{Target Inventory Position } (S) = D_{\text{daily}} \times (L + R) + \text{Safety Stock}$$

$$\text{Order Quantity } (Q) = \min\!\left(S - \text{IP},\, Q_{\text{shelf-life cap}}\right)$$

Here `IP` equals on-hand usable stock plus on-order stock minus backorders. Procurement `L14` excludes quarantined or expired stock from usable supply before calculating `Q`. [[40_Sources/S-PROC-PLAN|S-PROC-PLAN · L14]]

> [!important] Physical Rotation vs Accounting Cost
> First-Expired, First-Out (`FEFO`) governs physical dispatch of safe lots in cold-chain warehouses. `FEFO` is not an accounting cost formula under `IAS 2` and never authorizes shipping unsafe near-expiry food. [[40_Sources/S-EXT-FAO-FEFO|S-EXT-FAO-FEFO · L49 & L55–L79]] · [[40_Sources/S-MGMT-V3-PDF|S-MGMT-V3-PDF · Audit V2]]

## Apply the theory

1. Add supplier lead time (`L`) and review interval (`R`) to set the protection period.
2. Remove damaged, expired, and Quality Hold stock from usable inventory position (`IP`).
3. Measure forecast error with `K10` (Forecast WAPE and Bias) before sizing any buffer stock.
4. Compare required `Q` against supplier `MOQ`, pack increments, and customer minimum remaining shelf life (`K06`).
5. Record batch numbers and expiry dates at receiving, and dispatch eligible lots by `FEFO` to protect `K07` (OTIF).

## Scope limits

- Deterministic demand formulas assume steady daily demand and require safety-stock adjustments when demand varies.
- Check SKU-specific temperature limits (`2°C to 8°C` for chilled dairy) with Quality owners before setting shelf-life caps.

## Related notes

- [[10_Knowledge/Translate TCO and MOQ into perishable lot economics|Translate TCO and MOQ into perishable lot economics]]
- [[10_Knowledge/Protect payables and cash during receiving discrepancies|Protect payables and cash during receiving discrepancies]]
- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
