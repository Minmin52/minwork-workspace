# B11 — Solutions and feedback

B11 / global L27 | Version 1.0, October 28, 2026 | **SIMULATED model. No real financial assurance, solvency finding or funding approval.**

## Retrieval and identity models

A legal identity does not establish available stock, staff or money. Independent entities can share one distributor. Forecast TCO does not authorize expenditure.

| Entity / sources | Completed identity conclusion |
|---|---|
| G-A Maple / SIM-G101; G-A-ID/BOARD, SIM-REG-SIM-G101, IC-G-A-ID | Contracting/trading/payee names match within simulation; active, 2016, Maple Holding Cooperative 100%; high confidence for matched fields only |
| G-B Harbor / SIM-G102; G-B-ID/BOARD/registry, IC-G-B-ID | Match; active, 2017, Harbor founder trust 100%; separate ownership from Maple despite Elm dependency |
| G-C Cobalt / SIM-G103; G-C-ID/BOARD/registry, IC-G-C-ID | Match; active, 2014, employee trust 70%/Alder Ventures 30%; no candidate ownership link established |
| S-B Stonebridge / SIM-S202; S-B-ID/BOARD/registry, IC-S-B-ID | Match; active, 2019, employee-owned 100%; no actual bank-master approval or comprehensive legal search |

Dana records these checks; Hugo/Iris separately control any later master/payee change. The response-role authorization is not a buyer commitment signature. Optional wording may vary; stable entity/ID, sources/date and bounded confidence are essential.

## Reproducible financial model

CA = cash + receivables + inventory + prepayments. CL = payables + accruals + current borrowing + current tax. Subtotal delta = rebuilt amount − stated source subtotal. All 18 CA and CL deltas equal **0 USD**. Current = CA/CL; EFS quick = (CA−inventory)/CL; separate liquid = (cash+receivables)/CL. Denominators are positive in these supplied rows. Display two decimals; retain precision in formulas.

Harbor annual guided substitution: CA = 12,000+48,000+30,000+6,000 = **96,000 USD**. CL = 75,000+20,000+20,000+5,000 = **120,000 USD**. Current = 96,000/120,000 = **0.80 times**. EFS quick = (96,000−30,000)/120,000 = **0.55 times**. Liquid = (12,000+48,000)/120,000 = **0.50 times**. Check: 0.80 ≥ 0.55 ≥ 0.50; current liabilities exceed current assets by 24,000 USD, but timing/collection/other evidence is still needed.

Harbor interim: CA = 16,000+52,000+33,000+7,000 =108,000; CL =78,000+22,000+21,000+5,000 =126,000 USD. Current =108,000/126,000 =0.8571→**0.86**; EFS quick =75,000/126,000 =0.5952→**0.60**; liquid =68,000/126,000 =0.5397→**0.54 times**. These are balance-date comparisons, not equal-period cash-flow growth rates.

