---
id: "IDX-TOPICS"
type: "index"
domain: "Indexes"
review_status: "source_checked"
last_verified: "2026-12-11"
---

# Topics and Cross-Domain Bridges

This index maps Procurement Part A to C lessons to Management V3 modules (`M01` to `M06`) and KPIs (`K01` to `K10`).

## Theoretical bridge notes (`10_Knowledge/`)

| Note ID | Note | Procurement scope | Management scope | Linked KPIs |
| --- | --- | --- | --- | --- |
| `INT-P2P-O2C` | [[10_Knowledge/Link P2P commitments to O2C cash conversion\|Link P2P commitments to O2C cash conversion]] | `L03`, `B07` (`K-CASH-BASICS`, `K-OPERATIONS-CASH`) | `M01`, `M02`, `M03` | `K01`, `K02`, `K03` |
| `INT-TCO-MOQ` | [[10_Knowledge/Translate TCO and MOQ into perishable lot economics\|Translate TCO and MOQ into perishable lot economics]] | `B04`, `B05`, `L14` (`K-TCO`, `K-COST-DRIVERS`) | `M04`, `M05`, `M06-SP03` | `K04`, `K05` |
| `INT-REPLENISH-FEFO` | [[10_Knowledge/Size replenishment across protection period and shelf life\|Size replenishment across protection period and shelf life]] | `L14`, `B10`, `B12` (`K-SUPPLY-PLAN`, `K-FOOD-SUPPLY`) | `M05` | `K06`, `K07`, `K10` |
| `INT-CASH-PEAK` | [[10_Knowledge/Test payment terms against batch peak funding\|Test payment terms against batch peak funding]] | `L03`, `B07`, `C03` (`K-PAYMENT-TIMING`) | `M03`, `M06-SP03` | `K03` |
| `INT-BUDGET-BRIDGE` | [[10_Knowledge/Reconcile procurement price and volume in flexible budgets\|Reconcile procurement price and volume in flexible budgets]] | `B04`, `B08` (`K-COST-DRIVERS`, `K-BENEFITS`) | `M04` | `K09` |
| `INT-P2P-HOLD` | [[10_Knowledge/Protect payables and cash during receiving discrepancies\|Protect payables and cash during receiving discrepancies]] | `L08`, `L10`, `C16`, `C17` (`K-ACCEPT`, `K-INVOICE-MISMATCH`) | `M02`, `M05`, `M08` | `K05`, `K08a`, `K08b`, `K08c` |

## Decision models (`20_Decision_Models/`)

- [[20_Decision_Models/Evaluate a supplier discount with MOQ and payment trade-offs|MOD-MOQ-GATE: Evaluate a supplier discount with MOQ and payment trade-offs]]
- [[20_Decision_Models/Resolve a cold-chain delivery mismatch before payment|MOD-COLD-HOLD: Resolve a cold-chain delivery mismatch before payment]]

## Simulated case (`30_Cases/`)

- [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01: Vietnam chilled dairy distribution P2P to O2C simulation]]
- Raw verifiable dataset: `30_Cases/CASE_VN_DAIRY_01_Dataset.csv`
