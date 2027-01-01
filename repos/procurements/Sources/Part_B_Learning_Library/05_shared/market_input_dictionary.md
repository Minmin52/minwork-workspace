# R4 input dictionary and evidence-opening instructions

Version 1.0 | Issuer: Northstar case office | Author: Dana | Date December 4, 2026 | **SIMULATED learner inputs; no shortlist solution, final bid price or real verification.**

| File / grain | Units and source | Use and limits |
|---|---|---|
| `r4_candidate_register.csv`: one row per candidate | Stable alias, legal name, fictional identity, stream/model/dependency, source IDs | Six goods candidates and three services candidates are a bounded sample, not market shares; no eligibility/disposition column. |
| `r4_financial_extracts.csv`: one supplier-period extract | Statement amounts in USD as supplied; December 31, 2025 annual 12 months or September 30, 2026 interim 9 months | All four CA and four CL components are supplied with declared source subtotals. Rebuild subtotals, then calculate/interpret ratios. Cash-flow/revenue are flows; other balances are at period end. `NOT SUPPLIED` is missing evidence, never zero. No audit/solvency assurance. |
| `r4_capacity_inputs.csv`: one dated candidate capacity record | Goods complete kits, except G-A's gross count is compatible base units with 30 separate complete-kit accessory/license/adapter sets; services qualified evening labor-hours per full open week | Gross pool−existing commitments=reported free pool; G-A's final 30 also require the 30 kit sets in MA-KIT-01. Deadline/window/qualification/route matter. Services baseline 20 is a proposed labor-hours/full-open-week plan, not 20 visits. Morning rework hours are separate resources, not hidden in evening totals. |
| `r4_service_unit_metadata.csv`: one possible pricing-unit basis | 12 months,250 visits; provisional1,000 labor-hours based on2 workers×2 hours×250 | Metadata only, no prices/bids. A different justified crew plan must be made explicit; do not multiply a per-worker hourly price by500 window hours silently. It does not change the approved250 visits or one-year term. |
| `annex_closure_calendar_r4.csv`: one approved closure | Exact byte copy of Part A NS-CAL-01,11 fictional weekday dates |261 weekdays−11 closures=250 visits; these are site closures, not statutory holidays. Do not silently reestimate the term/calendar. |

Every CSV links to the full [dossiers](goods_supplier_dossiers.md), [services dossier](services_supplier_dossiers.md) and [supporting records](R4_supporting_records.md). Spreadsheet copies must preserve source IDs, periods, missing-value states and raw fields. These CSVs are values, not an executable spreadsheet or a verified formula model.

Open supplier responses November 30/December 1, independent IC extracts December 2, and Q1-Q3 December 4. The SG1 form is prepared December 7 and awaits the learner’s evidence-based decision. Learners must not say the form itself approves release or that opening a model answer proves competence. Separate model rationales are stored outside this learner input pack.
