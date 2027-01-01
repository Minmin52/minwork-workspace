# L02 - Worked solutions and decision feedback

Version 1.0 | **SIMULATED** | Attempt [[Sources/Part_A_Learning_Library/02_R0/L02_lesson.md|L02]] before opening. These are model reasoning and calculations, not purchase approvals.

## Computer comparison

| Quote | List goods in quoted currency | Goods discount | Net goods | Delivery | Net quoted total | FX USD per currency unit | Net USD | Tax USD | Gross USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q-A | USD 14,400 | USD 720 | USD 13,680 | USD 220 | USD 13,900 | 1.00 | 13,900.00 | 1,390.00 | 15,290.00 |
| Q-B | EUR 12,600 | EUR 0 | EUR 12,600 | EUR 100 | EUR 12,700 | 1.10 | 13,970.00 | 1,397.00 | 15,367.00 |
| Q-C | USD 13,300 | USD 0 | USD 13,300 | USD 900 | USD 14,200 | 1.00 | 14,200.00 | 1,420.00 | 15,620.00 |

Q-A calculation: `20 x 720 = 14,400`; `14,400 x .05 = 720`; `14,400 - 720 + 220 = 13,900`; tax `13,900 x .10 = 1,390`; cash `13,900+1,390=15,290`. All USD.

Q-B calculation: `4 packs x EUR 3,150/pack = EUR 12,600`; delivery adds EUR 100; `EUR 12,700 x 1.10 USD/EUR = USD 13,970`. Tax USD 1,397 and cash USD 15,367. Check: EUR 630 per computer becomes USD 693 goods per computer; `20 x 693 + 110 = 13,970`.

Q-C calculation: `20 x 665 + 900 = USD 14,200`; tax `14,200 x .10 = 1,420`; cash USD 15,620. Check: goods USD 13,300 plus high delivery USD 900. It is not cheapest delivered despite its lower headline unit price.

Net ranking A < B < C. A-B difference: USD 70; A-C: USD 300. Each quantity is 20 computers. Analytical delivered USD per required computer: 695.00, 698.50, 710.00. Preserve original purchase-unit prices in the inputs.

## FX change that reverses the rank

Sensitivity Q-B: `EUR 12,700 x 1.08 USD/EUR = USD 13,716.00` net; assumed tax USD 1,371.60; gross cash USD 15,087.60. This is USD 184 below Q-A and USD 254 below Q-B's base result. Check `12,700 x (1.10-1.08) = USD 254`. At the changed assumption, B < A < C. Record comparison date November 2, 2026 for both rows; 1.08 is an alternative simulated assumption, not a newer market fact.

Optional analytical check: equal-cost FX is `13,900 USD / 12,700 EUR = 1.094488... USD/EUR`. Base 1.10 lies above it; sensitivity 1.08 lies below it. This threshold is not a forecast or a bank quote. An acceptable recommendation may prefer to defer a supplier decision until Finance confirms the rate approach and all commercial requirements; it must still correctly report the arithmetic rank under each supplied assumption.

## Clarification and annotated conclusion

Essential questions: confirm quote tax exclusion and Finance's recoverability assumption; obtain Q-C exact arrival and warranty response; confirm the rate/fee basis for a real comparison. Additional acceptable questions include validity through expected order date, completeness of included accessories and whether partial delivery is permissible. Do not invent a missing warranty duration.

Model conclusion: "For 20 provisionally equivalent computers, Q-A is lowest at USD 13,900 net delivered at the stated 1.10 USD/EUR comparison rate, USD 70 below Q-B. A 1.08 sensitivity makes Q-B lowest at USD 13,716. Both calculations assume ten-percent fully recoverable tax and exclude bank fees. Q-C has not confirmed the November 16 arrival or warranty response. I recommend completing these checks and using the authorized approval route before commitment." Annotation: shows need, basis, difference, sensitivity, missing facts and authority. A defensible alternative is no recommendation until tax/scope confirmation; an unqualified award is not acceptable.

## Independent service answers

| Offer | Annual net calculation, USD | Net | Tax at assumed 10% | Gross cash | At 260 visits: net / tax / gross |
|---|---|---:|---:|---:|---|
| SC-A | `12 months x 1,200/month` | 14,400.00 | 1,440.00 | 15,840.00 | 14,400.00 / 1,440.00 / 15,840.00 |
| SC-B | `4 quarters x 3,350/quarter + 600 once` | 14,000.00 | 1,400.00 | 15,400.00 | 14,000.00 / 1,400.00 / 15,400.00 |
| SC-C | `250 visits x 55/visit + 900 once` | 14,650.00 | 1,465.00 | 16,115.00 | 15,200.00 / 1,520.00 / 16,720.00 |

