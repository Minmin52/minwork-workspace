# Entry diagnostic: worked solutions and preparation guide
Version 1.0 | October 26, 2026 | **SIMULATED** | Open after the 90-minute attempt

## Task 1 worked comparison

QD-A: required 30 each divided by 5 each/pack = 6 packs. Goods `6 packs x USD 18/pack = USD 108`; no discount; delivery 12 once; net delivered `108+12=USD 120`. Assumed tax `120x10%=USD 12`; cash `120+12=USD 132`. Check `30x USD3.60 each +12=120`.

QD-B: goods `30 each x USD 3.40/each=USD 102`; discount `102x5%=USD 5.10`; net goods 96.90; delivery 30 once; net delivered `96.90+30=USD 126.90`. Tax `126.90x.10=USD 12.69`; cash 139.59. Check `30x3.40x.95+30=126.90`. Keep cents; do not tax the undiscounted goods. QD-A is USD 6.90 lower net even though QD-B's headline each price is lower. QD-B's arrival is unconfirmed; arithmetic rank is not approval or confirmed suitability.

Model conclusion: "For 30 compatible cables, QD-A is lower at USD 120 net delivered and USD 132 cash under the stated tax assumption, USD 6.90 below QD-B. QD-A promises May 10; QD-B's approximate timing needs clarification. I would confirm exact compatibility, arrival, tax basis and charge inclusions before using the authorized request/approval process. No order has been placed." Accept equivalent concise wording. Ask QD-B for an exact arrival and ask Finance about tax/cash treatment; additional sensible questions include quote validity and accessory completeness.

## Task 2 model, controls and changed fields

Keep the model closed until you have attempted cleaning: [30-row model](diagnostic_transactions_model.csv) and [10-field correction log](diagnostic_change_log_model.csv). All 30 source rows survive. Correct DQ03 quantity, DQ05 supplier, DQ07 price, DQ09 quantity, DQ12 supplier, DQ20 price, DQ21 date, DQ24 quantity, DQ26 currency and DQ28 currency exactly as their source cards state. Normalizing a confirmed ID is different from guessing a missing pack size.

Disposition: 28 INCLUDE, 1 HOLD (DQ15), 1 EXCLUDE_DUPLICATE (DQ30). DQ15 has unknown BOX content; request supplier source confirmation through the owner and hold any dependent comparison/payment. DQ30 is a confirmed copy of DQ29, so preserve it but exclude its amount from the included subtotal. Other repeated amounts are legitimate separate records. DQ24 is not a credit because its source explicitly confirms positive 3 hours; in another dataset a negative could be a legitimate credit.

| Supplier | Included net USD | Visible check | Base quantity, separately stated |
|---|---:|---|---|
| DS01 |385.00| Eight ordinary USD 40 rows plus DQ07 at USD 45 and DQ09 at USD 20: `8x40+45+20=385` |95 cables each |
| DS02 |324.00| Nine included rows x 2 packs x USD 18/pack |90 keyboards each |
| DS03 |540.00| Nine included rows x 3 hours x USD 20/hour |27 labor-hours |
| Included subtotal |**1,249.00**|`385+324+540=1249`|Do not add these unlike quantities |

This is an included, normalized subtotal rather than total company spend. DQ15's stated purchase-unit extension is known: `2 BOX x USD 18/BOX = USD 36`. Its BOX contents and base-unit quantity remain unconfirmed, so the row stays on HOLD and its USD 36 is kept separate from the included subtotal. A blank included-calculation field means excluded by status, not zero or an unknown quoted price. The confirmed duplicate is also excluded. Use row counts, source-supported corrections and a clear status reconciliation rather than certifying the dirty export as ready for use. Model memo: "Thirty raw rows retained; 28 included, 1 held for unconfirmed BOX contents, 1 confirmed duplicate excluded. Included net USD 1,249.00; DS02's included amount does not contain DQ15's separate nominal USD 36 extension. Supplier confirmation is required for its base-unit normalization and dependent use. No invoices have been approved for payment by this data exercise."

