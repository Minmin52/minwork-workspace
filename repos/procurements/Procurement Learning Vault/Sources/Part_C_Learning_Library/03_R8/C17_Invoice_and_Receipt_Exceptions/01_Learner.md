# C17 — A discrepancy needs evidence, an owner and a traceable resolution

Version 1.0 | R8 | All records, correction events and decisions below are SIMULATED

## Opening problem, retrieval and objectives

An invoice is arithmetically correct at the wrong unit price. Another bills twenty kits when fewer have been accepted. A cleaning invoice has attendance but no authorized acceptance. A colleague suggests changing the PO, filling the receipt or calling the supplier's promise a completed correction. Those moves would hide the discrepancy rather than resolve it.

During the first five minutes of concepts retrieve C16's line key, ordered/arrived/accepted distinctions and invoice clock. You will detect price, quantity and acceptance gaps; calculate the actual affected amount; expedite with truthful facts; preserve holds and owners; distinguish correction evidence from a promise; reconcile the remaining liability; and define what closes each issue without inventing a universal payment rule.

## 1. Start with the original and the precise mismatch

Register the supplier original with exact identity, number/date/receipt time, branch, currency and source version. Identify the affected line and comparison: invoice price versus released PO; invoiced quantity versus actually authorized acceptance; or missing acceptance evidence despite attendance. Preserve the original even if the supplier later issues a corrected document or credit. A discrepancy may be a mistake or missing evidence; do not label it proven fraud without facts.

SAP's invoice-verification illustration checks factual, price and arithmetic information, with payment blocking depending on configuration ([R8-S05: SAP Learning, Entering an Invoice for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/entering-an-invoice-for-stock-material_c5215178-39f9-4023-8c54-2a8976f9566a)). Northstar's policy requires a recorded affected hold and appropriate review. No matching tolerance is supplied. A screen that accepts an amount does not authorize it. Recording the actual invoice amount accurately is different from changing the PO to make that amount appear approved.

## 2. A consistent exception workflow

Use nine linked elements. **Detection:** state the observed difference. **Affected documents:** identify branch, contract/PO/version/line, receipt/entry and invoice. **Factual checks:** test source units, dates, quantity, price, acceptance and prior corrections. **Immediate protection:** record the hold/action within your role. **Owner/authority:** name who can investigate, correct, accept or review. **Communication draft:** ask for the exact evidence or correction without promising payment. **Correction evidence:** retain the actual new document/event and its source. **Reconciliation:** explain quantity and signed financial balance. **Closure:** state what evidence and reviewer decision close the specific issue and what remains separate.

Weak: “Supplier said fixed; close.” Improved: “Credit CN-X references the original invoice/line with the correct negative net/tax/gross amounts; the actual receipt/test evidence and identity/duplicate/payee checks reconcile; the required reviewer records the affected hold decision. Separate payment approval/execution is still pending.” The improved record can be inspected. A promise to send a credit is not a credit; a projected delivery is not receipt.

## 3. Price, quantity and acceptance are different questions

For a price error on unchanged accepted quantity, calculate `invoice quantity × (invoice unit price − authorized unit price)`, then the separately stated tax effect. Do not multiply by the quantity twice or treat reporting FX as invoice currency. For a quantity gap calculate physical shortage and accepted-completion gap separately. Ordered 20, arrived 18, accepted 17 means physical shortage 2 and accepted-completion gap 3; it does not mean three missing physical deliveries. One arrived unit failed its acceptance test.

Missing acceptance is an evidence problem, not automatic proof that no service occurred. Attendance supports presence, but the required task/rework and Cora sign off are still needed. SAP distinguishes service entry from its approval ([R8-S07: SAP Learning, Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c)); configured automatic release else where is not Northstar permission to invent acceptance. A complete later record can support review; it must not erase the original gap or missed service target.

## 4. Expedite the actual need without promising an unauthorized change

**Expediting** means following up and coordinating a time-critical requirement: establish current facts, ask for a specific recovery plan, identify dependencies, compare revised dates with the required use sequence, assign owners and monitor actual evidence. It does not mean overriding acceptance or buying an unapproved premium service. A complete plan distinguishes a supplier promise from an actual arrival, test and correction.

For NG-27 check twenty complete kits, entitlements/adapters, the January 6 08:00 contractual date, testing/deployment and January 11 09:00 use. If completion is late, record the breach and actual impact; do not backdate the delivery note. Ava/Nia assess readiness/contingency, Dana coordinates the supplier and Iris/Finance/specialists review contractual/financial consequences as appropriate. An additional or unpriced rush fee needs its own scope/approval route. A genuine need change is not quietly added to an old PO.

For NS-27 keep actual ordinary visit/rework clocks and immediate unsafe escalation. Accepting a later corrected outcome does not turn a missed 12:00 target into on-time performance. Record the failure, correction, residual issue, owner and evidence for the next operational review. No automatic penalty, credit or new service term is invented.

