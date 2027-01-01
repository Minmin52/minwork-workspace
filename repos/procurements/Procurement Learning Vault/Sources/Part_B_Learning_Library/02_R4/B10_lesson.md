# B10 — Test competition, capacity and alternatives

B10 / global L26 | R4 | Week 13 | Version 1.0, October 28, 2026 | Prerequisite: B09

## 1. Time and objectives

300 minutes: reading 60; analysis 60; practice 120; feedback 30; revision 30. You will map supplier/upstream relationships, calculate relevant available capacity, compare make/buy/lease/timing alternatives and write a bounded market-feasibility recommendation. These support a buyer deciding whether the planned competition and delivery model are workable.

All evidence and communications are **SIMULATED**. No supplier contact or commitment. Work from [[Sources/Part_B_Learning_Library/05_shared/market_evidence_pack.md|ME-03/04]], [[Sources/Part_B_Learning_Library/05_shared/goods_supplier_dossiers.md|dossiers]], [[Sources/Part_B_Learning_Library/05_shared/services_supplier_dossiers.md|services dossiers]], [[Sources/Part_B_Learning_Library/05_shared/market_input_dictionary.md|dictionary]] and [[Sources/Part_B_Learning_Library/05_shared/sourcing_policy.md|P-B01]]. Use December 4 evidence only after opening G-M3.

## 2. Opening problem

Maple and Harbor are separate companies with separate warehouses. Dana proposes treating them as completely independent backup sources. Meanwhile, a manager says the two Facilities staff can each “spare a little time” for cleaning. The investigation must identify upstream common causes and measure relevant resources before declaring either approach resilient or affordable.

## 3. Retrieval — 10 minutes within analysis

State one goods and one services outcome, why anonymous R3 TCO options are not bids, and the difference between a supplier claim and simulated corroboration. Write one question that might change the delivery model. Use B09 to correct your wording; spend the remaining 50 analysis minutes tracing ME-03/04 to dossier IDs and preparing the supply map.

## 4. Structure, competition and dependency

