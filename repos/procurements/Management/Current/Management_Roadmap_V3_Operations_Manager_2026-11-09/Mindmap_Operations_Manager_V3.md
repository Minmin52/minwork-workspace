# Operations Manager Mindmap V3

10 Nov 2026 | 336h / 28 weeks; M06 72h is included.

Three PDF/SVG views: Core Knowledge, Product & Cash, Manager Practice. The last view expands existing modules and adds no hours.

## Editable Mermaid

```mermaid
mindmap
  root((Operations Manager V3))
    M01["M01 Financial Foundations — 12h"]
      M01_0["Manager scope & evidence"]
      M01_1["P&L, Balance Sheet, Cash Flow"]
      M01_2["Units, ratios, cutoff"]
      M01_3["Profit vs Cash; control totals"]
    M02["M02 Data & Receivables — 36h"]
      M02_0["Grain, Keys, Quality, Ownership"]
      M02_1["Invoice–Receipt–Allocation"]
      M02_2["Aging, Snapshot, Reconciliation"]
      M02_3["Excel Tables, Pivot, Power Query"]
    M03["M03 Cash Flow & Working Capital — 24h"]
      M03_0["13-week Rolling Cash Forecast"]
      M03_1["AR, AP, PO, payroll, tax, debt"]
      M03_2["Scenario, Minimum Cash, funding"]
      M03_3["DSO/DIO/DPO with valid bases"]
    M04["M04 Economics & Budget Control — 36h"]
      M04_0["SKU/Channel Contribution"]
      M04_1["Relevant Cost; Cost-to-Serve"]
      M04_2["Budget, Flexed Budget, Actual"]
      M04_3["Price/Volume/Mix; action bridge"]
    M05["M05 Inventory, Capacity & Service — 36h"]
      M05_0["Lot, FEFO, Quality Hold, Recall"]
      M05_1["Forecast, Review Period, MOQ"]
      M05_2["Inventory Position; cash limits"]
      M05_3["Capacity, bottleneck, OTIF, claims"]
    M06["M06 Product & Category Management — 72h"]
      M06_0["SP01 Assortment Review"]
      M06_1["SP02 Customer Need & Proposition"]
      M06_2["SP03 Economics & Peak Funding"]
      M06_3["SP04–SP06 Pilot, Review, Decision"]
      SP01["SP01 Existing Assortment — 12h"]
        SP01_0["SKU × Channel × Customer"]
        SP01_1["Contribution, Stock, AR, Service"]
        SP01_2["Relevant / Avoidable Costs"]
        SP01_3["Cannibalization & portfolio effect"]
        SP01_4["Keep / change / investigate"]
      SP02["SP02 Customer Need & Proposition — 12h"]
        SP02_0["Jobs, Pains, Current Alternatives"]
        SP02_1["SKU / Pack / Price / Channel / Terms"]
        SP02_2["Measurable Specification"]
        SP02_3["Desirability • Feasibility • Viability"]
        SP02_4["Evidence & assumptions"]
      SP03["SP03 Economics & Cash — 12h"]
        SP03_0["Net Sales, COGS, cost scope"]
        SP03_1["Sold / Scrap / Ending Inventory"]
        SP03_2["Cash Calendar & Peak Funding"]
        SP03_3["Overlapping batches / downside"]
        SP03_4["Company Cash Forecast link"]
      SP04["SP04 Feasibility & Pilot — 12h"]
        SP04_0["Supplier / Quality / Acceptance"]
        SP04_1["MOQ, Lead Time, shelf life, capacity"]
        SP04_2["Hypothesis, Metric, Window, Threshold"]
        SP04_3["Cash cap / Stop Rule / Approval"]
        SP04_4["Dry-run O2C + P2P"]
      SP05["SP05 Pilot Readout — 12h"]
        SP05_0["Actual vs locked Plan"]
        SP05_1["Eligible Cohort / Repeat Purchase"]
        SP05_2["Sell-in vs Sell-through"]
        SP05_3["AR due / Allocations / Cash"]
        SP05_4["Observed • Pending • Uncertain"]
      SP06["SP06 Portfolio Decision — 12h"]
        SP06_0["Scale / Change / Hold / Stop"]
        SP06_1["Cash + Quality + Capacity gates"]
        SP06_2["Next batches & Cannibalization"]
        SP06_3["Exit: Stock / PO / AR / AP tail"]
        SP06_4["Owner, approval, next review"]
    M07["M07 People & Stakeholder Management — 36h"]
      M07_0["Goals, Delegation, Decision Rights"]
      M07_1["Coaching, Feedback, Performance"]
      M07_2["Skills Matrix; Onboarding; backup"]
      M07_3["Sales–Finance–Ops alignment"]
    M08["M08 Operating System & Improvement — 36h"]
      M08_0["SOP, RACI, Control, Exception"]
      M08_1["KPI, WBR, MBR, Decision Log"]
      M08_2["PDCA, Root Cause, Change Project"]
      M08_3["Supplier Review; Risk; Continuity"]
    M09["M09 Systems, Automation & AI — 24h"]
      M09_0["Excel control & ERP literacy"]
      M09_1["Trigger–Condition–Action"]
      M09_2["Grounded AI; test set; approval"]
      M09_3["Logging, duplicate guard, recovery"]
    M10["M10 Execution & Manager Portfolio — 24h"]
      M10_0["90-day Plan & Business Case"]
      M10_1["Evidence, trade-offs, follow-up"]
      M10_2["JD Match; Case Interview; English"]
      M10_3["Portfolio & team handover"]
```
## Dependencies, decisions and outputs