Base ranking B < A < C. Check SC-B recurring portion: USD 13,400 plus USD 600 = USD 14,000. At 260 visits only SC-C changes: `10 additional visits x 55 = USD 550`; new net `14,650 + 550 = 15,200`. Fixed-fee scope for 260 visits is explicitly confirmed in the activity; do not generalize that promise to unpriced extra services. Ranking remains B < A < C. Service unit costs on a visit basis are optional analytical ratios, not substitute billing terms.

Model recommendation: "SC-B is arithmetically lowest at USD 14,000 net for the stated annual scope, including the one-time mobilization fee. SC-A is USD 400 higher and SC-C USD 650 higher at 250 visits. The final calendar and acceptance process still require confirmation. At 260 visits SC-B and SC-A retain their confirmed fixed fees, while SC-C increases by USD 550 to USD 15,200. I would confirm all inclusions, service locations, access requirements and responsibility for acceptance before requesting authorization. A lower total does not prove that the supplier can deliver the planned service. I have shown tax only under the exercise assumption and would obtain Finance confirmation in a real transaction. This comparison is independent of FA-S01 and does not amend an existing framework."

Model email: "Subject: Cleaning quote clarification - annual coverage. Please confirm the exact service dates and planned visits, the locations and tasks included, equipment/consumable provision, any one-time or additional-visit charges, and the proposed evidence for monthly acceptance. Please confirm whether the stated fee covers the revised 260-visit calendar and identify exclusions. This clarification does not place an order." Keep competing prices confidential. Many phrasings meet the essential requirements.

## Q-C-v2 exception answer

New net: `20 x USD 665 + USD 300 = USD 13,600`; tax USD 1,360; cash USD 14,960. Compared with the original Q-C (called Q-C-v1 here only as a version label, not an additional supplied quote), net falls USD 600; compared with Q-A it is USD 300 less; compared with sensitivity Q-B it is USD 116 less. Check old delivery 900-new 300=600, same as net change.

Change log: "Q-C-v2; delivery 900 -> 300 USD; conditional three-week arrival, still unconfirmed; source L02 change card; net 14,200 ->13,600; effect -600 USD; exact arrival/warranty unresolved; assistant asks supplier for firm date and Dana/Ava for feasible options; no commitment pending required-date and approval review." A three-week arrival after November 2 points to November 23 under a simple calendar interpretation, later than November 16; because the promise is unconfirmed, do not present November 23 as an accepted supplier date. Arithmetic lowest does not satisfy the mandatory need. Possible next steps: seek a confirmed compliant offer, ask requester whether an approved phased solution is feasible, or escalate risk to the owner. Quietly relaxing the date is unacceptable.

## Scoring, error analysis and remediation

Computer calculations 8: A2, B2, C2, FX sensitivity 2. Common basis/assumptions 4: all quantities 20, currency/date direction, discount/charge scope, net/gross distinction (1 each). Clarification 4: identifies missing date/warranty 1, tax/FX limits 1, useful service questions 1, confidentiality/no-order wording 1. Judgment 4: base/sensitivity rank 1, service change reasoning 1, Q-C-v2 deadline hold 1, traceable revision/authority 1. Target 16/20 and resolve decision-changing errors.

Common incorrect responses: EUR goods plus USD delivery without conversion; Q-B price times 20 instead of 4; ten-percent tax called legally required; replacing a missing date with "two weeks" as confirmation; choosing Q-C-v2 solely because 13,600 is lowest; SC-B multiplied by 12 instead of 4. Feedback: identify which field or assumption caused the error, then trace every affected subtotal and conclusion.

Remediation for a decision-changing error: compare fresh cards X `10 each x USD90 + USD50 delivery`, Y `2 packs of 5 x EUR400/pack + EUR20 delivery`, rate 1.20 USD/EUR, no discount, assumed 10% recoverable tax. X net 950/tax 95/cash 1,045; Y net 984/tax 98.40/cash 1,082.40. At 1.10 USD/EUR, Y net 902/tax 90.20/cash 992.20 and becomes lowest. Show both versions, units and a hand check; explain why neither calculation proves delivery-date compliance.
