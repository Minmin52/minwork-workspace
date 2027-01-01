# L10 - Solutions and feedback

Version 1.0 | **SIMULATED model pack** | [[Sources/Part_A_Learning_Library/03_R1/L10_lesson.md|Lesson]]. Models do not establish real payment, learner performance or G1 completion.

## Retrieval and opening

A transaction line may be part of an invoice; a duplicate copy can repeat the same invoice without creating a new obligation; payment is a separate executed financial event. Same-priced monthly services can be valid for different periods. Screened candidates require evidence, not deletion. GR-G02/T-G02 and prior records support 20 accepted; Iris's review resolves EX-G01. A paid/unpaid status cannot be inferred from an invoice arrival date.

## Complete screening decisions

| Row | Candidate/reason | Evidence and disposition | Next control |
|---|---|---|---|
|REG01|Original CD-1107|Retain original goods invoice; acceptance mismatch resolved by supplied EX-G01/receipts|Review unique-liability/payment status; no actual execution supplied |
|REG02|Same Cedar/reference/value/PO, trailing space|SC-L10A confirms original liability; mark duplicate submission, linked REG01/INV-G01|No new payable; preserve copy/received date and reviewer outcome |
|REG03|Original CP-1201 November service|Retain; SE-S01 supports November, arithmetic 1,200+120=1,320 USD|Payee/duplicate/payment controls remain |
|REG04|Reference normalizes similarly; same November/value|SC-L10B explicitly confirms resend of REG03; no new liability|Preserve original reference and source confirmation; no new payment |
|REG05|Same amount as REG03 but distinct reference/period|SC-L10C confirms separate December bill; not a November duplicate|Hold eligibility: request December acceptance from Cora; annual PO insufficient |
|REG06|Same Cedar/reference/PO but EUR instead of USD|SC-L10D leaves currency and duplication unresolved|Hold as possible duplicate/erroneous currency; Fran/Iris review, Dana seeks supplier clarification; do not convert/total |

REG02 and REG04 are confirmed copies because the underlying-work evidence confirms them, not because punctuation was removed. REG05 is distinct but unsupported for acceptance; “not duplicate” does not mean “pay.” REG06's different currency must not bypass the reference/PO conflict. Acceptable screening keys may vary; preserving raw evidence and reaching the evidence-supported decisions are essential.

Two confirmed original supported invoices total `USD 15,290 + USD 1,320 = USD 16,610 gross` before any review of actual payment history. This is not a statement that the full amount remains unpaid or may be paid now. REG05 would add USD 1,320 if later valid/accepted and eligible; that is not currently established. REG06 is EUR and unresolved, so exclude it from a USD total rather than applying an unrelated rate. Duplicate copies do not add spend.

## Completed duplicate exception records

`DUP-G01 | INV-G01-COPY/REG02 received Nov 21 | Candidate original REG01/CD-1107 | Same Cedar/PO/value/underlying goods; source SC-L10A confirms copy | Hold any new registration/payment | Fran compares originals and payment history; Iris reviews disposition | Confirmed duplicate submission, no new payable; original retained | Review actual payment status before Finance release`.

`DUP-S01 | REG04 cp1201 | Candidate original REG03/CP-1201 | Same November work/value; SC-L10B confirms resend | Hold additional payable | Fran records raw/normalized reference and source confirmation; Iris reviews | Confirmed copy, linked original, no new liability | Original remains subject to normal eligibility/payee/payment checks`.

Record actual reviewer dates/times when supplied or performed in the simulation; do not fabricate a signature. Source-confirmed classification and pending actual review can be separate fields in a learner draft. No document is destroyed merely because excluded from totals.

## Combined ethics, exception and decision log

Carry the earlier ethical issues into the integrated pack. The following model rows distinguish a prepared response from a supplied completed outcome. The [[Sources/Part_A_Learning_Library/03_R1/L09_solutions.md|L09 models]] provide the full refusal, disclosure and verification wording; retain those records rather than treating the issues as having disappeared.

