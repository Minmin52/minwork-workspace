# Graph Report - Integrated_P2P_O2C_Vault  (2026-12-11)

## Corpus Check
- 22 files · ~4,500 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 22 nodes · 56 edges · 3 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- P2P-O2C Cluster 0
- P2P-O2C Cluster 1
- P2P-O2C Cluster 2

## God Nodes (most connected - your core abstractions)
1. `Translate TCO and MOQ into perishable lot economics` - 9 edges
2. `Size replenishment across protection period and shelf life` - 9 edges
3. `Evaluate a supplier discount with MOQ and payment trade-offs` - 9 edges
4. `Vietnam chilled dairy distribution P2P to O2C simulation` - 9 edges
5. `Link P2P commitments to O2C cash conversion` - 8 edges
6. `Test payment terms against batch peak funding` - 7 edges
7. `Reconcile procurement price and volume in flexible budgets` - 7 edges
8. `Protect payables and cash during receiving discrepancies` - 7 edges
9. `Management V3 Validation Cases VAL01 to VAL23 (CSV via markitdown)` - 7 edges
10. `Resolve a cold-chain delivery mismatch before payment` - 6 edges

## Surprising Connections (you probably didn't know these)
- `Size replenishment across protection period and shelf life` --cites--> `MIT OCW - Supply Chain Planning Summary (PDF via markitdown)`  [EXTRACTED]
  10_Knowledge/Size replenishment across protection period and shelf life.md → 40_Sources/S-EXT-MIT-INV.md
- `Link P2P commitments to O2C cash conversion` --cites--> `Management V3 Metric Dictionary K01 to K12 (CSV via markitdown)`  [EXTRACTED]
  10_Knowledge/Link P2P commitments to O2C cash conversion.md → 40_Sources/S-MGMT-METRICS-CSV.md
- `Translate TCO and MOQ into perishable lot economics` --cites--> `Operations Manager Roadmap V3 (PDF via markitdown)`  [EXTRACTED]
  10_Knowledge/Translate TCO and MOQ into perishable lot economics.md → 40_Sources/S-MGMT-V3-PDF.md
- `Translate TCO and MOQ into perishable lot economics` --cites--> `Management V3 Validation Cases VAL01 to VAL23 (CSV via markitdown)`  [EXTRACTED]
  10_Knowledge/Translate TCO and MOQ into perishable lot economics.md → 40_Sources/S-MGMT-VAL-CSV.md
- `Translate TCO and MOQ into perishable lot economics` --cites--> `OpenStax - Identify Relevant Information for Decision-Making (HTML via markitdown)`  [EXTRACTED]
  10_Knowledge/Translate TCO and MOQ into perishable lot economics.md → 40_Sources/S-EXT-OPENSTAX-COST.md

## Communities (3 total, 0 thin omitted)

### Community 0 - "P2P-O2C Cluster 0"
Cohesion: 0.47
Nodes (9): Vietnam chilled dairy distribution P2P to O2C simulation, Protect payables and cash during receiving discrepancies, Size replenishment across protection period and shelf life, Resolve a cold-chain delivery mismatch before payment, Logistics Cluster - General Storage Guidelines for Perishable Food (HTML via markitdown), Management V3 Metric Dictionary K01 to K12 (CSV via markitdown), Management V3 Validation Cases VAL01 to VAL23 (CSV via markitdown), Procurement Knowledge Vault - Receipt, Acceptance, and Invoice Discrepancy Hold (+1 more)

### Community 1 - "P2P-O2C Cluster 1"
Cohesion: 0.36
Nodes (8): Reconcile procurement price and volume in flexible budgets, Translate TCO and MOQ into perishable lot economics, Evaluate a supplier discount with MOQ and payment trade-offs, ACCA - All About Budgeting Part 1 (HTML via markitdown), IFRS Foundation - IAS 2 Inventories Overview (HTML via markitdown), MIT OCW - Supply Chain Planning Summary (PDF via markitdown), OpenStax - Identify Relevant Information for Decision-Making (HTML via markitdown), Procurement Knowledge Vault - Cost Drivers, TCO, and Benefits Baselines

### Community 2 - "P2P-O2C Cluster 2"
Cohesion: 0.70
Nodes (5): Test payment terms against batch peak funding, Link P2P commitments to O2C cash conversion, ACCA - Working Capital Management (HTML via markitdown), Operations Manager Roadmap V3 (PDF via markitdown), Procurement Knowledge Vault - Cash, Working Capital, and Payment Timing

## Knowledge Gaps
- **2 isolated node(s):** `ACCA - All About Budgeting Part 1 (HTML via markitdown)`, `IFRS Foundation - IAS 2 Inventories Overview (HTML via markitdown)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Vietnam chilled dairy distribution P2P to O2C simulation` connect `P2P-O2C Cluster 0` to `P2P-O2C Cluster 1`, `P2P-O2C Cluster 2`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **What connects `ACCA - All About Budgeting Part 1 (HTML via markitdown)`, `IFRS Foundation - IAS 2 Inventories Overview (HTML via markitdown)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Evaluate a supplier discount with MOQ and payment trade-offs` connect `P2P-O2C Cluster 1` to `P2P-O2C Cluster 0`, `P2P-O2C Cluster 2`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Why does `Test payment terms against batch peak funding` connect `P2P-O2C Cluster 2` to `P2P-O2C Cluster 0`, `P2P-O2C Cluster 1`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._