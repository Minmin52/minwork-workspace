# B22 — Test robustness and transfer evaluation to services

Version: 1.0 — authored lesson/solution; simulation evidence only | Library review: October 29, 2026 | US English

## 1. Identity, prerequisites and time

R5, week 19, global L38; prerequisite B21. **300 minutes: reading 60, analysis 60, practice 120, feedback 30, revision 30.** Scenarios are fictional analytical tests. The live baseline, criteria and authority remain fixed unless a separate approved process changes them.

Inputs: [[Sources/Part_B_Learning_Library/05_shared/R5_goods_offers.md|goods offers]], [[Sources/Part_B_Learning_Library/05_shared/R5_services_offers.md|service proposals]], [[Sources/Part_B_Learning_Library/05_shared/R5_release_and_method.md|method]], [[Sources/Part_B_Learning_Library/05_shared/R5_correspondence.md|correspondence]], your B20/B21 work and learner [[Sources/Part_B_Learning_Library/07_workbooks/R5_Goods_Evaluation_Learner.xlsx|goods]]/[[Sources/Part_B_Learning_Library/07_workbooks/R5_Services_Evaluation_Learner.xlsx|services]] workbooks. Use [[Sources/Part_B_Learning_Library/08_templates/T09_evaluation_and_moderation.md|T09]] for a written alternative. Keep baseline and scenarios separately labeled; keys stay closed until the attempt is saved.

## 2. Objectives and workplace use

Evaluate services using outcome, method, staffing and rework evidence; calculate baseline and hypothetical scores; explain a volume, FX or weight ranking reversal; separate arithmetic, eligibility and approval; and give a bounded recommendation. These tasks reveal when a narrow preference needs investigation or a changed process.

## 3. Retrieval — 10 minutes of analysis

Write the goods economic TCO formula and explain why lowest acquisition need not mean lowest TCO. Distinguish service worker-hours, elapsed hours and acceptance. State why a pending mandatory requirement cannot be cured by sensitivity or a neutral grade. Check your B20/B21 revisions.

## 4. Opening problem

An executive says, “If five more computers might be needed and staffing now matters more, just change quantity and weights, then pick the new winner.” A spreadsheet can return a different ranking. It cannot add stock, approve need, create site access, fund scope or amend a disclosed competition. Explain both what the arithmetic says and what decision it permits.

## 5. Explanation

**Sensitivity analysis** changes plausible inputs to examine a result's response. Start with a checked baseline; name the driver and rationale; change it consistently across comparable offers; retain unchanged assumptions; then record result, margin, limitations and decision effect. [Microsoft What-If documentation](https://support.microsoft.com/en-us/excel/introduction-to-what-if-analysis), Overview, explains changing inputs to observe formula outcomes. These workbooks use explicit selectors and formulas; they do not claim that Excel Data Tables or Scenario Manager were executed. An Excel scenario-summary report would need regeneration after changed scenarios.

Volume tests expose fixed and variable costs, whole-pack purchases, capacity, ceiling and calendar limits. FX tests expose currency risk: only Cobalt's EUR acquisition changes here, while the other allowances remain USD. Weight tests examine how a preference depends on priorities. Each alternative must total 100 points. It is a separate analysis, not permission to retrospectively reweight live bids. [UK tender-assessment guidance](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/assessing-competitive-tenders-html), paragraph 8(e), supports methodology testing; its public-procurement legal flexibility is not imported into Northstar's frozen method.

A **ranking reversal** means changed assumptions alter ordering. It may show a fragile preference, a different need or a commercial breakpoint; it does not prove the original arithmetic was wrong. An unaffordable or infeasible scenario is not award-ready. Preserve the live 20-computer/250-visit baseline, fixed 1.10 USD/EUR and published weights. A material changed need requires owner, funding, market and process review, with consistent reissue where required.

