# B11 — Check supplier identity and financial condition

B11 / global L27 | R4 | Week 14 | Version 1.0, October 28, 2026 | Prerequisite: B10

## 1. Time and objectives

300 minutes: reading 60; analysis 60; practice 120; feedback 30; revision 30. You will cross-check contracting identities, rebuild current-asset/liability subtotals, calculate and interpret explicitly defined financial ratios, distinguish balances from unequal-period flows, and prepare a proportionate Finance referral. These support supplier qualification and exposure decisions, not an insolvency or legal opinion.

All records and checks are **SIMULATED training evidence**. Use [[Sources/Part_B_Learning_Library/05_shared/goods_supplier_dossiers.md|goods]], [[Sources/Part_B_Learning_Library/05_shared/services_supplier_dossiers.md|services]], [[Sources/Part_B_Learning_Library/05_shared/R4_supporting_records.md|IC-ID/FIN/CASH and Q2]], [[Sources/Part_B_Learning_Library/05_shared/sourcing_policy.md|policy]] and [[Sources/Part_B_Learning_Library/06_datasets/r4_financial_extracts.csv|financial CSV]], all 18 data rows. No real registry, bank or supplier is contacted.

## 2. Opening problem

Harbor reports a current ratio below one; a colleague calls it bankrupt. Cobalt reports stronger cover and says this clears all due diligence. Both statements go beyond the evidence. Dana must understand financial exposure while preserving separate quality, data and harm decisions.

## 3. Retrieval — 10 minutes within analysis

Explain why a matched name does not prove capacity, why two firms can share an upstream dependency, and why a forecast cost is not a payment obligation. Check B09/B10. Use the remaining 50 analysis minutes to compare statement entity, period, currency, basis and source IDs before calculating.

## 4. Identity: who would contract, who may receive payment

Compare the legal contracting name, fictional identifier, ownership, relevant site and authorized response role across ID-01, BOARD-01 and the supplied simulated registry extract. Similar trading names are insufficient. Record exact matches and mismatches; never merge firms just because their names resemble each other. IC-ID corroborates only stated fields within the case, not litigation, sanctions, legal capacity or all beneficial ownership.

