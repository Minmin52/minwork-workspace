# C16 practice — reconstruct and defend both chains

Version 1.0 | SIMULATED C16-BASE | Total 300 minutes; do not sum other branch transactions

## C16-E — official units 3–4 or complete written equivalent,145 minutes

Use [R8-S01: SAP Learning, Business Processes in SAP S/4HANA Sourcing and Procurement](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement), nominal 82 minutes on consumption procurement and 63 minutes on self-service requisitions. Record actual access/media/work truthfully. No training-system access or copied vendor exercise is required. If unavailable, complete the original written alternative below using C15 master data and this lesson's source pack. It covers the same process distinctions without pretending to operate SAP.

**Consumption-process illustration,82 minutes:** in 35 minutes map accounting-purpose fields and source/master/default checks for the annex requirement; explain why stock-versus-direct-consumption treatment must be confirmed by Finance rather than inferred from a product code. In 24 minutes trace the physical receipt/acceptance events, identify the exact line and per-serial evidence, and write the consequence of two missing tests in a separate hypothetical snapshot. In 23 minutes reconstruct the invoice data/arithmetic and AP-to-Finance roles; identify a hold when quantity/acceptance evidence is absent. Label hypothetical quantities separately and reset afterward.

**Self-service illustration,63 minutes:** in 36 minutes prepare a learning reconstruction of the existing approved PR, including need, full quantity/period, price/currency, funds/authority references, required date and acceptance owner; draw the stage from saved PR through actual buyer release. Do not create another obligation or claim a UI button issued an order. In 27 minutes compare a requester's confirmation with Nia/Cora's authorized acceptance, then write which evidence can support an invoice. Include a received-but-untested goods example and an attended-but-unaccepted service example.

Save C16-ERP-EVIDENCE-01 under `Learner_Work/C16/`: route, exact units/source, actual minutes and work, evidence mode, process differences, not-established claims and unresolved questions. Do not add this route time again to the independent activity.

## Concepts and examples,65 minutes

Use 35 minutes including five-minute retrieval for the teaching text, then 30 minutes to reproduce both worked chains and date/annual checks. Keep study time separate from simulated event time. A good reproduction includes the reason a total or signature alone is insufficient.

## C16-G — guided line trace,15 minutes

You are Fran's analyst preparing a check, with no payment authority. Use C16-BASE raw files and source pack v1.0. In eight minutes link goods contract/PO v1→v2, line 10, serial evidence and invoice. In seven minutes link service line 10/month and line 20/one-off to February acceptance and invoice. Use the [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/04_Templates/C16_Line_Trace_and_Finance_Annex_Blank.md|trace annex]]. Save two preliminary trace rows with exact IDs/units/currency and one remaining Finance control each.

## C16-I — independent two-case review and Finance handover,40 minutes

Use the complete raw source records, R7 actual approval/contract/PO versions and C15 controlled masters. Spend 10 minutes reconciling PR/authority/release/amendment history;15 minutes preparing both invoice reviews with quantity/price/tax/currency, duplicate-search/payee evidence and source-version links;10 minutes checking due-date basis and annual service allocation; five writing a concise Finance handover and C17 index. Reuse A T04/T05 blank fields plus this lesson's trace annex. No raw input supplies a learner's resolved review status.

Save `C16_Trace_Goods_v1.md`, `C16_Trace_Services_v1.md`, `C16_Amendment_Review_v1.md`, `C16_Invoice_Review_v1.csv`, `C16_Finance_Handover_v1.md` and `C16_Handover_v1.md` under `Learner_Work/C16/`. Distinguish evidenced facts, your check, proposed next action, actual eligibility review and unperformed payment. A missing required fact remains a visible issue with owner/hold; do not fill it from an unrelated framework.

## C16-D — system date overwrite,15 minutes

Open event E16 in the source pack after saving the independent review. In seven minutes compare the proposed new date/support with the released terms and time-to-use; in eight minutes write the immediate control, proper change review, required evidence and closure condition. Do not accept a system date as supplier/buyer agreement or edit the original to fit it.

## C16-O — oral explanation,5 minutes

Explain the difference between PO release, receipt/acceptance, invoice eligibility and payment; why the v2 location amendment does not authorize price/scope changes; and why the first service invoice differs from later months. Use exact line/version evidence. Solo learners save an equivalent memo.

## C16-F — feedback, revision and recap,15 minutes

Save attempt before [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/90_Solutions/Worked_Solutions.md|solutions]]. Use six minutes to compare quantities/amounts/date basis and roles, six to correct a consequential error in v2, and three to index C17's required source/trace records. Additional remediation is contingent outside core time. Success requires both complete line chains, correct calculations/units/versions, explicit acceptance and remaining Finance gates. No actual score, payment or gate pass is supplied.
