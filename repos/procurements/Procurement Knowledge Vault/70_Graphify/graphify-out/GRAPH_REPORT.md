# Graph Report - Procurement Knowledge Vault  (2026-12-22)

## Corpus Check
- 121 files · ~48,900 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 222 nodes · 413 edges · 14 communities (10 shown, 4 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 26 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Finance, Cash & Budgets
- RFx, Evaluation & Award — K-RFX
- Contracts & Mobilization
- Spend, TCO & FX Analysis — CM-VN-DAIRY-01
- P2P Controls & Exceptions — K-P2P-CHAIN
- Negotiation & Mandates
- RFx, Evaluation & Award — K-REQ-TO-TERMS
- P2P Controls & Exceptions — PM-COLD-HOLD
- Data, Grain & Reconciliation
- Spend, TCO & FX Analysis — K-QUOTE
- RFx, Evaluation & Award — K-CAPABILITY
- Spend, TCO & FX Analysis — K-COST-DRIVERS
- RFx, Evaluation & Award — K-RESPONSIBLE
- RFx, Evaluation & Award — K-SUPPLIER-ID

## God Nodes (most connected - your core abstractions)
1. `S-MGMT-V3 · Operations Manager Roadmap V3` - 44 edges
2. `S-MGMT-METRICS · Management V3 Metric Dictionary, Template Blueprints, and Knowledge Map` - 24 edges
3. `S-MGMT-CASES · Management V3 Validation Cases, Audit Register, and Role Evidence` - 21 edges
4. `Vietnam chilled dairy distribution P2P to O2C simulation` - 17 edges
5. `Follow the purchase order line through Finance` - 12 edges
6. `Evaluate a supplier discount with MOQ, shelf-life, and payment trade-offs` - 12 edges
7. `Run WBR and MBR cadences with an auditable SOP and risk log` - 12 edges
8. `Resolve a cold-chain delivery mismatch before payment` - 10 edges
9. `S-C17 · C17 — A discrepancy needs evidence, an owner and a traceable resolution` - 8 edges
10. `Choose RFI, RFQ, or RFP for the open decision` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Explain a price with a cost-driver bridge` --semantically_similar_to--> `Explain budget variance using flexed budget and price-volume-cost bridge`  [INFERRED] [semantically similar]
  Sources/Part_B_Learning_Library/01_R3/B04_lesson.md → Management/Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.md
- `Specify complete goods and the acceptance test` --semantically_similar_to--> `Validate customer need and product proposition before sourcing`  [INFERRED] [semantically similar]
  Sources/Part_A_Learning_Library/04_R2/L12_lesson.md → Management/Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.md
- `Write a service scope that can be accepted` --semantically_similar_to--> `Turn recurring work into auditable SOPs, RACI, and control matrices`  [INFERRED] [semantically similar]
  Sources/Part_A_Learning_Library/04_R2/L13_lesson.md → Management/Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.md
- `Verify a benefits claim against the right baseline` --semantically_similar_to--> `Run WBR, MBR, root-cause analysis, PDCA, and continuity drills`  [INFERRED] [semantically similar]
  Sources/Part_B_Learning_Library/01_R3/B08_lesson.md → Management/Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.md
- `Establish what a negotiator may propose` --semantically_similar_to--> `Delegate outcomes with decision rights, checkpoints, and skills matrix`  [INFERRED] [semantically similar]
  Sources/Part_C_Learning_Library/01_R6/C01_Negotiation_Readiness/01_Learner.md → Management/Current/Management_Roadmap_V3_Operations_Manager_2026-11-09/Roadmap_Operations_Manager_V3.md

## Hyperedges (group relationships)
- **Three-Way Match, Cold-Chain Hold & Cash-Integrity Loop** — t_receipt, pm_cold_hold, d_p2p_exception, t_p2p, dm_ops_plan, dm_cash_review, cm_vn_dairy_01 [INFERRED 0.85]
- **C-to-D Handover, Reconciliation & Part D/E Cadence Bridge** — d_handover, k_performance, pm_ops_cadence, k_operating_handover, pm_team_coach, dm_budget_review, tm_excel_erp_ctrl [INFERRED 0.85]
- **Pre-Commitment Multi-Gate Approval Chain** — dm_product_gate, d_release_rfx, t_evaluate, t_recommend, d_accept_offer, pm_moq_discount, dm_cash_review [INFERRED 0.85]

## Communities (14 total, 4 thin omitted)

### Community 0 - "Finance, Cash & Budgets"
Cohesion: 0.11
Nodes (48): M02 AR change, unallocated cash, and net-zero reconciliation traps, M04 higher sales with lower profit variance bridge, M06 pilot cohort maturity and multi-SKU invoice cash attribution, M07-M09 cross-functional trade-off, SOP control, and AI verification gate, M06 one-batch profit versus two-batch peak funding gap, M05 periodic-review lead-time trap and capacity shortage, M10 Vietnam Operations Manager readiness and JD evidence benchmark, Build a reconciled 30-day AR baseline (+40 more)

### Community 1 - "RFx, Evaluation & Award — K-RFX"
Cohesion: 0.09
Nodes (27): Existing-site Cedar computer framework, Existing-site ClearPath cleaning framework, New-annex goods RFQ and conditional recommendation, New-annex cleaning RFP and conditional recommendation, Release an order under an existing framework, Specify complete goods and the acceptance test, Test competition and deliverable capacity, Turn market research into a sourcing decision (+19 more)

### Community 2 - "Contracts & Mobilization"
Cohesion: 0.09
Nodes (25): Carry the contract into operating review, Assess an urgent change before updating commitments, Connect acceptance, warranty, invoice clocks, and service evidence, Verify the contract release state before ordering, Check scope, price adjustment, and delivery before release, Defend and revise a decision from evidence, Confirm mobilization and incumbent transition evidence, Create an obligation and dependency register (+17 more)

### Community 3 - "Spend, TCO & FX Analysis — CM-VN-DAIRY-01"
Cohesion: 0.14
Nodes (22): B06 FX ranking reversal at 0.95 USD per EUR, C03 conditional discount with a noncomparable package, Vietnam chilled dairy distribution P2P to O2C simulation, Verify a benefits claim against the right baseline, Evaluate a concession as a whole package, Find why an exchange rate reverses a TCO ranking, Connect procurement commitments to cash and service, Model when cash is needed (+14 more)

### Community 4 - "P2P Controls & Exceptions — K-P2P-CHAIN"
Cohesion: 0.16
Nodes (20): C17-W3 service acceptance and invoice hold, C18-WBANK verification of a proposed payee change, Resolve a mismatched receipt and invoice, Pilot AI document extraction with Finance controls, Independently verify a supplier or bank detail change, Keep raw data and reconcile a clean analysis, Investigate a suspected duplicate invoice, Hold and reconcile an invoice discrepancy (+12 more)

### Community 5 - "Negotiation & Mandates"
Cohesion: 0.14
Nodes (18): Decide whether a revised offer can proceed, Check BATNA feasibility before comparing packages, Confirm decision authority for the whole exposure, Map procurement from need through closeout, Establish what a negotiator may propose, Hand over the award recommendation with open conditions, Route a changed seller offer through the proper gate, Test whether an evaluation recommendation is robust (+10 more)

### Community 6 - "RFx, Evaluation & Award — K-REQ-TO-TERMS"
Cohesion: 0.14
Nodes (17): Decide if an RFx is ready to send, Control clarifications, submissions, and late changes, Disclose conflicts and protect supplier information, Conduct and record a negotiation meeting, Reconcile a negotiated package for contracting, Trace requirements through offers, minutes, and contract terms, Freeze a traceable RFx and evaluation method, Score, moderate, and document supplier evaluation (+9 more)

### Community 7 - "P2P Controls & Exceptions — PM-COLD-HOLD"
Cohesion: 0.14
Nodes (12): Released continuing practice and C16 transaction chain, Distinguish physical receipt from acceptance, Define receiving evidence for food supply in Vietnam, Resolve a cold-chain delivery mismatch before payment, P-FAO-GHP · GHP and HACCP Toolbox: Control of operation, P-LOG-FEFO · General Storage Guidelines (Food Items and FEFO), S-C16 · C16 — One requirement, connected evidence, S-C16-PACK · C16-INPUT-01 — transaction source pack (+4 more)

### Community 8 - "Data, Grain & Reconciliation"
Cohesion: 0.28
Nodes (9): Clean and reconcile the spend ledger, Classify spend and test concentration, Define the spend question and control total, S-B01 · B01 — Spend questions, readiness and source controls, S-B02 · B02 — Clean and reconcile the 100-row spend file, S-B03 · B03 — Classify spend and investigate concentration, S-L04 · L04 - Clean data and check spreadsheet analysis, S-SPEND · spend_raw_100.csv (+1 more)

### Community 9 - "Spend, TCO & FX Analysis — K-QUOTE"
Cohesion: 0.40
Nodes (5): Normalize supplier offers before comparing price, Put packs and eaches on a common basis, S-B20 · B20 — Normalize the commercial offers, S-L01 · L01 - Units, packs, ratios, and percentages, S-L02 · L02 - Comparable quotations and changing assumptions

## Knowledge Gaps
- **45 isolated node(s):** `S-L01 · L01 - Units, packs, ratios, and percentages`, `S-L02 · L02 - Comparable quotations and changing assumptions`, `S-L05 · L05 - The procurement lifecycle and process map`, `S-L06 · L06 - Responsibilities, authority and control design`, `S-L10 · L10 - Duplicate invoices and the controlled transaction pack` (+40 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 55 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Trace requirements through offers, minutes, and contract terms` connect `RFx, Evaluation & Award — K-REQ-TO-TERMS` to `Contracts & Mobilization`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **What connects `S-L01 · L01 - Units, packs, ratios, and percentages`, `S-L02 · L02 - Comparable quotations and changing assumptions`, `S-L05 · L05 - The procurement lifecycle and process map` to the rest of the system?**
  _45 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Finance, Cash & Budgets` be split into smaller, more focused modules?**
  _Cohesion score 0.10638297872340426 - nodes in this community are weakly interconnected._
- **Should `RFx, Evaluation & Award — K-RFX` be split into smaller, more focused modules?**
  _Cohesion score 0.08866995073891626 - nodes in this community are weakly interconnected._
- **Should `Contracts & Mobilization` be split into smaller, more focused modules?**
  _Cohesion score 0.09333333333333334 - nodes in this community are weakly interconnected._
- **Should `Spend, TCO & FX Analysis — CM-VN-DAIRY-01` be split into smaller, more focused modules?**
  _Cohesion score 0.14492753623188406 - nodes in this community are weakly interconnected._
- **Should `Negotiation & Mandates` be split into smaller, more focused modules?**
  _Cohesion score 0.1437908496732026 - nodes in this community are weakly interconnected._