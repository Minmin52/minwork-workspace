# T02 — Price breakdown, three-year TCO and sensitivity

Version 1.0 | Reusable blank tool | SIMULATED Northstar application

Copy this tool and complete the intentionally empty cells. Preserve input units, sources and uncertainty. Use the [[Sources/Part_B_Learning_Library/08_templates/model/T02_cost_TCO_sensitivity_example.md|separate completed example]] during feedback. TCO means total cost of ownership: a comparison of relevant costs over the same service horizon, not simply the supplier's initial invoice.

## A. Decision basis and price breakdown

Record requirement/version, owner, complete-unit definition, baseline quantity, delivery/use date, common horizon, useful life, currencies, rate direction/date, tax assumption, buyer-supplied resources, exclusions and evidence gaps. State which amounts are offers, estimates, internal capacity or contingent risks.

| Option/source | Component | Quantity/unit | Price per source unit/currency | Formula | Net extended amount | Included elsewhere? | Evidence/estimate and owner |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Show hardware, operating-system license, accessories/adapter and delivery separately where supplied. Reconcile the complete-unit amount to the offered total. An offered-price decomposition does not establish the supplier's production costs or profit. Unsupported “should-cost” values must be identified as assumptions requiring evidence.

## B. Whole-life cost build

| Relevant component | Unit and timing | Option A | Option B | Option C | Formula/source/uncertainty |
|---|---|---:|---:|---:|---|
| Initial acquisition including delivery | | | | | |
| Replacement if needed for equal service horizon | | | | | |
| Operation | | | | | |
| Maintenance excluding bundled warranty repair | | | | | |
| Quality allowance excluding maintenance | | | | | |
| Internal transition capacity | | | | | |
| Exit/disposal | | | | | |
| Less uncertain terminal receipts | | | | | |
| Nominal economic TCO | USD, common horizon | | | | |
| Forecast project cash, excluding existing internal capacity | USD, common horizon | | | | |
| Initial supplier commitment candidate | USD net | | | | |

Compute each component once and reuse it. Do not count bundled warranty repair twice, call internal salaries a second supplier payment, or subtract terminal value twice. For an asset lasting less than the horizon, include replacement/service continuity rather than comparing fewer years. Useful life and horizon are different inputs. A three-year service illustration must state later annual renewal/reprocurement and price assumptions; NS-27 itself remains 12 months.

Nominal economic TCO adds relevant undiscounted amounts. Discounted value, if used optionally, needs a stated rate, timing and method and must be labeled separately. No discounting is required here. An acquisition budget cap does not automatically fund all three-year operation or authorize a three-year supplier commitment.

## C. Assumptions and sensitivity record

| Driver | Base value/unit | Source/date | Low/high or alternative | Reason for range | Owner/confidence |
|---|---|---|---|---|---|
| | | | | | |

| Scenario | Changed driver/value | Scope/horizon retained | A TCO | B TCO | C TCO | Ranking/reversal | Budget/process implication |
|---|---|---|---:|---:|---:|---|---|
| | | | | | | | |

Change volume, useful life and FX separately first, then explain any combined material scenario. Label ranges as teaching estimates where no measured probabilities exist. Identify which source-currency amounts actually move with FX. A sensitivity does not approve scope, new budget or retrospective bid criteria. Use one authoritative active case selector in the workbook and the same cost build; retain any scenario captures with their input settings and status.

## D. Payment timing and cash

| Option/terms status | Valid invoice receipt assumption | Acceptance/eligibility evidence | Advance fraction/date | Balance days/date | Net/gross payments | Unapproved condition/risk |
|---|---|---|---|---|---|---|
| | | | | | | |

Under simulated P-01 the default is 30 calendar days from receipt of a valid, undisputed invoice under the approved agreement; acceptance is a separate payment-eligibility requirement. Do not assume that acceptance silently resets the due-date clock. Identify coincident dates explicitly if using them. Gross cash includes the stated tax assumption, even when recoverable tax is excluded from net TCO. Later payment changes timing; it does not by itself create a known nominal saving or accounting profit.

## E. Review and recommendation limits

Record independent hand checks, scope/unit/FX checks, source completeness, formula ranges, replacement/terminal-value check, duplicate-cost check and cash-payment sum. State the model's lowest cost, material uncertainty and next evidence; do not convert a planning rank into an award recommendation without later qualification/evaluation evidence and authority.

For B04–B07 use [[Sources/Part_B_Learning_Library/06_datasets/goods_price_breakdown.csv|price inputs]], [[Sources/Part_B_Learning_Library/06_datasets/goods_tco_inputs.csv|TCO inputs]], [[Sources/Part_B_Learning_Library/06_datasets/data_dictionary.md|units dictionary]], [[Sources/Part_B_Learning_Library/06_datasets/goods_estimate_ranges.csv|ranges]], [[Sources/Part_B_Learning_Library/06_datasets/cash_terms_inputs.csv|cash fractions]] and [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Learner.xlsx|learner workbook]]. Exact bindings: Inputs!C7:F31 and C36:F41; Assumptions!D4, D8, D18, D28 and D38:D42; Cost Build!C7:F42; TCO!C7:H10, C17:J24 and C30:J36.

Method sources: [New Zealand Government Procurement, Total Cost of Ownership](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4); [NIST Handbook 135, 2025](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf); [British Business Bank, cash flow](https://www.british-business-bank.co.uk/business-guidance/guidance-articles/finance/what-is-cash-flow-how-do-you-manage-it). Their methods do not establish Northstar policy, local tax treatment or an applicable discount rate.