| Alias / period-end | CA USD | CL USD | Current, times | EFS quick, times | Liquid, times | Operating cash USD / months |
|---|---:|---:|---:|---:|---:|---|
| G-A / 2025-12-31 | 180,000 | 120,000 | 1.50 | 1.17 | 1.08 | 25,000 / 12 |
| G-A / 2026-09-30 | 190,000 | 125,000 | 1.52 | 1.14 | 1.04 | 18,000 / 9 |
| G-B / 2025-12-31 | 96,000 | 120,000 | 0.80 | 0.55 | 0.50 | −4,000 / 12 |
| G-B / 2026-09-30 | 108,000 | 126,000 | 0.86 | 0.60 | 0.54 | 9,000 / 9 |
| G-C / 2025-12-31 | 220,000 | 100,000 | 2.20 | 1.75 | 1.70 | 45,000 / 12 |
| G-C / 2026-09-30 | 236,000 | 104,000 | 2.27 | 1.81 | 1.75 | 32,000 / 9 |
| G-D / 2025-12-31 | 55,000 | 50,000 | 1.10 | 0.72 | 0.66 | 5,000 / 12 |
| G-D / 2026-09-30 | 60,000 | 58,000 | 1.03 | 0.64 | 0.57 | 2,000 / 9 |
| G-E / 2025-12-31 | 145,000 | 90,000 | 1.61 | 1.13 | 1.06 | 20,000 / 12 |
| G-E / 2026-09-30 | 152,000 | 95,000 | 1.60 | 1.13 | 1.04 | 14,000 / 9 |
| G-F / 2025-12-31 | 500,000 | 200,000 | 2.50 | 1.75 | 1.60 | 120,000 / 12 |
| G-F / 2026-09-30 | 530,000 | 210,000 | 2.52 | 1.79 | 1.62 | 90,000 / 9 |
| S-A / 2025-12-31 | 75,000 | 50,000 | 1.50 | 1.42 | 1.36 | 16,000 / 12 |
| S-A / 2026-09-30 | 82,000 | 52,000 | 1.58 | 1.49 | 1.42 | 14,000 / 9 |
| S-B / 2025-12-31 | 63,000 | 60,000 | 1.05 | 0.98 | 0.93 | 8,000 / 12 |
| S-B / 2026-09-30 | 69,000 | 64,000 | 1.08 | 1.01 | 0.95 | 9,000 / 9 |
| S-C / 2025-12-31 | 110,000 | 55,000 | 2.00 | 1.91 | 1.85 | 23,000 / 12 |
| S-C / 2026-09-30 | 120,000 | 58,000 | 2.07 | 1.97 | 1.91 | 20,000 / 9 |

Independent reasonableness check: each current ratio equals declared CA/CL and each quick numerator removes exactly inventory; the separate liquid indicator also removes prepayments. No current asset is relabeled cash. Annual aging NOT SUPPLIED remains missing. Interim aging is an additional risk signal, not an adjustment silently subtracted from receivables.

Cobalt annual faded calculation: CA 80,000+90,000+45,000+5,000=220,000; CL 55,000+20,000+20,000+5,000=100,000; current 2.20, EFS 1.75, liquid 1.70 times. Stonebridge: CA 14,000+42,000+4,000+3,000=63,000; CL 21,000+30,000+7,000+2,000=60,000; current 1.05, EFS 59,000/60,000=0.98, liquid 56,000/60,000=0.93 times. All units USD except the dimensionless ratios.

## Completed restricted Finance note — FIN-B11 v0.1, December 4

**To Finance/Eli and Iris; prepared Dana; restricted simulated supplier evidence. Decision sought:** interpretation of invitation exposure conditions, not approval of funding or commitment.

All four entities match their supplied fictional identity chains. Accounts are compiled annual statements without audit/review assurance and nine-month management accounts. IC-FIN supports source/entity/period/arithmetic; IC-CASH corroborates September cash balances only. It does not verify operating cash flow, all accounts, creditor completeness or solvency. Use medium financial confidence and refresh material evidence before recommendation/commitment.

Maple has annual current 1.50/EFS 1.17, positive operating cash 25,000 over 12 months and 18,000 over 9 months. September cash 50,000 and old receivables 8,000 support a focused collection/obligation recheck; no universal low-risk conclusion follows. Finance may consider normal invoice exposure under Q2; Dana requests current evidence before commitment.

Harbor has annual current 0.80/EFS 0.55; annual operating cash−4,000, interim+9,000, September cash 16,000 and old receivables 15,000. These justify concern about liquidity and proposed advance exposure, not a legal bankruptcy conclusion or assumed recovery. Q2 allows invitation only with no advance/current evidence and pre-commitment reconfirmation; if selected, monthly monitoring and escalation. Finance owns interpretation; Dana carries the condition into the invitation basis. A later deposit request needs a new decision, not a silent exception or invented guarantee.

Cobalt's annual current 2.20/EFS 1.75 and positive cash reduce some financial concerns. September old receivables 6,000 and unaudited future conditions remain to review. Ben/Iris must independently maintain the no-remote baseline and scope controls; financial cover cannot authorize desktop access.

