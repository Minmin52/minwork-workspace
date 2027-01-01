# Graph Report - Procurement knowledge pilot  (2026-11-24)

## Corpus Check
- Corpus is ~5,966 words - fits in a single context window. You may not need a graph.

## Summary
- 25 nodes · 34 edges · 5 communities (3 shown, 2 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.8)

## Community Hubs (Navigation)
- Acceptance and invoice exceptions (0)
- Package screening (1)
- Comparable options (2)
- FX sensitivity (3)
- Comparable options (4)

## God Nodes (most connected - your core abstractions)
1. `Nominal Economic TCO` - 6 edges
2. `Sensitivity Analysis` - 5 edges
3. `Mandatory Package Screen` - 5 edges
4. `C17-W3` - 5 edges
5. `FX Ranking Reversal` - 4 edges
6. `Affected Invoice Hold` - 4 edges
7. `Common Three-Year Study Period` - 3 edges
8. `FX Sensitivity` - 3 edges
9. `Comparable Before-After Cost Bridge` - 3 edges
10. `Package Scope Sensitivity` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Sensitivity Analysis` --semantically_similar_to--> `Package Scope Sensitivity`  [INFERRED] [semantically similar]
  Sources/Part_B_Learning_Library/01_R3/B06_lesson.md → Sources/Part_C_Learning_Library/01_R6/C03_Conditional_Package_Trades/01_Learner.md
- `Mandatory Package Screen` --semantically_similar_to--> `Affected Invoice Hold`  [INFERRED] [semantically similar]
  Sources/Part_C_Learning_Library/01_R6/C03_Conditional_Package_Trades/01_Learner.md → Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/01_Learner.md
- `Comparable Before-After Cost Bridge` --references--> `Nominal Economic TCO`  [EXTRACTED]
  Sources/Part_C_Learning_Library/01_R6/C03_Conditional_Package_Trades/01_Learner.md → Sources/Part_B_Learning_Library/01_R3/B05_lesson.md
- `Sensitivity Analysis` --references--> `Common Three-Year Study Period`  [EXTRACTED]
  Sources/Part_B_Learning_Library/01_R3/B06_lesson.md → Sources/Part_B_Learning_Library/01_R3/B05_lesson.md
- `Sensitivity Analysis` --references--> `Nominal Economic TCO`  [EXTRACTED]
  Sources/Part_B_Learning_Library/01_R3/B06_lesson.md → Sources/Part_B_Learning_Library/01_R3/B05_lesson.md

## Communities (5 total, 2 thin omitted)

### Community 0 - "Acceptance and invoice exceptions (0)"
Cohesion: 0.36
Nodes (8): Affected Invoice Hold, C17-W3, C17-W3-DATE, C17-W3-RECHECK and SE-C17-W3-02, C17-W3-REV, Invoice or Receipt Discrepancy, Separate Payment Approval and Execution, Service Attendance and Acceptance

### Community 1 - "Package screening (1)"
Cohesion: 0.47
Nodes (5): C03-TEACH-G01, Comparable Before-After Cost Bridge, Conditional Concession, Negotiation Authority Boundary, Package Scope Sensitivity

### Community 3 - "FX sensitivity (3)"
Cohesion: 0.50
Nodes (4): R3 TCO Learner Workbook, Break-Even Exchange Rate, FX Ranking Reversal, FX Scenario Workbook Binding

## Knowledge Gaps
- **5 isolated node(s):** `Net Acquisition Ceiling`, `Break-Even Exchange Rate`, `Useful Life Within the Study Horizon`, `Conditional Concession`, `C17-W3-DATE`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 5 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Mandatory Package Screen` connect `Package screening (1)` to `Acceptance and invoice exceptions (0)`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **What connects `Net Acquisition Ceiling`, `Break-Even Exchange Rate`, `Useful Life Within the Study Horizon` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Nominal Economic TCO` connect `Comparable options (2)` to `Comparable options (4)`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Why does `Sensitivity Analysis` connect `Comparable options (2)` to `Package screening (1)`, `Comparable options (4)`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._

## Extraction and coverage

Codex extracted relationships from four approved excerpts. Graphify 0.9.118 built and clustered the directed graph. Semantic token usage was unavailable to the extraction worker.
