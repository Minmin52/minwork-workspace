# B07 — Solutions, cash schedules and feedback

Version 1.0 | Package verified October 28, 2026 | SIMULATED | Separate model

## Acquisition profiles

All amounts are USD at base FX. Hypothetical advance date January 6, 2027; valid invoice received and acceptance both January 8, 2027. Default 30 calendar days yields February 7; requested 60 yields March 9. Acceptance is a separate eligibility test, not an automatic reset of receipt-based clock. Payment requests remain unapproved.

| Option/profile | Advance net | Advance gross | Balance net | Balance gross | Balance date |
|---|---:|---:|---:|---:|---|
| A default |0|0|12,600|13,860|Feb 7|
| A requested |0|0|12,600|13,860|Feb 7|
| B default |0|0|13,850|15,235|Feb 7|
| B requested 20% |2,770|3,047|11,080|12,188|Feb 7|
| C default |0|0|11,330|12,463|Feb 7|
| C requested 60 days |0|0|11,330|12,463|Mar 9|

B advance 13,850×0.20=2,770; balance 13,850−2,770=11,080. Taxes 277 and 1,108; gross 3,047+12,188=**15,235** =13,850×1.10. Net check 2,770+11,080=13,850. C: EUR 10,300 × 1.10 USD/EUR = USD 11,330; tax 1,133; gross 12,463. Later date does not change either sum. No actual payment or financing benefit is established.

## Annual project-cash forecast

| Net forecast USD | A | B | C |
|---|---:|---:|---:|
| Year 0 initial acquisition |12,600|13,850|11,330|
| Year 1 operation |900|600|700|
| Year 1 maintenance |700|200|160|
| Year 1 quality allowance |600|300|240|
| Year 1 total |2,200|1,100|1,100|
| Year 2 total, same annual assumptions |2,200|1,100|1,100|
| Year 3 recurring |2,200|1,100|1,100|
| Year 3 exit cost |500|500|500|
| Year 3 uncertain receipt |−1,000|−1,800|−1,200|
| Year 3 total |1,700|−200|400|
| Three-year net project cash incl acquisition |**18,700**|**15,850**|**13,930**|
| Existing internal capacity excluded from cash |600|700|3,800|
| Economic TCO |**19,300**|**16,550**|**17,730**|

B check 13,850+1,100+1,100−200=15,850; plus 700 capacity=16,550. C USD 11,330+1,100+1,100+400=13,930; plus 3,800=17,730. B's year 3 negative net forecast reflects estimated resale exceeding that year's modeled recurring/exit outflows; it is not guaranteed income or negative supplier invoice. Capacity difference explains why C has the lowest modeled net project cash while B has lowest economic resources. C also has lowest initial acquisition. Existing IT capacity still matters commercially despite no incremental cash. Forecast contingencies/exit are not actual outcomes.

Full sidecar model: [[Sources/Part_B_Learning_Library/06_datasets/model/goods_project_cash_forecast.csv|goods_project_cash_forecast.csv]]. [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Model.xlsx|R3_TCO_Model.xlsx]] TCO!C7:H10 and C30:J36 must agree on totals/profiles. Cash schedules apply to acquisition, not economic TCO or a separately committed maintenance contract.

## Annotated Finance note and conditions

“B's base economic TCO is lowest, while C uses less incremental project cash under these assumptions because its substantial transition consumes existing capacity. This is not an accounting-profit comparison. Under default terms, no advance is payable; B's 20% advance and C's 60-day balance are requested exceptions only. Before any commitment/payment, Finance should confirm aggregate authority/funding and the applicable approved agreement; review whether an advance is justified and what proportionate security/refund/performance protections are required; establish valid-invoice receipt and acceptance evidence separately; and plan gross acquisition cash plus any tax-recovery timing supported by actual policy. Future operation/maintenance, quality contingency and exit receipts remain forecasts. Do not offset resale against initial invoices. No financing saving is quantified without a supported rate/discount and timing convention.”

Essential conditions: deposit exposure/safeguards, invoice plus acceptance evidence, gross cash/tax funding, proper commitment/payment authority. Optional wording and which safeguard is proposed are flexible; the lesson does not draft final contract/security instruments.

## Exception model

Receipt-based default due date remains February 7 on the stated valid January 8 receipt assumption. Missing acceptance evidence can block payment eligibility; it does not silently create a new contractual due-date clock. Preserve actual receipt/review/acceptance dates and escalate the overdue/eligibility conflict to Finance and the authorized agreement owner for a documented action. Do not invent late-payment law, penalties or an approved extension. If invoice validity/dispute status actually changes, document that evidence and seek the correct agreement/policy treatment. Requested B advance is still unapproved; analysis or lowest TCO does not authorize it. Obtain recorded exception approval and payment eligibility before any instruction. A learner may propose pausing release/escalating instead of prescribing a particular commercial remedy.

## 20-point scoring and remediation

Schedule 5: fractions/net/gross/sums/dates. Cash bridge 5: all three annual forecasts, capacity once, uncertain receipts visible. Terms 4: default/requested, receipt clock, acceptance separate, tax assumption. Risk 4: no authority leap, advance exposure, forecast distinction, Finance escalation. Communication 2. Partial credit for transparent correct method with a localized arithmetic slip; repair all payment-authority and decision-changing errors.

Feedback: “Which amount is an obligation, which a forecast and which an internal resource value?” Common wrong answers include multiplying by 20 instead of 0.20, paying deposit plus full invoice, calling cash 13,930 a TCO of 13,930, automatic acceptance-date reset and treating 60 days as a known saving.

Fresh remediation: simulated acquisition USD 8,000, requested 25% advance, 10% recoverable teaching tax. **Check:** advance 2,000 net/2,200 gross; balance 6,000 net/6,600 gross; net sum 8,000, gross 8,800. If economic resources 9,500 include 500 already-funded capacity, modeled incremental net cash 9,000, not 8,000 and not guaranteed actual spending. Optional additional work outside core.

## References

See [[Sources/Part_B_Learning_Library/01_R3/B07_lesson.md#14. Verified references|B07 verified references]]: R3-S08 NZ MBIE; R3-S09 NIST; R3-S10 British Business Bank; R3-S11 Scottish guidance with scheme-specific limits. Dates, tax and terms are simulated private-policy assumptions.