## 5. Hold, eligibility, date basis and overall closure

A hold protects an affected route while required evidence is unresolved. Define scope: full invoice or a proposed disputed part under proper review; this case does not grant unilateral partial-payment authority. A non matching invoice cannot be released simply by calculating the correct amount and paying it. Finance needs the actual authorized correction and eligibility evidence.

The thirty-calendar-day rule uses receipt of a valid, undisputed invoice. Whether a disputed wrong-price invoice becomes valid after correction requires the actual agreed facts/Finance record. Missing acceptance can block eligibility without automatically resetting a valid invoice clock. The worked cases below provide specific date-basis records; their facts are not universal rules. Keep original receipt, validity/dispute determination, acceptance, hold release, approval and execution dates separately.

An issue can close while another remains open. Actual replacement tests may close a quantity mismatch, while late-delivery performance consequences still require an owned review. Label this accurately: `quantity evidence reconciled; delay issue remains open`. Do not mark the entire arrangement closed or all performance achieved from one correction. Part C hands unresolved operational items to D with evidence and owner; it does not conduct sustained SRM or claim realized benefits.

## 6. Worked exception W1 — correct arithmetic, wrong goods price

**C17-W1 source facts:** same twenty accepted complete kits and EUR 525 released unit price; invoice C17-W1-INV bills 20×EUR 530, received January 8 10:00. Net `20×530=EUR10,600`; tax 10%=EUR 1,060; gross EUR 11,660. The authorized line is `20×525=EUR10,500net`, gross EUR 11,550. Price excess `20×(530−525)=EUR100net`; tax difference EUR 10; gross excess EUR 110. Check `11,660−110=11,550`.

Fran preserves the original and records the full affected invoice hold; no PO price increase or unilateral partial payment is authorized. Dana's local supplier draft asks for a source-linked correction to the actual released price. **New supplied correction CN-C17-W1**, January 11 09:00, references the original invoice/line: net−EUR 100, tax−EUR 10, gross−EUR 110, with no second replacement invoice. Nia's full acceptance remains linked; duplicate/payee checks find no other liability/change within this branch. Finance **C17-W1-DATE**, January 11 10:00, expressly confirms that the disputed amount is resolved and the valid-undisputed invoice basis is January 11; thirty calendar days gives February 10.

Iris's **C17-W1-REV**, January 11 10:15, records the price-hold resolution on invoice+credit and the matching evidence; eligible payment approval and Treasury execution remain separate, not supplied. Closure is supported for the price discrepancy because actual correction, arithmetic and review exist. The case-specific date determination is not an automatic rule that every credit restarts a clock. The original invoice is retained, not deleted or silently edited.

## 7. Worked exception W2 — short arrival and one failed kit

**C17-W2 source facts:** PO 20 EACH at EUR 525; January 6 08:00 arrival 18; Nia's per-serial tests accept 17, with W2-G018 failing display output. Two kits have not arrived. Invoice bills 20 at the correct unit price, EUR 10,500 net/EUR 11,550 gross. Physical shortage `20−18=2`; accepted-completion gap `20−17=3`. Amount associated with three not-yet-accepted units is `3×525=EUR1,575net`/EUR 1,732.50 gross, but that calculation does not authorize paying the rest or rewriting the invoice. The full invoice route is held for documented resolution under this case's review.

Dana expedites the two missing complete kits plus correction/replacement of the failed unit; Nia/Ava check recovery/testing/contingency. **New DN-C17-W2-02**, January 7 15:00, supplies missing W2-G019/G020 and replacement W2-G021 for returned failed G018, with no extra charge. **NG-A01-C17-W2-02**, Nia January 8 07:45, records all six tests passed on the three new serials. Distinct accepted total `17+3=20`, not 21. Physical arrivals 21 include the rejected/returned unit; retain that history.

**C17-W2-REV**, January 8 09:00, records Nia/Ava's usable-completion findings and Iris's resolution of the quantity-evidence hold after source review; Finance confirms unchanged invoice price/valid-undisputed receipt January 8. No actual payment approval/execution is provided. The January 6 complete-delivery promise was missed: retain **C17-W2-DELAY** with Dana/Iris and the relevant specialist for delay/contractual consequence review. No automatic penalty or waiver is supplied. Close the receipt/quantity mismatch only; do not call the late delivery compliant, invent a price deduction, or claim the separate delay issue is resolved.

## 8. Worked exception W3 — service attendance without full acceptance

**C17-W3 source facts:** first February invoice 1 MONTH×USD 1,137.50 +1 ONE-OFF×USD 150 =USD 1,287.50 net; tax USD 128.75; gross USD 1,416.25. Nineteen attendance entries exist, but the last restroom failure identified March 1 08:00 has a 09:00 ordinary rework request and no 12:00 passed recheck or Cora monthly acceptance in the initial packet. Fran holds the affected invoice eligibility and asks Cora for actual task/rework/acceptance evidence. Do not sign for Cora or assume attendance proves satisfactory scope.