Identity checking and vendor-master payment controls are separate. A matched entity does not approve a new payee or bank change. Hugo independently verifies master changes and Iris reviews them; no learner creates bank details. Due diligence should independently examine identity and ability to deliver, with documented evidence from more than one source. [NZGP, Conducting due diligence checks, planning and verification sections](https://www.procurement.govt.nz/guides/guide-to-procurement/source-your-suppliers/conducting-due-diligence-checks/).

## 5. Financial condition in plain language

Current assets are recorded resources expected to be realized or consumed in the near term; the supplied extract includes cash, receivables, inventory and prepayments. Current liabilities are the supplied near-term obligations: payables, accruals, current borrowing and current tax. The **current ratio** compares their recorded totals: CA / CL, expressed in times. It is an indicator, not proof that all assets turn into cash before all obligations fall due.

The cited UK EFS method defines **quick ratio** as (CA − inventory) / CL. Use that exact labeled variant throughout comparisons. It retains prepayments, which are not cash available for creditors. A separate stricter liquid-assets coverage indicator, (cash + receivables) / CL, can reveal that limitation but still assumes receivable collection; label it separately rather than quietly changing “quick” definitions. Check a positive, nonmissing denominator and consistent entity/date/currency before division. Missing or zero CL produces an incomplete/undefined indicator, not zero or infinity interpreted as a pass. [UK, Assessing and Monitoring the Economic and Financial Standing of Bidders and Suppliers – 2026, sections 2.1–2.4 and Metric 6](https://assets.publishing.service.gov.uk/media/6981bc0484f2153b1124538b/2025-12-31-_EFS_-2025_Final_v3.pdf).

A balance sheet describes a date. Revenue, profit and operating cash flow cover a period. Here annual flows span 12 months in 2025; interim flows span nine months in 2026. A smaller interim flow is not automatically deterioration. Annualizing mechanically would assume seasonality/growth patterns not supplied. Compiled accounts have no audit/review assurance; management accounts are not audited because they are recent. IC-FIN matches documents/arithmetic; IC-CASH matches a September cash balance, not nine-month operating cash generation or account completeness.

Finance interprets ratios alongside cash, aging, obligations, payment exposure and fresh evidence. No universal pass ratio or legal insolvency conclusion is taught. Q2 permits Harbor invitation only under no-advance/current-evidence and later monitoring/reconfirmation controls. Strong finance cannot clear data scope or serious harm.

## 6. Workflow and tool route

| Step | Input/action and owner | Output/check |
|---|---|---|
| 1 | Dana matches ID, BOARD and IC-ID by contracting entity | Identity record; scope of check explicit |
| 2 | Dana transcribes FIN source lines, dates, months, USD and assurance basis | Preserved source data; NOT SUPPLIED stays missing |
| 3 | Analyst rebuilds CA/CL and compares declared subtotals | Zero reconciliation deltas or investigated differences |
| 4 | Analyst checks denominator, calculates ratios and labels formulas | Traceable formulas, units, round display only |
| 5 | Finance interprets cash/aging/period/exposure; Iris checks limits | Restricted referral with confidence, gap, action/owner/date |
| 6 | Dana carries conditions into qualification/plan | Invitation conditions distinguished from later commitment/payment controls |

Workbook: [[Sources/Part_B_Learning_Library/07_workbooks/R4_Due_Diligence_Learner.xlsx|R4 Due Diligence Learner]], Financial A7:AB25, rows 8–25. Row 8 is the guided Maple annual example; fill the other calculation/interpretation fields. Source columns are in Financial Sources A1:AA19. Evidence A7:N61 preserves six domains per candidate; Review A7:M16 carries conclusions. Read Checks A6:E20, but a PASS label does not replace judgment. Manual route: reproduce the same columns in [[Sources/Part_B_Learning_Library/08_templates/T05_due_diligence.md|T05 A/B]] with the CSV.

## 7. Worked calculation and documentary reasoning

Maple annual inputs, USD at December 31, 2025: cash 45,000; receivables 85,000; inventory 40,000; prepayments 10,000. CA = 45,000 + 85,000 + 40,000 + 10,000 = **180,000 USD**. CL = 70,000 payables + 25,000 accruals + 20,000 borrowing + 5,000 current tax = **120,000 USD**. Both match source subtotals; deltas = 0 USD.

Current = 180,000 / 120,000 = **1.50 times**. EFS quick = (180,000 − 40,000) / 120,000 = **1.1667, displayed 1.17 times**. Separate liquid coverage = (45,000 + 85,000) / 120,000 = **1.0833, displayed 1.08 times**. Checks: CL > 0; current ≥ quick ≥ stricter indicator because inventory/prepayments are nonnegative. Only 45,000 is cash; neither numerator is immediately spendable cash. Annual operating cash 25,000 / 12 months and interim 18,000 / 9 months remain different-period evidence. September old receivables 8,000 require follow-up.

Weak: “Harbor at 0.80 is insolvent; Cobalt at 2.20 passes everything.”
Improved: “Harbor's recorded current liabilities exceed current assets and annual operating cash is negative. Finance must examine liquidity/exposure using Q2; no bankruptcy finding is supplied. Cobalt has stronger recorded cover but separate desktop-help/data restrictions remain.” This names the actual signal and prevents a financial metric from overruling unrelated controls.

## 8. Common mistakes

| Error / cause | Check and correction |
|---|---|
| Divide mismatched dates/currencies | Match entity, period-end and USD before formulas |
| Treat missing aging as zero | Preserve NOT SUPPLIED; assign evidence request |
| Compare nine-month and annual cash as equal periods | Label months and investigate comparable current evidence |
| Call compilation an audit | Read COMP limitation and lower confidence appropriately |
| Let a ratio decide solvency or all due diligence | Refer interpretation to Finance; keep domain gates separate |
| Reset the invoice clock at acceptance | P-01 starts at valid, undisputed invoice receipt; acceptance separately controls eligibility |

## 9. Guided practice — 35 minutes

Role: procurement analyst preparing Finance referral. Inputs: Maple annual worked row, G-B-FIN-01 annual/interim and IC-G-B records. Task: rebuild Harbor's CA/CL, source deltas and both labeled ratios for each period, then write 100 words on cash/aging/exposure. Use the Maple formula pattern. Output: two completed rows and referral. Constraints: no invented guarantee/audit or legal conclusion. Success: source totals reconcile and Q2's no-advance condition remains visible.

## 10. Faded practice — 25 minutes

As Dana, check G-C and S-B identity chains and annual financial rows without a formula prompt. Produce two identity rows, annual ratios, one interpretation and one limit per firm. Inputs: ID/FIN/IC records and Q2. Success: Cobalt's strong cover does not clear remote-help scope; Stonebridge's positive cash does not remove payroll/agency/access risks.

## 11. Independent workplace practice — 45 minutes

Complete calculations for all 18 annual/interim rows in the CSV/workbook: CA, CL, source deltas, current, EFS quick and separately labeled liquid indicator. Add a restricted one-page Finance note for G-A/G-B/G-C/S-B, plus identity conclusions for those four. Each conclusion needs source, assurance/period, cash/aging signal, confidence, owner/action/date and invitation-versus-commitment implication. Inputs: all FIN/ID/IC/Q2 records, P-B01. No prices or universal bands are supplied. Success: a second reader can rebuild each ratio and see why no single score decides eligibility.

## 12. Exception — 15 minutes

B11-X01, **SIMULATED outside the case**: a vendor extract reports CA 42,000 USD, inventory 12,000 USD and CL 0 USD, with an unexplained note “liabilities incomplete”; cash/receivables details and assurance basis are missing. Draft the ratio-result fields and a 100-word referral. Do not invent corrected liabilities or conclude exceptional liquidity.

## 13. Submission, feedback and recap

Submit calculations, source reconciliations, four-entity identity/Finance note, and exception. Internal rubric, 20: calculations/checks 6; periods/basis/limitations 4; identity trail 3; proportionate exposure conditions 5; communication 2. Essential errors—fabricated evidence, wrong decision-changing ratio, unsupported insolvency or overriding harm/data—require repair. Use [[Sources/Part_B_Learning_Library/02_R4/B11_solutions.md|key]] for 30-minute feedback; revise for 30 minutes.

Fresh revision transfer, 8 of revision minutes: **SIMULATED B11-R01**, outside Northstar. Annual cash 9,000; receivables 21,000; inventory 15,000; prepayments 5,000; CL 40,000 USD. Interim operating cash 6,000 covers six months; annual 8,000 covers 12. Calculate current/EFS quick/liquid coverage and reject or qualify “cash flow fell 25%.” No other evidence is supplied. Check the key; use remaining 22 minutes to repair original work.

Recap: verify entity and basis, rebuild arithmetic, then interpret exposure with Finance. Glossary: **liquidity**—ability to meet obligations as due; **receivable**—recorded customer amount due; **accrual**—recorded incurred obligation; **ratio**—one measure divided by another; **assurance**—scope of independent examination, absent here for compiled accounts. B12 tests whether resources and quality evidence can deliver the requirement.

## 14. Verified references

R4-S02, [NZGP, Conducting due diligence checks](https://www.procurement.govt.nz/guides/guide-to-procurement/source-your-suppliers/conducting-due-diligence-checks/), planning/verification sections, no displayed update date. R4-S05, [UK, Assessing and Monitoring the Economic and Financial Standing of Bidders and Suppliers – 2026](https://assets.publishing.service.gov.uk/media/6981bc0484f2153b1124538b/2025-12-31-_EFS_-2025_Final_v3.pdf), sections 2.1–2.4 and Metric 6, printed page 47; some appendix headers/page numbering differ. Relevant content read October 27; October 28 supplementary check confirms the stated quick formula. Public-sector bands are not Northstar policy. Case [[Sources/Part_B_Learning_Library/05_shared/R4_supporting_records.md|IC/Q2]] and [[Sources/Part_B_Learning_Library/05_shared/sourcing_policy.md|P-B01]] are simulated. See [[Sources/Part_B_Learning_Library/09_quality/source_register.md|source register]] and [[Sources/Part_B_Learning_Library/09_quality/supplementary_source_checks.md|supplement]].