Transfer the method to services rather than copying goods scores. Services use annual price 45, method/quality 25, staffing/continuity 20 and ordinary rework 10. Apply the actual released descriptors to task/location checks, supervisory correction, reconciled qualified relief and morning dispatch/recheck. Attendance, labor-hours and a certificate do not establish accepted cleanliness. Qualification and mandatory scope, resource, access and clock commitments come first. A past reference miss is relevant evidence, not an undeclared mandatory exclusion. [Victoria's guide](https://www.buyingfor.vic.gov.au/evaluate-and-select-offers-goods-and-services-guide), Steps 5 and 16–17, supports evidence and robustness; its preferred cost method differs from this library's disclosed weighted-price method.

Supplier-provided conditional curves are A: USD 9,100 fixed + USD 20/visit; B: USD 450 + USD 54/visit; C: USD 600 + USD 52/visit. They reproduce the 250-visit offers and concern the same ordinary tasks only. They do not authorize extra dates, January/weekend access or increased funding. Likewise 25 computers require exact packs and complete stock; Cobalt's documented 24 kits cannot satisfy 25 on the current evidence. Staff capacity and price curves cannot create authority.

## 6. Workflow

| Input/action | Responsible role | Output and check |
|---|---|---|
| Preserve checked baseline, method, sources and grades | Analyst/panel | Reproducible comparison before testing. |
| Justify a driver and range | Need owner, Finance or panel | Explicit scenario rationale; no bidder-favoring live amendment. |
| Change owning inputs consistently | Analyst | Cost/points plus pack, capacity, funding and calendar checks. |
| Recompute reversal independently | Unaffected checker | Sensitivity table, margin, limitations and interpretation. |
| Route material changed need | Owner/Dana/Finance/Iris/governance | Conditional baseline, investigation, pause or reissue; no commitment. |

Assumptions!B4 is the single case selector. Goods: 2 baseline, 3 unapproved 25 units, 4 hypothetical FX 1.25, 5 hypothetical weights 30/10/50/10. Services: 2 baseline, 3 unapproved 280 visits, 4 hypothetical weights 30/15/45/10. Read the active drivers and Summary's live/hypothetical state. Restore case 2 before saving the live recommendation. Do not paste scenario results over original source inputs or evidence.

## 7. Worked example and improved reasoning

Training curve only: P = USD 1,000 fixed + USD 30/visit. At 200 visits, P = 1,000 + 30 × 200 = USD 7,000. At 240, P = USD 8,200; the increase USD 1,200 equals 40 extra visits × USD 30. Average price falls from USD 35 to USD 34.17 per visit as fixed cost spreads, although total cost rises. Check both measures: lower average price does not establish affordability. Use actual supplier curves in the activities.

Weak: “C wins when staffing has more weight, so change the scoring.” Improved: “The live method remains fixed. A separate 100-point priority scenario tests staffing importance and may reverse the preference. If this reflects a genuine material need change, seek owner and governance review rather than retrofit criteria to received bids.” The improvement preserves fairness and gives sensitivity a decision purpose.

## 8. Common mistakes

Multiplying all TCO by FX double-converts USD allowances; isolate EUR acquisition. Scaling all deployment hours with volume ignores eight fixed setup hours; use 8 + 0.4 q. Fractional packs or assumed extra stock create false feasibility; check sale unit and capacity. Extra service hours do not approve dates/access. A scenario's valid arithmetic does not close budget or scope holds. Record weight totals and labels so a hypothetical winner cannot be mistaken for the live recommendation.

## 9. Guided practice — 60 minutes of practice

**Situation/role:** analyst answering a goods risk review. **Inputs:** goods offers, buyer TCO card, checked B21 baseline, workbook and CH-01 only at its dated opening. **Task:** calculate acquisition, TCO, packs and capacity for 25 units; calculate FX 1.25 TCO and baseline-weight totals; calculate alternative-weight totals. Independently verify a reversal. **Constraints:** retain live 20 units/1.10 FX/45-25-15-15; conditional quotes are not orders and no extra scope/funds are approved. **Output:** baseline-versus-three-scenario table and a concise robustness note. **Success:** all changed drivers, ranking effects and non-award-ready constraints are explained.

## 10. Independent workplace practice — 60 minutes of practice

**Situation/role:** unaffected services evaluator advising Cora. **Inputs:** proposals, original appendix/clarification, descriptors, normalized prices, conditional curves and learner workbook. **Task:** complete qualification/mandatory decisions, justify all nine merit grades, preserve and moderate the supplied independent views, calculate baseline points, 280-visit prices/ceiling effects and alternative-weight totals. Solve one price crossover algebraically. Give a two-minute oral explanation of whether the change authorizes an award. **Constraints:** one-year complete outcome, exact acceptance clock, no app/January/weekend approval or wage/legal inference. **Output:** evidenced evaluation, moderation minute, sensitivity table, crossover check and oral record. **Success:** arithmetic and reasoning transfer correctly without copying goods merits.

## 11. Exception and analysis — remaining 50 minutes of analysis

Read the later owner-review card at its date. It confirms the approved 20-seat launch and 250 ordinary visits still meet the current approved need; extras remain separate and unapproved. Draft two branches: retain the supported baseline with conditions; or an owner establishes 25 as a genuine new minimum. Identify what pauses, who reviews need/funding/market/process, and why scaling old bids cannot authorize award. Test one evidence-based adjacent grade and report its effect on the narrow lead without choosing a grade to favor a supplier.

## 12. Submission, assessment, feedback and revision

Submit baseline/scenario tables, evidence and grade notes, moderation, independent calculations, crossover, two changed-need branches and oral record. Criteria: valid baseline; correct units/FX/fixed-cost effects; 100-point weights; source-backed service grades; explained reversals; retained authority/capacity/calendar holds.

**Feedback 30:** compare [[Sources/Part_B_Learning_Library/03_R5/B22_solutions.md|B22 solutions]], separating arithmetic errors from defensible judgment differences. **Revision 30:** repair the cause of a formula/driver error, improve the sensitivity paragraph and save v2/change log. No live method change follows from either step.

## 13. Recap, glossary and next lesson

**Driver:** input affecting result. **Crossover:** input level where compared values equal. **Robustness:** survival of a conclusion under plausible changes. **Headroom:** capacity/funding above need, not a guarantee. **Hypothetical:** analytical assumption, not approval. B23 turns checked evaluation and conditions into a defensible recommendation and Part C handover.

## 14. Verified references

Microsoft What-If Overview/report note (date not displayed), UK assessment guidance (updated August 17, 2026), Victoria evaluation/sensitivity/reporting (updated July 28, 2025), linked above; relevant contents opened/read October 28, 2026. Exact curves, weights, capacities and owner decisions are simulated evidence, not real market data or externally verified supplier facts.
