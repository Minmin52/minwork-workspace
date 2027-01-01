# Independent review of shared inputs and templates

Version 1.0 | October 25, 2026 | Reviewer: R0 research/authoring agent | Read-only review of shared source and template files; no source/template edits made by this reviewer.

## Scope and conclusion

Read the current case brief, policy/framework pack, acceptance evidence, template index and T03-T06/T08-T09 in full; searched the other template files for linked case facts. Checked source identifiers, physical-versus-accepted goods, calendar arithmetic, service rework, payment clocks, approval/funding/eligibility and the distinction between R1 execution and R2 requirements.

The shared pack supplies the essential inputs for the R1 learner reconstruction without real suppliers, real bank details or invented signatures. The stale template evidence description and receipt-wording ambiguity identified during review have now both been corrected by their authors and independently rechecked. External source accuracy was not re-researched in this review; this review concerns consistency and completeness of the supplied simulation.

## Findings and closure

| ID / priority | Concrete finding and consequence | Required correction / status |
|---|---|---|
| SH-01 / P1 | T05 completed goods record says "Test log T-G01 and photos E-G01 support the result." The controlling acceptance evidence defines E-G01 as a written damage observation and explicitly says no photographs are supplied or claimed. A beginner copying T05 would claim nonexistent photographic evidence. | Replace the photos claim with "written damage observation E-G01" and, preferably, cite T-G02 for the replacements. Root notified the template/R1 author. **Closed: independently read the saved T05 correction; it now cites the written damage observation E-G01 and makes no photograph claim.** |
| SH-02 / P2 | Annex A initially called GR-G01 "18 received" and "received/accepted quantity 18," obscuring the difference between 20 physical arrivals and 18 accepted units. T05 already distinguished arrived 20/accepted 18/rejected 2. | Root corrected Annex A: 20 physically arrive; C001-C018 accepted; C019-C020 rejected and segregated. **Closed by independent read of the saved corrected row.** No quantity or monetary change was needed. |

No other essential source-data gap was identified in the reviewed scope. Planned forward reference T10 -> G1 is not yet authored because assessment creation follows L16; this is a production dependency, not a broken completed-assessment claim.

## Traceability and completeness checks

| Learner work | Supplied evidence and result |
|---|---|
| Authorized goods request/order | PR-G01, AP-G01, FUND-G01, FA-G01 and PO-G01 identify need, budget approval, separate funding, permitted direct framework route, remaining ceiling, scope, dates and reproducible USD 13,900 net / USD 15,290 gross. No further competition or extra scope is inferred. |
| Goods arrival and acceptance | DN-G01 identifies original C001-C020. T-G01 records every C001-C018 as passing the stated fictional tests. E-G01 records the two rejected damaged units. T-G02/GR-G02 record C021-C022 replacements passing on November 20. EX-G01 documents the hold and authorized unchanged-price resolution. |
| Correct goods count | Original physical arrivals 20 + replacements 2 =22 distinct physically arrived serials across both events; rejected original units remain in history. Accepted 18 + replacements 2 =20. No additional two-unit invoice, extra delivery fee or 22-unit accepted receipt is authorized. |
| Services for one actual exercise period | FA-S01, PR-S01, AP-S01, FUND-S01 and PO-S01 establish 12 monthly units, USD 14,400 net annual commitment and USD 1,320 gross monthly funding plan. CP-NOV/E-S01/SE-S01 supply November acceptance only. Future monthly performance and payment evidence are not fabricated. |
| Service calendar | CP-NOV names all 21 weekday visits in November 2026 at the 500-square-meter existing site, with no November closures. November 1 is Sunday; first scheduled visit is November 2. The November 30 failure is within one of these 21 visits, not an extra 22 ndvisit. |
| Service rework | November 30 initial failure 19:30; rework 19:50; recheck 20:00; final acceptance 20:10. Both failed and corrected observations are retained, with no added fee or invented credit. R2's next-working-day inspection/rework targets do not govern this R1 event. |
| Invoice/duplicate | INV-G01/CD-1107 and INV-G01-COPY link the same supplier, PO, amount and liability; the copy is not a new payable. INV-S01/CP-1201 identifies November service and references PO-S01/SE-S01. Invoice totals match the stated assumptions. |
| Bank-change exception | BANK-01, pre-existing CONTACT-CP01 and E5 provide request, independent contact route, denial, Iris's rejection and Treasury's confirmation that no affected payment was sent. No real phone number/account is required. T06 correctly leaves unprovided exact call time/incident number as not supplied rather than inventing them. |
| Authority and final status | P-01, case roles and T03 distinguish budget approval, funding confirmation, buyer release, acceptance, AP eligibility, payment approval and Treasury execution. Eli can approve payment but Grace executes. Source records do not supply a final payment-approval or execution event, so the learner must not claim actual payment. A finance handover can be complete while actual payment remains pending. |

## Independently recomputed controls

- Python datetime count confirms **21 weekdays in November 2026**, matching CP-NOV's listed dates.
- Inclusive February 1, 2027-January 31, 2028 has **261 weekdays**. The annex closure CSV contains **11 unique in-period weekday closures**, leaving **250 visits**. This is a separate 600-square-meter R2 annex calendar, not an update to the R1 existing-site calendar.
- November 20 +30 calendar days = **December 20, 2026**. December 1 +30 calendar days = **December 31, 2026**. These match PC-01. Bank verification does not restart the clock. No automatic weekend adjustment or fabricated payment date was inferred.
- Computer amount: `20 x 700 x 0.98 +180 =13,900 net`; assumed 10% tax 1,390; gross 15,290. Service: `12 x 1,200 =14,400 net`; assumed tax 1,440; annual gross 15,840; monthly gross 1,320.
- Programmatic local-link check over all shared/template Markdown files found only the planned T10 forward link to the not-yet-authored G1 assessment. All existing shared/template local targets resolve.

## R1 authoring checkpoints

Use the actual source identifiers instead of inventing daily test photographs, signatures, receipt events, payment approvals or future-month acceptances. Name T-G02 where a replacement test is used. Preserve the initial rejection and initial restroom failure. Treat approval, funding and payment as distinct evidence. Retain R1's 21-visit November calendar and same-visit rework; use R2's 250-visit annex baseline and next-working-day clocks only in the new requirements stream.

SH-01 and SH-02 are independently confirmed closed. This review does not certify learner competence or a G1 pass.