### M01 — Management Diagnosis & Financial Foundations

Weeks 1-1; 12h. Prerequisites: basic units/ratios; diagnostic in M01. Decision: Interpret reports and scope the problem. Output: E01 Financial Readout. Downstream: M02, M03, M04, M07, M10. Procurement: L01-L03. Sources: [S01](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements), [S29](https://www.managers.org.uk/education-and-learning/professional-standards/professional-standard/).

### M02 — Data Governance & Receivables Control

Weeks 2-4; 36h. Prerequisites: M01. Decision: Which balances/issues can be trusted and acted on. Output: E02 Reconciled AR Pack. Downstream: M03, M04, M05, M06, M07, M08, M09, M10. Procurement: L04; B01-B03. Sources: [S06](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework), [S07](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data), [S08](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), [S09](https://learn.microsoft.com/en-us/power-query/data-profiling-tools), [S10](https://learn.microsoft.com/en-us/power-query/merge-queries-overview), [S11](https://learn.microsoft.com/en-us/dynamics365/business-central/receivables-how-apply-sales-transactions-manually), [S12](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/customer-aging).

### M03 — Cash Flow & Working Capital Management

Weeks 5-6; 24h. Prerequisites: M01, M02. Decision: When cash runs short and which action is feasible. Output: E03 Cash Decision Pack. Downstream: M04, M05, M06, M08, M09, M10. Procurement: L03; B07. Sources: [S02](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f9/technical-articles/wcm.html), [S03](https://www.british-business-bank.co.uk/business-guidance/guidance-articles/finance/how-to-create-a-cash-flow-forecast-in-4-steps).

### M04 — Unit Economics & Budget Control

Weeks 7-9; 36h. Prerequisites: M01, M02, M03. Decision: Which drivers change profit/cost and budget outcome. Output: E04 Budget Review Pack. Downstream: M05, M06, M07, M08, M09, M10. Procurement: B04-B08. Sources: [S04](https://openstax.org/books/principles-managerial-accounting/pages/3-2-calculate-a-break-even-point-in-units-and-dollars), [S05](https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making), [S14](https://1prd-dxp.cips.org/intelligence-hub/finance/total-cost-of-ownership), [S33](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/budgeting1.html), [S37](https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/).

### M05 — Demand, Inventory, Capacity & Service

Weeks 10-12; 36h. Prerequisites: M02, M03, M04. Decision: What to buy/hold/deliver with available people/cash. Output: E05 Integrated Operating Plan. Downstream: M06, M07, M08, M09, M10. Procurement: L14-L15; B10/B12/B15. Sources: [S13](https://1prd-dxp.cips.org/intelligence-hub/procurement/procurement-supply-cycle), [S15](https://log.logcluster.org/en/general-storage-guidelines), [S16](https://www.fao.org/dairy-production-products/processing/en/), [S34](https://ocw.mit.edu/courses/esd-260j-logistics-systems-fall-2006/8b53c45fd26ffff706d815131e8d177e_lect11.pdf), [S35](https://ocw.mit.edu/courses/15-763j-manufacturing-system-and-supply-chain-design-spring-2005/e1800430fdccaf618b22bd551fc00fac_summary.pdf), [S36](https://www.fao.org/good-hygiene-practices-haccp-toolbox/ghp/control-of-operation/).

### M06 — Product & Category Management

Weeks 13-18; 72h. Prerequisites: M02, M03, M04, M05. Decision: Which assortment/pack to keep/test/scale/stop. Output: E06 Product Decision Pack. Downstream: M08, M10. Procurement: L11-L15; B03-B23. Sources: [S05](https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making), [S17](https://asq.org/quality-resources/pdca-cycle), [S19](https://www.strategyzer.com/library/the-value-proposition-canvas), [S20](https://www.sba.gov/counseling/plan-your-business/), [S25](https://www.stage-gate.com/about/stage-gate-innovation-performance-framework/discovery-to-launch-process/), [S26](https://www.strategyzer.com/library/how-to-systematically-reduce-the-risk-uncertainty-of-new-ideas), [S27](https://www.strategyzer.com/library/validate-your-ideas-with-the-test-card), [S28](https://openstax.org/books/principles-managerial-accounting/pages/10-4-evaluate-and-determine-whether-to-keep-or-discontinue-a-segment-or-product).

### M07 — People & Cross-functional Management

Weeks 19-21; 36h. Prerequisites: M01, M02, M04, M05. Decision: Who owns the work and how to develop/review. Output: E07 Team Management Pack. Downstream: M08, M10. Procurement: L06; L11; B08/B23. Sources: [S29](https://www.managers.org.uk/education-and-learning/professional-standards/professional-standard/), [S30](https://www.managers.org.uk/education-and-learning/professional-standards/professional-standard/organisational-performance/), [S31](https://www.cipd.org/uk/knowledge/guides/manager-guide-effective-performance-management/), [S32](https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/tools/2025-pdfs/2025-checklist-five-elements-good-performance.pdf).

### M08 — Operating System, Controls & Improvement

Weeks 22-24; 36h. Prerequisites: M02, M03, M04, M05, M06, M07. Decision: How to repeat/control/improve and respond to exceptions. Output: E08 Controlled Workflow. Downstream: M09, M10. Procurement: L05-L10; B12-B16/B23. Sources: [S13](https://1prd-dxp.cips.org/intelligence-hub/procurement/procurement-supply-cycle), [S17](https://asq.org/quality-resources/pdca-cycle), [S18](https://asq.org/quality-resources/five-whys), [S21](https://learn.microsoft.com/en-us/power-automate/get-started-logic-flow), [S30](https://www.managers.org.uk/education-and-learning/professional-standards/professional-standard/organisational-performance/), [S36](https://www.fao.org/good-hygiene-practices-haccp-toolbox/ghp/control-of-operation/), [S38](https://1prd-dxp.cips.org/intelligence-hub/global-standard-for-procurement-supply).

### M09 — Data Tools & Applied AI

Weeks 25-26; 24h. Prerequisites: M02, M03, M04, M05, M08. Decision: Which manual task can be assisted reliably. Output: E09 Tested Assistant. Downstream: M10. Procurement: L04/L09-L10; proposed R11. Sources: [S07](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data), [S08](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), [S10](https://learn.microsoft.com/en-us/power-query/merge-queries-overview), [S21](https://learn.microsoft.com/en-us/power-automate/get-started-logic-flow), [S22](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf).

### M10 — Strategy Execution & Manager Portfolio

Weeks 27-28; 24h. Prerequisites: M01, M02, M03, M04, M05, M06, M07, M08, M09. Decision: Which priorities/role applications are supported by evidence. Output: E10 Manager Evidence Pack. Downstream: next90-day plan and JD evidence. Procurement: B08/B23; proposed R12. Sources: [S29](https://www.managers.org.uk/education-and-learning/professional-standards/professional-standard/), [S30](https://www.managers.org.uk/education-and-learning/professional-standards/professional-standard/organisational-performance/), [S39](https://tuyendung.kamereo.vn/team/van-hanh), [S40](https://tuyendung.kamereo.vn/team/bos), [S42](https://vn.linkedin.com/jobs/view/product-quality-operations-manager-vietnam-at-zespri-international-4460452337), [S43](https://glints.com/vn/opportunities/jobs/operations-manager/bac133c1-4ebd-4432-87e1-acdf786f87b9), [S44](https://jobs.bbraun.com/job/Manager-SCM/11130-en_US/).

## Cross-links

M02→M03: AR becomes collection timing. M03→M05/M06: cash constrains purchases/scale. M05→M04/M06: spoilage/service/capacity changes economics. M07→M08: ownership/authority enables workflow. M08→M09: controlled data/process precedes automation. M10→M03/M04/M05:90-day priorities must fit cash/budget/capacity.

## Evidence limit

Learning design and authored examples have been checked. Self-reported experience is not verified competence. Read the Roadmap for source/job-post dates, scope and assessment limits.