| Source / issue | Model entry and evidence | Owner / open action / closure condition |
|---|---|---|
| E1 / attempted approval avoidance | Refuse four smaller orders for the known USD 13,900 need; AP-G01 supplies Eli's proper aggregate approval. Preserve the original E1 message and link the prepared refusal. | Dana/Eli review the proper route. The model does not claim four split orders were actually issued. A recorded refusal and use of the authorized aggregate route close this response, not the underlying invoice controls. |
| E2 / gift and competitor-quote request | Decline the USD 100 gift card and refuse quotation disclosure under P-01; retain E2 and the response prepared in L09. | Iris receives the escalation. Do not claim an actual gift return, completed incident review or external communication without a source; record any pending review separately. |
| E3 / sibling at ClearPath | Link the disclosure drafted in L09; affected learner participation is held pending Iris's direction and an unaffected reviewer. | Iris owns the review/assignment. No actual named replacement or completed assignment is supplied, so that action remains open. Do not conceal the conflict or self-authorize continued participation. |
| E4 / initial service failure | CP-NOV/E-S01 retain the November 30 failure of two restrooms, rework and Cora's 20:00 recheck; SE-S01 is signed at 20:10. | Cora's supplied evidence supports November acceptance only. Preserve both failure and recheck; no future-period acceptance or unagreed deduction follows. |
| E5 / bank-change investigation | December 3 source outcome: Hugo's independent CONTACT-CP01 confirmation denies BANK-01; Iris rejects the change and Treasury reports no affected payment sent. | Record the master-change outcome and incident referral. Normal invoice, conflict-review, payment-history and separate payment-approval controls still apply; no normal payment execution is supplied. |

Append DUP-G01/DUP-S01 and the open REG05/REG06 rows to this combined log. Every open row needs a source, owner, next action and evidence required for closure. A later verification outcome must not be backdated, and resolving one issue does not silently resolve the others.

## Goods manifest and invoice model

| Source group | IDs/purpose | Status/owner |
|---|---|---|
|Need/agreement|PR-G01/FA-G01|20 C16 each existing site; original scope; Ava/Dana |
|Authority/funding|AP-G01 and separate FUND-G01|Eli authorization 13,900 net;15,290 gross plan, conditional eligibility |
|Order|PO-G01 v1 November 2|Dana's supplied release; no unauthorized amendment |
|First delivery/evidence|DN-G01,GR-G01,T-G01,E-G01|20 physical,18 accepted,2 rejected; Ben, written damage evidence |
|Replacement|GR-G02/T-G02 November 20|2 accepted replacements; cumulative 20, no extra charge |
|Invoice/hold|INV-G01/CD-1107,EX-G01|13,900 net+1,390 tax=15,290 gross; hold released by Iris Nov 20 |
|Duplicate|INV-G01-COPY/DUP-G01|Same liability; preserve copy, no new payable |
|Finance status|PC-01/review/handover|December 20 planned due; actual payment approval/execution not supplied |

The receipt invoice mismatch was real on November 17 even though later resolved. Manifest entries should point to the shared source file/section or attached learner reconstruction, retaining dates and related IDs. No photograph or learner-observed delivery is claimed. Any payment run still requires checking existing payments to prevent a second transfer.

## Service manifest and invoice model

| Source group | IDs/purpose | Status/owner |
|---|---|---|
|Need/agreement|PR-S01/FA-S01|Existing 500 m² site,12 months; Cora/Dana |
|Authority/funding|AP-S01/FUND-S01|Eli 14,400 net annual approval, separate 15,840 gross funding plan |
|Order|PO-S01 October 29|12 monthly units, no annex/weekend additions |
|Performance/acceptance|CP-NOV/E-S01/SE-S01|21 November visits; retained two-restroom failure/rework; Cora accepts November 30 at 20:10 |
|Invoice|INV-S01/CP-1201|November only,1,200 net+120 tax=1,320 gross |
|Master exception|BANK-01/E5|Dec 3 Hugo independent CONTACT-CP01 denial; Iris rejects change, internal incident referral; Treasury confirms no affected payment sent |
|Finance status|PC-01/handover|December 31 planned due; use only verified unchanged data after normal separate approval; no executed payment supplied |
|Service screen|REG04/05 findings|Confirmed ClearPath copy excluded; December acceptance missing. The Cedar EUR conflict REG06 belongs to the goods/shared exception index. |

