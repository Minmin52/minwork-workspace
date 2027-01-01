---
id: "INT-BUDGET-BRIDGE"
type: "theory"
domain: "Commercial and lot economics"
aliases: ["flexible budget", "flexed budget", "purchase price variance", "volume variance", "benefits baseline"]
procurement_ids: ["K-COST-DRIVERS", "K-BENEFITS", "S-B04", "S-B08"]
management_modules: ["M04"]
kpi_ids: ["K09"]
source_ids: ["S-PROC-TCO", "S-MGMT-METRICS-CSV", "S-MGMT-VAL-CSV", "S-EXT-ACCA-FLEX"]
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Reconcile procurement price and volume in flexible budgets

Use a flexed budget to separate sales volume changes from procurement price and cost performance. Comparing actual spend directly to a static budget hides unit-price overruns behind volume shifts. [[40_Sources/S-EXT-ACCA-FLEX|S-EXT-ACCA-FLEX · L445–L475]] · [[40_Sources/S-MGMT-VAL-CSV|S-MGMT-VAL-CSV · VAL11]]

## Theoretical foundation

ACCA defines two separate tools. A **flexible budget** forecasts costs across multiple volumes before the period starts. A **flexed budget** recalculates expected costs at the actual volume achieved at period end:

$$\text{Total Cost } (y) = \text{Fixed Cost } (a) + (\text{Variable Cost per Unit } (b) \times \text{Actual Volume } (x))$$

$$\text{Total Profit Variance (K09)} = \text{Volume Variance} + \text{Price Variance} + \text{Purchase Cost Variance} + \text{Fixed Cost Variance}$$

Procurement cost-driver bridges (`B04`) and savings baselines (`B08`) connect directly to the flexed budget. Realized procurement savings exist only when actual accepted unit cost beats the locked baseline at equal volume and scope. [[40_Sources/S-PROC-TCO|S-PROC-TCO · B04 & B08]]

> [!note] Keep Fixed Costs Unchanged When Flexing
> Variable purchase and handling costs scale linearly with actual units inside normal capacity. Fixed costs stay equal to the original budget unless volume crosses a stepped-cost threshold. [[40_Sources/S-EXT-ACCA-FLEX|S-EXT-ACCA-FLEX · L457–L466]]

## Apply the theory

1. Lock the original static budget (`Budget Profit`) and never overwrite it during the period.
2. Flex budgeted revenue and variable unit costs to actual sold volume to compute `Flexed Profit`.
3. Subtract `Budget Profit` from `Flexed Profit` to isolate the Sales Volume Variance.
4. Compare actual purchase unit cost against standard unit cost across actual volume to measure Procurement Purchase Price Variance.
5. Reconcile all variance lines so their sum matches `Actual Profit - Budget Profit` (`K09`) exactly.

## Scope limits

- Linear flexing holds only inside the relevant capacity range without stepped fixed-cost jumps.
- Never claim volume-driven spend drops as negotiated procurement price savings.

## Related notes

- [[10_Knowledge/Translate TCO and MOQ into perishable lot economics|Translate TCO and MOQ into perishable lot economics]]
- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|Vietnam chilled dairy distribution P2P to O2C simulation]]
