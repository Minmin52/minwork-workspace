---
id: "INT-TCO-MOQ"
type: "theory"
domain: "Commercial and lot economics"
aliases: ["perishable TCO", "MOQ discount trap", "usable unit cost", "relevant cost", "scrap loss"]
procurement_ids: ["K-TCO", "K-COST-DRIVERS", "K-SUPPLY-PLAN", "S-B04", "S-B05", "S-L14"]
management_modules: ["M04", "M05", "M06"]
kpi_ids: ["K04", "K05"]
source_ids: ["S-PROC-TCO", "S-MGMT-V3-PDF", "S-MGMT-VAL-CSV", "S-EXT-OPENSTAX-COST", "S-EXT-FAO-IAS2"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Translate TCO and MOQ into perishable lot economics

Compare supplier offers by total relevant cost per usable sold unit, not by headline invoice price. A lower unit price with an excessive minimum order quantity (`MOQ`) can raise real unit cost through spoilage. [[40_Sources/S-PROC-TCO|S-PROC-TCO · B04 & B05]] · [[40_Sources/S-EXT-OPENSTAX-COST|S-EXT-OPENSTAX-COST · L52 & L70–L89]]

## Theoretical foundation

Total Cost of Ownership (`TCO`) sums acquisition, handling, quality loss, and disposal costs across one equivalent service scope. For perishable goods, units ordered above the sellable shelf-life cap expire before sale. Under IFRS `IAS 2`, expired stock drops to zero Net Realisable Value (`NRV`) and hits profit immediately as an expense:

$$\text{Usable Acquisition Cost per Unit} = \frac{Q_{\text{ordered}} \times P_{\text{unit}}}{Q_{\text{sold}}}$$

$$\text{Batch Contribution (K04)} = (Q_{\text{sold}} \times P_{\text{sell}}) - (Q_{\text{ordered}} \times P_{\text{unit}}) - C_{\text{variable handling}} - C_{\text{disposal}}$$

> [!warning] The Naive Margin Trap (`VAL02`)
> Subtracting only the purchase cost of sold units omits expired stock loss (`K05`). That error overstates batch contribution and hides the true cost of high-MOQ discounts. [[40_Sources/S-MGMT-VAL-CSV|S-MGMT-VAL-CSV · VAL02]] · [[40_Sources/S-EXT-FAO-IAS2|S-EXT-FAO-IAS2 · L291–L301]]

## Apply the theory

1. Hold the currency, tax basis, and demand window identical across every supplier quote.
2. Identify only relevant future costs that change between options, and exclude sunk costs. [[40_Sources/S-EXT-OPENSTAX-COST|S-EXT-OPENSTAX-COST · L82–L115]]
3. Cap sellable units at customer demand within usable commercial shelf life.
4. Charge unsellable excess units to Recognised Scrap (`K05`) in the loss period.
5. Rank suppliers by Batch Contribution (`K04`) and usable cost per sold unit.

## Scope limits

- Subtract the entire batch purchase cost from batch profit only when zero saleable ending inventory remains.
- Under `IAS 2`, saleable ending stock stays on the balance sheet as an asset until sale or write-down.

## Related notes

- [[10_Knowledge/Size replenishment across protection period and shelf life|Size replenishment across protection period and shelf life]]
- [[20_Decision_Models/Evaluate a supplier discount with MOQ and payment trade-offs|Evaluate a supplier discount with MOQ and payment trade-offs]]
- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