## Task 3 annotated model documents

**Draft PR DI-PR01 v0.1, unapproved:** Requester Ava; need 24 new training seats equipped for May 11, 2027; quantity 24 EACH headsets; no usable existing units; purpose participation in training; supported application to be confirmed by Ben. Scope provisional: headset compatibility/connection/accessories to be confirmed by Ben. Budget ceiling USD 900 net, distinct from estimated amount (not established; obtain quote). Tax/cash confirmation with Finance. Delivery date to be established with enough time for Ben's acceptance tests before May 11; do not equate arrival and readiness. Acceptance owner Ben; evidence/test method pending. Approval: route supported total under P-01, Robin if within delegated threshold and no conflict; no approval or supplier commitment exists. Next actions: Ava/Ben clarify requirements, Dana obtain a supported estimate, Finance confirm funding/tax, then seek proper authorization. Essential fields are the need, known quantities/date/budget, unknown-value status, roles and next step. Different layouts are acceptable.

**Model email:** "Subject: Clarifications for DI-PR01 training headsets. Ava and Ben, I have drafted a request for 24 new headsets for the 24 new seats needed by May 11. Please confirm the training application, connection type, included microphone/accessories and the test that will demonstrate compatibility. Is Brand Blue a preference, or is there a documented technical reason for it? Please confirm the latest acceptable delivery date allowing time for testing and the response needed if units fail. Dana, once scope is clear, please obtain a quotation with units, delivery, validity and warranty response so the estimate is supported. Finance, please confirm whether the USD 900 ceiling excludes recoverable tax, the gross cash requirement and funding availability. I have left the estimated amount and approval status open rather than inventing a price. This is a clarification request and does not place an order. I will update the draft for the authorized approval route after these facts are confirmed."

## Score and analyze causes

The optional internal diagnostic score is 60 points; this is not a gate. For Task 1, award up to 6 points for units and conversion, 6 for components and tax, 4 for a manual check, and 4 for a qualified comparison and questions. For Task 2, award up to 6 points for supported corrections, 6 for dispositions and preserved rows, 4 for totals and checks, and 4 for a qualified memo and follow-up. For Task 3, award up to 5 points for a clear need, quantity and date; 5 for budget, estimate and unknowns; 5 for roles and authority; and 5 for a useful email. Give partial credit for a visible correct part. Do not award evidence points for an unexplained correct number.

Use cause labels INPUT (wrong copied fact), UNIT, FORMULA, ASSUMPTION, EVIDENCE, AUTHORITY or COMMUNICATION. For each error record old answer, cause, corrected answer, check, affected decision and next practice. An isolated slip corrected by a check differs from an unresolved misunderstanding. Mark guessed evidence separately from arithmetic.

Recommended preparation: complete all R0 regardless of score. If a unit, rate-direction, percentage-base or decision-changing formula error remains, add 30-60 minutes of fresh arithmetic before L01/L02 and verify it without the key. If source preservation, duplicate handling or unknown/zero errors remain, add 30-60 minutes repeating a five-row subset before L04. If the PR has an invented approval, price or technical fact, rewrite it as an honest draft and explain authority boundaries aloud. A score 48/60 can be a useful self-study signal, but no score substitutes for correcting these important errors; 48 is not an official CIPS/ISM threshold.

Fresh preparation check: 17 cables, packs of 6 at USD 24, delivery 6, no discount, assumed 10% tax. Need 3 packs = 18 cables, 1 surplus; net `3x24+6=78`, tax 7.80, cash 85.80. Explain why surplus and arrival still require confirmation. For the data task, state why a missing BOX factor cannot be replaced with the most common pack factor. Retain v0.1 and corrected v0.2; additional preparation and reviewing this guide are separate from the 90-minute timed diagnostic.
