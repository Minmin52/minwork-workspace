# T05 - Receipt, service acceptance and invoice review

Version 1.0 | October 25, 2026 | **SIMULATED evidence and controls** | [[Sources/Part_A_Learning_Library/07_templates/template_library.md|Index]]

Use the common header for each form. An invoice is a request for payment, not evidence that delivery was acceptable. SAP illustrates checking the order, receipt and invoice ([P2P process](https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc)); its [service-entry lesson](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c) distinguishes recording from approval. These forms apply the idea without requiring SAP access.

## Blank goods receipt/test record

| Field | Learner entry |
|---|---|
| Receipt ID/date; PO/line; delivery note | — |
| Receiver/tester and location | — |
| Ordered; arrived; accepted; rejected; still outstanding; UOM | — |
| Serial/batch IDs and condition | — |
| Acceptance criterion and test result | — |
| Evidence links and observation time | — |
| Rejection reason, action/owner/date | — |
| Cumulative accepted quantity and invoice-hold effect | — |
| Authorized acceptance sign-off/status | — |

**Instructions:** References trace goods to order; tester/location make the event inspectable; distinguish physical arrival from acceptance; serials identify units; criterion/result are the test against a requirement; evidence is a supplied observation, not an invented photo; action records disposition; cumulative quantity prevents double counting replacements; sign-off identifies actual authority. Never mark undelivered goods as received to release payment.

## Completed goods record

`GR-G01 | November 16, 2026 | PO-G01 line 10 | DN-G01 | Ben Ortiz | Existing site`

Ordered 20 each; arrived 20; accepted 18 C001-C018; rejected 2 C019-C020, damaged; still outstanding for accepted completion 2. Test log T-G01 and written damage observation E-G01 support the result. Dana coordinates replacement; AP holds billing for the unaccepted units through EX-G01. GR-G02, November 20, accepts replacement serials C021-C022 and references GR-G01; accepted cumulative quantity is `18 + 2 = 20`, not `20 + 2 = 22`. Retain rejected serials/history. Iris reviews evidence before hold release. The delivery note's claim of 20 does not override Ben's test evidence.

## Blank service acceptance

| Field | Learner entry |
|---|---|
| Entry ID/date; PO; supplier; site; service period | — |
| Authorized scope and measurement unit | — |
| Required tasks / actual evidence | — |
| Initial failures and rework requested | — |
| Recheck outcome, time and evidence | — |
| Accepted quantity/value; rejected or disputed part | — |
| Service owner sign-off/status | — |
| Invoice linkage and remaining exception | — |

**Instructions:** Period/site prevent duplicate or misallocated billing; scope/unit define what is accepted; task evidence supports performance; failures stay in the history; recheck proves correction; value follows agreed pricing, not an invented penalty; named sign-off records who accepted; invoice link connects to Finance without replacing its checks.

## Completed service record

`SE-S01 | November 30, 2026 | PO-S01 | ClearPath Cleaning | Existing 500-square-meter site | November 2026`

Monthly ordinary cleaning per FA-S01. Initial draft checklist records two unclean restrooms; contractor reworks November 30; Cora rechecks and signs E-S01/CP-NOV. All required tasks are accepted in the final record. Accepted quantity one monthly unit; value USD 1,200 net; no remaining disputed amount. Retain both initial and corrected evidence. Link INV-S01/CP-1201. Do not invent a credit or erase the failure. This evidence is distinct from the new NS-27 annex requirements.

## Blank invoice review and finance handover

| Check/field | Learner entry |
|---|---|
| AP registration ID; supplier ID/name; invoice number/date/received date | — |
| PO/PR/approval/framework links; site/period | — |
| Quantity/unit versus order and accepted record | — |
| Unit price, discount, charges and net recalculation | — |
| Tax basis/rate/amount; gross; Finance treatment status | — |
| Duplicate search keys, candidates and investigation outcome | — |
| Payee-master verification status; no real account data | — |
| Eligible amount; held amount; reason/owner | — |
| Payment terms, date basis and Finance due-date confirmation | — |
| Hold/release evidence, reviewer/date | — |
| Payment approval reference; Treasury execution status | — |

**Instructions:** Capture invoice identity exactly before normalizing a search copy; references support authority; quantity and value require actual acceptance; recalculation catches price errors; tax is reviewed under exercise assumptions and referred to Finance in real work; duplicates need evidence rather than number similarity alone; payee status must be independently controlled; held/eligible fields prevent silent release; date basis exposes disputed timing; release identifies authorized review; payment approval and execution are separate events.

## Completed invoice review: INV-G01

- Cedar Devices invoice CD-1107, November 17, 2026, PO-G01. Goods `20 x 700 x 0.98 = USD 13,720`; delivery USD 180; net USD 13,900; assumed tax USD 1,390; gross USD 15,290.
- November 17: only 18 accepted, so full invoice is held under EX-G01 pending documented resolution. No unilateral reduction or payment is invented.
- November 20: GR-G02 completes 20 accepted. Iris checks both receipts and releases the hold at unchanged price. Fran prepares eligibility evidence. Under PC-01 the invoice becomes valid/undisputed November 20; adding 30 calendar days, with November 21 as day 1, gives the December 20 planned due date. This example does not fabricate a payment approval or execution date.
- November 21: INV-G01-COPY resubmits CD-1107; it is the same liability. Register as duplicate copy linked to the original and prevent another payable. Check payment status as well as document identity.

**Completed service handover:** INV-S01 dated December 1, CP-1201 for accepted November service: USD 1,200 + USD 120 assumed tax = USD 1,320. BANK-01 on December 2 creates a payee-verification hold; matching the service invoice does not resolve it. Under E5 dated December 3, Hugo's independent CONTACT-CP01 check rejects the requested change, Iris documents the outcome, and Treasury confirms no payment was sent. Only verified unchanged master data and normal separate payment approval may support later execution. PC-01 counts 30 calendar days from valid/undisputed receipt December 1, so the planned due date is December 31; the verification hold does not restart that clock.