**New C17-W3-RECHECK**, Cora March 2 12:00, confirms actual correction and records the failed 12:00 March 1 target separately. **SE-C17-W3-02**, same owner/time, references all nineteen daily records and accepts the full monthly outcome. No automatic credit/penalty is authorized. **C17-W3-DATE**, Finance March 2 13:00, specifically confirms that the content/price invoice remained valid undisputed from March 1 14:00 while eligibility was held for acceptance; planned due remains March 31. This explicit case fact prevents an invented automatic reset to April 1.

**C17-W3-REV**, Iris March 2 13:15, confirms acceptance-evidence hold resolution; normal payment approval/execution still separate. Retain the missed recheck target, actual correction and operational follow up with Cora. The matching/acceptance gap can close on evidence, while the performance history stays inspectable. No later months or realized benefit is established.

## 9. Vendor automation is context, not an exception bypass

The official course's unit 5 contains planning, automatic order generation and evaluated receipt settlement. **Material requirements planning (MRP)** can generate procurement proposals from defined master/source data ([R8-S14: SAP Learning, Running Material Requirements Planning (MRP)](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/running-material-requirements-planning-mrp-_f783f387-ba5f-4af3-bdec-0704927250b3)); R8 only recognizes the document origin and trace. It does not teach advanced planning configuration or imply Northstar has operated a planning run. Automatic PO conversion has configured master/source prerequisites ([R8-S15: SAP Learning, Generating Purchase Orders Automatically](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/generating-purchase-orders-automatically_da80a1c6-2724-496a-9477-2f3c69a19c82)); neither a generated document nor an enabled indicator supplies Northstar commitment authority.

**Evaluated receipt settlement (ERS)** is a separately agreed/configured supplier process deriving settlement from order/receipt data ([R8-S09: SAP Learning, Creating Invoices Automatically](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-invoices-automatically_d38c7af5-705f-4734-939a-3518138d2a8a)). Northstar's cases use ordinary supplier invoices and matching; they do not adopt ERS to avoid a missing acceptance or wrong price. A different workflow still depends on accurate quantities, terms, tax, agreements and controls. No vendor demo, training access or actual system execution is claimed.

## Recap, glossary and next use

**Discrepancy:** observed difference or missing required evidence. **Expedite:** factual time-critical follow up with owners and constraints. **Credit note:** supplier correction reducing the stated liability; preserve its sign and original reference. **Reconciliation:** explained quantities and signed balances across events. **Closure condition:** evidence and authorized decision needed for the specific issue. **ERS:** evaluated receipt settlement, a distinct agreed/configured vendor process. Your C17 records must retain original facts, a proportionate hold, actual corrections, checked balance and separate remaining gates. C18 uses the method for duplicates, returns/credits and bank changes. Sources above were read November 13, 2026; exact Northstar prices, dates and decisions are simulations, not universal legal/payment rules.

## Optional functional transaction workbook

Use the [[Sources/01_Shared/Templates/R8_Transaction_Learner.xlsx|R8 learner workbook]] within the existing guided/independent allocation if useful; the complete written route remains available. `Transaction review`!B9:J13 holds typed numeric/currency inputs for C17-I1/I2/I3 and C18-IRET/IDUP; K9:O13 calculates invoice/expected/post-credit gross, residual and initial invoice-versus-accepted gap. B20:K20 holds duplicate evidence inputs; L20:N20 compares document total, declared unique liability and candidate extra exposure. L23:M23 normalizes separate search keys and O23 warns of a collision only; it never confirms a duplicate. B30:I31 records human bank-control evidence, with no automatic payment formula. B42:D46 records actual later Finance date basis; E42:E46 adds30calendar days, while F42:H46 preserves evidence/remaining controls. `Frozen sources` keeps the supplied baseline/raw initial references separate.

Blank typed learner inputs are intentional. Initial quantity gaps remain distinct from later correction evidence. No formula verifies an account, supplies missing acceptance, releases a hold or approves/executes payment. Use only the stage actually opened; matching [[Sources/Part_C_Learning_Library/03_R8/C18_Duplicates_Credits_and_Bank_Changes/90_Solutions/R8_Transaction_Model.xlsx|model workbook]] belongs to saved-attempt feedback.


## Short references

- R8-S05 — SAP Learning, [Entering an Invoice for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/entering-an-invoice-for-stock-material_c5215178-39f9-4023-8c54-2a8976f9566a). Accessed 2026-11-13.
- R8-S07 — SAP Learning, [Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c). Accessed 2026-11-13.
- R8-S09 — SAP Learning, [Creating Invoices Automatically](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-invoices-automatically_d38c7af5-705f-4734-939a-3518138d2a8a). Accessed 2026-11-13.
- R8-S14 — SAP Learning, [Running Material Requirements Planning (MRP)](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/running-material-requirements-planning-mrp-_f783f387-ba5f-4af3-bdec-0704927250b3). Accessed 2026-11-13.