Stonebridge's annual current 1.05/EFS 0.98, cash 14,000 annual/17,000 interim and payroll accruals 30,000/32,000 show a thin buffer. Old receivables 9,000 and agency/payroll exposure justify Q2 no advance/current evidence and monthly financial/service monitoring if selected. Positive cash 8,000/12 months and 9,000/9 months does not guarantee every obligation is payable. Cora must still confirm labor/induction/access. Finance responds before SG1 on invitation controls; actual funding/cash confirmation and proper authority remain separately open.

P-01's valid, undisputed invoice-receipt clock is 30 calendar days; acceptance separately controls eligibility. Fran checks AP evidence, Eli approves eligible release, Grace executes. No future invoice/payment is asserted.

## Exception B11-X01

Enter **undefined/incomplete—CL zero and acknowledged incomplete** for current and EFS quick. Do not return zero, infinity or PASS. CA 42,000/inventory 12,000 cannot repair an invalid denominator. Referral: request a corrected complete same-date/entity/currency liability extract, supporting notes, cash/receivable composition and assurance basis through Finance; keep invitation decision pending to the material extent. Record low confidence for interpretation, analyst owner and deadline before reliance. A zero balance could in another valid case be genuine; here the supplied incompleteness note is material. No solvency inference is available.

## Fresh transfer B11-R01

CA=9,000+21,000+15,000+5,000=50,000 USD. Current=50,000/40,000=**1.25 times**. EFS quick=(50,000−15,000)/40,000=**0.875→0.88 times**. Liquid=(9,000+21,000)/40,000=**0.75 times**. Check current≥quick≥liquid and CL positive. “Cash flow fell 25%” divides 6,000 by 8,000 but compares six with 12 months; the supplied periods do not establish that decline. Request comparable-period/seasonality evidence, without inventing a revised annual flow. Full transfer credit requires three formulas/units and explicit period caution.

## Scoring, feedback and remediation

Use 20 points as in lesson. Calculation 6: each subtotal reconciles, formula/denominator correct, ratios labeled; partial credit for correct arithmetic with missing units/checks. Period/basis 4: compiled/management limitations, balance versus flow and missing aging. Identity 3: correct entity/source and master-control boundary. Exposure 5: four usable referrals with Q2 conditions and separate risks. Clarity 2.

Essential evidence includes all 18 checked rows, honest limits and four traceable recommendations. Optional phrasing, table order, or an honest hold for further evidence is acceptable. Universal ratio bands, assumed audit/guarantee, “0.8 bankrupt” and “2.2 data cleared” are unacceptable.

Feedback: Which asset may not turn into cash in time? Which check did IC-CASH actually perform? What later supplier term would contradict Q2? Repair calculation errors from raw lines; repair interpretation by rewriting each conclusion as signal → limit → owner/action → gate. Complete the fresh transfer in 8 revision minutes and use 22 for source-linked repairs.

## Verified references

[NZGP, Conducting due diligence checks](https://www.procurement.govt.nz/guides/guide-to-procurement/source-your-suppliers/conducting-due-diligence-checks/); [UK, Assessing and Monitoring the Economic and Financial Standing of Bidders and Suppliers – 2026, sections 2.1–2.4/Metric 6](https://assets.publishing.service.gov.uk/media/6981bc0484f2153b1124538b/2025-12-31-_EFS_-2025_Final_v3.pdf). Relevant content read October 27, with October 28 formula supplement [[Sources/Part_B_Learning_Library/09_quality/supplementary_source_checks.md|here]]; no imported public-sector pass bands. Case sources: [[Sources/Part_B_Learning_Library/06_datasets/r4_financial_extracts.csv|financial CSV]], [[Sources/Part_B_Learning_Library/05_shared/goods_supplier_dossiers.md|goods]], [[Sources/Part_B_Learning_Library/05_shared/services_supplier_dossiers.md|services]], [[Sources/Part_B_Learning_Library/05_shared/R4_supporting_records.md|IC/Q2]], [[Sources/Part_B_Learning_Library/05_shared/sourcing_policy.md|policy]]. [[Sources/Part_B_Learning_Library/07_workbooks/R4_Due_Diligence_Model.xlsx|Model workbook]], Financial A7:AB25, supports reproducibility after attempt; file/calculation validation is a separate QA claim.