Market structure describes how supply is organized: producers, distributors, resellers, service employers and subcontractors, including ownership and access barriers. Competition means that feasible providers can contend on relevant scope, price, quality or delivery. A long list of company names does not prove effective competition: some may lack dated capacity, share ownership or depend on one source. Map who performs which activity and where an interruption could affect several options. [NZGP, Analysing the market, market structure/competition/supply-chain sections](https://www.procurement.govt.nz/guides/guide-to-procurement/plan-your-procurement/analysing-the-market/).

For this bounded case, IC-ID shows Maple and Harbor have no common ownership; ME-03 shows both use Elm. Both findings can be true. Separate current warehouses may reduce a local delivery failure but not every upstream failure. Cobalt uses Birch; that reduces the identified Elm common dependency, without proving overall superiority. Do not invent market shares, collusion or sole-source status from these records.

A switching cost is a resource or consequence of moving to another solution: image validation, adapter checks, new records, training, data return or coordination. It may be staff effort rather than a supplier cash charge. Ben's 16-hour deployment estimate must not be added twice as both internal effort and invented supplier installation. A lease changes title, exit, return and data responsibilities. Security mapping must include actual subcontractor and asset access, not only direct contracting names. [NCSC, Understand the risks, principles 1–3](https://www.ncsc.gov.uk/collection/supply-chain-security/principles-supply-chain-security/understand-the-risks).

## 5. Capacity, alternatives and decision boundaries

Available capacity means relevant resources after existing commitments, at the required date/window and complete to scope. Separate gross stock, compatible stock, free stock and complete kits. For services distinguish elapsed visit-window hours from labor-hours contributed by people. Neither a catalog nor a workforce headcount proves availability.

Consider internal delivery, external purchase, lease, hybrid/phased supply and timing or scope changes. Compare outcome, resources, full costs, ownership, quality, access and transition. Missing costs remain missing; do not label an unpriced alternative cheapest. If the unchanged need is infeasible, return it to Ava/Ben/Cora with a documented alternative and approval request. Do not silently reduce 20 seats or 250 visits. Delivery-model review is an evidence-based options decision; the UK Playbook provides a method, not Northstar legal obligations. [The Sourcing Playbook, Delivery model assessments](https://www.gov.uk/government/publications/the-sourcing-and-consultancy-playbooks/the-sourcing-playbook-html).

## 6. Workflow

| Inputs → action | Responsible role | Output / check |
|---|---|---|
| ME-03, candidate IDs → map ownership, upstream, transport, subcontracting and buyer activities | Dana, specialists consulted | One map per stream; distinguish ownership from dependency |
| CAP records/CSV → subtract dated commitments and exclude wrong scope/date resources | Dana; Ben/Cora validate units | Capacity bridge with source IDs and confidence |
| ME-04 → compare current delivery model with credible alternatives | Dana with need owners/Finance | Options record; unknown costs/authority explicit |
| Display/image and site/access records → identify switching/transition resources | Ben/Cora/Iris | Interface/acceptance and effort risks, no double count |
| Findings → state proceed, inquire, redesign or hold with owner/deadline | Dana; later SG1 reviewer decides | Completed T04 market review; bounded inference and refresh trigger |

Use [[Sources/Part_B_Learning_Library/08_templates/T04_market_review.md|T04 sections C/D]]. Spreadsheet route: [[Sources/Part_B_Learning_Library/07_workbooks/R4_Due_Diligence_Learner.xlsx|R4 Due Diligence Learner]], Capacity A7:T16 and service inputs/calculations A21:C30; Case Sources candidates A1:J10 and capacity A15:N24. Use the source CSV plus Markdown if Excel is unavailable. In either route preserve raw data and show formulas/checks.

## 7. Worked examples

**Goods inputs:** G-D-CAP-01/QB-STK-01 gives 26 complete kits; QB-ALLOC-01 commits 11; QB-IN-01's eight arrive January 12. Unit: complete compatible kits by January 6. Formula: free dated kits = gross − prior commitments = 26 − 11 = **15 kits**. Gap = 20 − 15 = **5 kits**. Check: 15 + 11 = 26; late inbound cannot repair the deadline gap. It does not matter that a later stock total could exceed 20. The decision is hold the unchanged whole-scope option, or seek owner-approved phasing/timing with common disclosure.

**Services inputs:** ME-04 gives two Facilities staff, each with 40 weekly paid hours and 37 assigned. Free hours = 2 people × (40 − 37) hours/person/week = **6 labor-hours/week**. The proposed two-person supplier plan requires 2 × 2 × 5 = **20 labor-hours/full open week**. Numerical gap = 20 − 6 = **14 labor-hours/week**, before checking skill, travel, products or rework. Check: 6 is less than one-third of 20. This shows an unsupported internal-delivery hypothesis, not a proven universal staffing requirement.

Weak: “Aster is too expensive, so reject it.” Improved: “Aster offers retained-title 36-month leasing, not a sale. No final rental, total payment, exit/support/data or funding business case exists. Keep ALT-G03 as an unapproved alternative; do not rank its price.” This avoids fabricating commercial facts and preserves a legitimate future option.

## 8. Common mistakes

Counting committed or incompatible stock inflates capacity; rebuild the dated pool. Treating different legal names as independent supply hides common causes; draw upstream links. Calling internal staff free ignores other work; calculate availability and competence. Treating lease payments like a purchase price ignores term/exit; compare complete horizons and aggregate commitments. Calling an optional alternative approved hides authority; record owner/change gates.

## 9. Guided practice — 35 minutes

Role/situation: Dana checks Maple's capacity as of December 4. Inputs: G-A-CAP-01, MA-STK/ALLOC/KIT, IC-G-A-CAP, Capacity row 8. Task: bridge brochure stock to compatible/free/complete kits, calculate surplus to 20 and map Maple → Elm → Northstar plus Ben's deployment. Use the worked format: unit, inputs, formula, result, check, implication. Output: bridge and five map labels. Constraints: no reservation or award conclusion. Success: separate kit bottleneck and current-stock versus future-upstream exposure.

## 10. Faded practice — 25 minutes

As Cora's analyst, use S-A and S-B CAP records/Capacity rows 14–15. Calculate relevant free evening hours and headroom, identify separate morning rework, and compare with internal ALT-S02. Output: two capacity rows plus a 120-word feasibility note. No formula prompts are supplied. Success: no window/labor confusion, no automatic substitute access and no invented hourly price.

## 11. Independent workplace practice — 45 minutes

As Dana, complete T04 C/D for both streams: a supply map, a six-row findings table covering competition/dependency/capacity/switching/alternatives/timing, and all eight ME-04 alternative cards with justified disposition, missing evidence and owner. Attach capacity arithmetic for G-B/G-C/G-D and all services. Inputs: market pack, candidate/capacity CSVs, both dossiers, Q1/Q2/Q3. Constraints: unchanged 20/250 baseline, no R5 prices or invented costs. Output: MR-B10 v0.2, with a 150-word recommendation and limitations. Success: another analyst can distinguish viable inquiry, confirmed gap and unapproved alternative.

## 12. Exception — 15 minutes

B10-X01, **SIMULATED separate test**, not a baseline change: Cora asks whether one cleaner could cover the same 250 visits if trained staff still need two hours per visit. No evidence demonstrates that one person can complete all tasks safely in that window. Calculate the one-worker delivery labor-hours, identify what the calculation proves, and draft a 100-word owner response. Do not approve the reduction or infer unchanged service quality.

## 13. Submission, feedback and recap

Submit retrieval, map, capacity bridges, alternative matrix, MR-B10 and exception response. Internal 20-point feedback: market/dependency reasoning 4; complete dated capacity 5; alternatives/resources 5; uncertainty/approval controls 4; clarity 2. Essential errors—unsupported capacity, invented prices, unapproved scope change—require repair. Compare with [[Sources/Part_B_Learning_Library/02_R4/B10_solutions.md|key]] for 30 minutes; revise a map, a capacity interpretation and an alternative decision for 30 minutes, preserving the original and recording source/reason.

Fresh revision transfer, 8 of the 30 revision minutes: **SIMULATED B10-R01**, outside Northstar. A seller holds 31 compatible scanners, has committed 9, and has only 18 required cable sets; 20 complete scanners are needed by June 2. A second seller uses the same importer. Calculate complete capacity and the gap, then state one remaining common dependency. No additional cables or alternative deliveries are supplied. Use the key, then spend the remaining 22 minutes repairing your main work.

Recap: viable competition depends on complete dated capability and capacity; alternatives require evidence and owner decisions. Glossary: **upstream**—earlier supply tier; **dependency**—reliance on a resource/source; **capacity**—available relevant resource; **substitute**—another way to meet the need; **switching cost**—resources/consequences of changing approach. B11 examines identity and commercial financial condition separately.

## 14. Verified references

Original R4 method research opened/read October 27, 2026: R4-S12, [NZGP, Analysing the market](https://www.procurement.govt.nz/guides/guide-to-procurement/plan-your-procurement/analysing-the-market/), relevant structure/competition/substitution sections; R4-S04, [The Sourcing Playbook](https://www.gov.uk/government/publications/the-sourcing-and-consultancy-playbooks/the-sourcing-playbook-html), delivery models, page updated September 30, 2026 with historical legal wording; R4-S13, [NCSC, Understand the risks](https://www.ncsc.gov.uk/collection/supply-chain-security/principles-supply-chain-security/understand-the-risks), principles 1–3, reviewed October 22, 2025. These are methods, not current fictional-market facts or applicable-law conclusions. Case evidence and limits: [[Sources/Part_B_Learning_Library/05_shared/market_evidence_pack.md|ME-03/04]], [[Sources/Part_B_Learning_Library/05_shared/R4_supporting_records.md|supporting records]], [[Sources/Part_B_Learning_Library/09_quality/source_register.md|source register]].
