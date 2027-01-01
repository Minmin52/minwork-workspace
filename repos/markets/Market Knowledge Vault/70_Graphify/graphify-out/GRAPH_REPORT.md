# Graph Report - Market Knowledge Vault  (2026-12-30)

## Corpus Check
- Corpus is ~11,994 words - fits in a single context window. You may not need a graph.

## Summary
- 27 nodes · 72 edges · 7 communities (5 shown, 2 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Price Waterfall & Volume Hurdles
- B2B Buying Center & Service Cash
- Market Sizing & ADAMS Gate
- Macro Environment & Rivalry
- Macro Environment & Rivalry
- Market Evidence Cluster 5
- Market Evidence Cluster 6

## God Nodes (most connected - your core abstractions)
1. `CM-VN-DAIRY-GTM · Vietnam Chilled Dairy GT Versus MT and HoReCa Route-to-Market Case` - 13 edges
2. `KM-PRICE-WATERFALL · Control Gross-to-Net Price Waterfalls and Elasticity Volume Hurdles` - 11 edges
3. `PM-G3-O2C-HANDOVER · Hand Over Commercial GTM Terms into Order-to-Cash Operations` - 10 edges
4. `CM-B2B-SVC-GTM · B2B Cold-Chain QA Service Buying Center and 120-Day Funding Gap Case` - 9 edges
5. `PM-B2B-CASH-GATE · Check Upfront Working-Capital Funding on B2B Service Contracts` - 8 edges
6. `PM-G2-DISCOUNT-GATE · Evaluate a Trade Discount Proposal with Price Waterfall and Volume Hurdles` - 8 edges
7. `PM-G1-SEGMENT-GATE · Run Gate G1 Market Sizing and ADAMS Qualification` - 8 edges
8. `S-MKT-METRICS · Markets Metric Dictionary V1 (MK-K01 to MK-K12)` - 8 edges
9. `KM-IND-STRUCT · Classify Market Structure, Differentiation, and Price-War Traps` - 7 edges
10. `KM-BUYING-CENTER · Map Value Propositions Across B2C Triggers and B2B Buying Centers` - 7 edges

## Surprising Connections (you probably didn't know these)
- `PM-G1-SEGMENT-GATE · Run Gate G1 Market Sizing and ADAMS Qualification` --supported_by--> `P-MKT-01 · Principles of Marketing - 1.3 Factors Comprising and Affecting the Marketing Environment`  [EXTRACTED]
  20_Playbooks_and_Tools/Run Gate G1 market sizing and ADAMS qualification.md → 40_Sources/P-MKT-01.md
- `CM-VN-DAIRY-GTM · Vietnam Chilled Dairy GT Versus MT and HoReCa Route-to-Market Case` --supported_by--> `S-MKT-VAL · Markets Simulated Validation Cases V1 (MK-VAL01 to MK-VAL10)`  [EXTRACTED]
  30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case.md → 40_Sources/S-MKT-VAL.md
- `KM-IND-STRUCT · Classify Market Structure, Differentiation, and Price-War Traps` --supported_by--> `P-MKT-02 · Principles of Microeconomics 3e - 10.1 Monopolistic Competition`  [EXTRACTED]
  10_Knowledge/Classify market structure differentiation and price-war traps.md → 40_Sources/P-MKT-02.md
- `KM-IND-STRUCT · Classify Market Structure, Differentiation, and Price-War Traps` --supported_by--> `P-MKT-04 · Market research and competitive analysis (Plan your business)`  [EXTRACTED]
  10_Knowledge/Classify market structure differentiation and price-war traps.md → 40_Sources/P-MKT-04.md
- `KM-IND-STRUCT · Classify Market Structure, Differentiation, and Price-War Traps` --supported_by--> `S-MKT-METRICS · Markets Metric Dictionary V1 (MK-K01 to MK-K12)`  [EXTRACTED]
  10_Knowledge/Classify market structure differentiation and price-war traps.md → 40_Sources/S-MKT-METRICS.md

## Communities (7 total, 2 thin omitted)

### Community 0 - "Price Waterfall & Volume Hurdles"
Cohesion: 0.71
Nodes (8): P-MKT-08 · Principles of Microeconomics 3e - 5.1 Price Elasticity of Demand and Price Elasticity of Supply, P-MKT-09 · Principles of Marketing - 12.2 The Five Critical Cs of Pricing, P-MKT-10 · Principles of Marketing - 17.4 Managing the Distribution Channel & Managerial Accounting 3.2 Break-Even, CM-VN-DAIRY-GTM · Vietnam Chilled Dairy GT Versus MT and HoReCa Route-to-Market Case, KM-PRICE-WATERFALL · Control Gross-to-Net Price Waterfalls and Elasticity Volume Hurdles, KM-RTM-CONFLICT · Design Route-to-Market Channels and Prevent Channel Conflict, PM-G2-DISCOUNT-GATE · Evaluate a Trade Discount Proposal with Price Waterfall and Volume Hurdles, PM-G3-O2C-HANDOVER · Hand Over Commercial GTM Terms into Order-to-Cash Operations

### Community 1 - "B2B Buying Center & Service Cash"
Cohesion: 0.60
Nodes (6): P-MKT-06 · The Value Proposition Canvas, P-MKT-07 · Principles of Marketing - 4.2 Buyers and Buying Situations in a B2B Market, S-MKT-VAL · Markets Simulated Validation Cases V1 (MK-VAL01 to MK-VAL10), CM-B2B-SVC-GTM · B2B Cold-Chain QA Service Buying Center and 120-Day Funding Gap Case, KM-BUYING-CENTER · Map Value Propositions Across B2C Triggers and B2B Buying Centers, PM-B2B-CASH-GATE · Check Upfront Working-Capital Funding on B2B Service Contracts

### Community 2 - "Market Sizing & ADAMS Gate"
Cohesion: 0.70
Nodes (5): P-MKT-04 · Market research and competitive analysis (Plan your business), P-MKT-05 · Principles of Marketing - 5.4 Essential Factors in Effective Market Segmentation, S-MKT-METRICS · Markets Metric Dictionary V1 (MK-K01 to MK-K12), KM-SOM-ADAMS · Size Bottoms-Up SOM and Qualify Segments with ADAMS, PM-G1-SEGMENT-GATE · Run Gate G1 Market Sizing and ADAMS Qualification

### Community 3 - "Macro Environment & Rivalry"
Cohesion: 0.67
Nodes (3): P-MKT-01 · Principles of Marketing - 1.3 Factors Comprising and Affecting the Marketing Environment, S-MKT-ROADMAP · Market Environment and Commercial GTM Roadmap V1, KM-MKT-ENV · Scan Macro PESTLE Shifts and Competition-Law Boundaries

### Community 4 - "Macro Environment & Rivalry"
Cohesion: 0.67
Nodes (3): P-MKT-02 · Principles of Microeconomics 3e - 10.1 Monopolistic Competition, P-MKT-03 · Principles of Microeconomics 3e - 10.2 Oligopoly, KM-IND-STRUCT · Classify Market Structure, Differentiation, and Price-War Traps

## Knowledge Gaps
- **3 isolated node(s):** `P-MKT-02 · Principles of Microeconomics 3e - 10.1 Monopolistic Competition`, `S-CASE-DAIRY-GTM · Simulated Vietnam Chilled Dairy GTM Dataset`, `S-CASE-B2B-SVC · Simulated B2B Cold-Chain QA Service GTM Dataset`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CM-VN-DAIRY-GTM · Vietnam Chilled Dairy GT Versus MT and HoReCa Route-to-Market Case` connect `Price Waterfall & Volume Hurdles` to `B2B Buying Center & Service Cash`, `Market Sizing & ADAMS Gate`, `Macro Environment & Rivalry`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **What connects `P-MKT-02 · Principles of Microeconomics 3e - 10.1 Monopolistic Competition`, `S-CASE-DAIRY-GTM · Simulated Vietnam Chilled Dairy GTM Dataset`, `S-CASE-B2B-SVC · Simulated B2B Cold-Chain QA Service GTM Dataset` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `KM-PRICE-WATERFALL · Control Gross-to-Net Price Waterfalls and Elasticity Volume Hurdles` connect `Price Waterfall & Volume Hurdles` to `B2B Buying Center & Service Cash`, `Market Sizing & ADAMS Gate`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Why does `CM-B2B-SVC-GTM · B2B Cold-Chain QA Service Buying Center and 120-Day Funding Gap Case` connect `B2B Buying Center & Service Cash` to `Price Waterfall & Volume Hurdles`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._