E5 rejects the requested master change; it does not prove that a normal invoice was paid or authorize future services. Do not backdate the December 3 result. Open REG05 owner: Cora supplies December evidence, Fran reviews before eligibility. Open REG06 owners: Dana requests currency/original confirmation, Fran/Iris resolve possible duplicate; keep affected payment held. Requested follow-up can be “before any release”; a learner may propose a review date explicitly as a proposed deadline rather than pretend it came from the source.

Model Finance handover: “The pack traces one Cedar goods invoice CD-1107 and one accepted November ClearPath invoice CP-1201. Their gross values are USD 15,290 and USD 1,320; copies REG02/04 create no additional liability. Goods acceptance is 20 after linked replacements and Iris's November 20 hold release; PC-01 gives December 20 planned due. Cora's November service evidence supports CP-1201 only; its planned due is December 31. BANK-01 was independently denied through CONTACT-CP01 on December 3 and Iris rejected the change; Treasury reports no affected payment was sent. Retain verified unchanged master data and obtain normal separate payment approval. Actual payment execution for the normal invoices is not supplied and must be reconciled before release. REG05 lacks December acceptance; REG06's EUR conflict remains held. No future acceptance, refund, altered invoice or additional scope is invented.”

The normal handover must also carry the E3 open control: "The learner's ClearPath conflict disclosure is with Iris; direction and an unaffected reviewer assignment are not supplied. The learner must not complete an affected review or mark that action closed. Route affected decisions through Iris and an authorized unaffected reviewer." This is separate from the bank-change outcome and invoice arithmetic.

## L10-X changed-case solution

New evidence in this standalone variant confirms SIM-PAY-G01 executed USD 15,290 for original CD-1107 on December 20 after approval. The copy received December 21 is still the same liability, so another payment must be blocked. Reconcile reference, supplier, amount and underlying PO to the supplied payment record, preserve the original and copy and report attempted second processing to Fran/Iris. If a second payment had actually occurred, Finance/Treasury would lead reconciliation/recovery under authority; no refund is supplied or assumed here.

Oral model: “The received date changed, but the supplier invoice and underlying obligation did not. This variant supplies an executed payment record for the original, so the copy must not generate another payable or transfer. I would retain both submissions, link the copy to CD-1107 and SIM-PAY-G01, stop any proposed second payment and ask Fran/Iris to record the outcome. Deleting the original would hide the evidence needed to prevent duplication. I can assemble evidence and escalate; I cannot erase records, release payment or invent recovery.”

## Scoring and remediation

Five criteria carry 4 points each: duplicate reasoning, traceability, accurate amounts/dates/status, risk/ethics/authority and communication. Full marks mean complete and correct performance. A score of 3 indicates a minor omission, 2 a repairable partial response, 1 a major gap, and 0 absent or unsafe work. Target 16/20 without unresolved critical fabricated evidence, concealed conflict, decision-changing error or unauthorized action. Different manifest layouts, screening rules and professional wording are acceptable if the evidence-supported outcomes remain intact.

Feedback asks: Can each disposition be traced? Did you confuse duplicate status with eligibility? Did you count copies as spend? Does each open exception have an owner/evidence trigger? Does “closed” identify exactly what is resolved? Did you state a payment as executed without a source?

Remediation: create a three-row standalone service register: invoice A for January at USD 500; copy A for January at USD 500; invoice B for February at USD 500. A source confirms the copy; only January acceptance is supplied; no payment history is supplied. Correct result: one January liability for eligibility review, one retained duplicate copy with no new payable, and one distinct February bill held for missing acceptance. The supported invoice total of USD 500 does not prove unpaid status or authorize payment. Explain this without the model, repair the failing pack section and log v0.2. If the authority/evidence error remains, repeat before starting R2. This package completion does not establish learner G1 success or professional competence.
