# C15 practice — prove the process and the record meaning

Version 1.0 | SIMULATED | Save all attempts before solutions | 300 minutes total

## C15-R — opening retrieval, 15 minutes

In five minutes sketch L07–L10's old framework chain from memory. In five explain how R7's new contract/approval/PO records differ. In five identify what a PO, arrival slip, saved service entry and invoice each fail to prove. Check the exact source afterward and preserve corrections in `Learner_Work/C15/C15_Retrieval_v1.md`. Do not infer a real learner pass.

## C15-E — official learning or written equivalent, 89 minutes

Use [R8-S01: SAP Learning, Business Processes in SAP S/4HANA Sourcing and Procurement](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement), units 1 and 2 only, nominal 10 + 79 minutes. Public lesson text is readable; interactive access may require an account or training environment. Read the relevant explanations and record which media were actually available. Do not copy vendor exercises, credentials or screenshots into Northstar records. If any required media/system task is unavailable, use the complete written sequence below within the same allocation. The routes are alternatives, not two required activities.

**Written equivalent, original Northstar exercise:**

1. **Process orientation, 10 minutes:** use the lesson's chain and C15-INPUT-01 to map request, authorization, order, arrival/acceptance, invoice and Finance. Label three decision gates and two exception branches.
2. **Master and order preparation, 38 minutes:** spend 12 checking C-MASTER-G01 and C-ITEM-NG01 against the released goods scope, 14 constructing a field-level PO input record (identity, quantity/unit, complete price/currency, date, acceptance, cost purpose and authority references), and 12 explaining which values may be defaults but still need a source. Do not issue another PO; this is a learning reconstruction of the same requirement.
3. **Receipt illustration, 21 minutes:** take a teaching arrival claim for 20 units, with 18 fully tested and two tests not yet recorded. Show physical, accepted and not-yet-accepted quantities without inventing results; explain who may complete acceptance and what an AP reviewer can rely on at that time.
4. **Invoice/Finance illustration, 20 minutes:** calculate a twenty-kit invoice at EUR 525 plus the 10% teaching tax, then explain why correct arithmetic alone cannot release it when two acceptance records are absent. Name the separate payment approval/execution roles and preserve the hold/required evidence.

Save C15-ERP-EVIDENCE-01 at `Learner_Work/C15/C15_ERP_Evidence_v1.md`: route, minutes, exact source/units, activity records, evidence mode, what you did, what you did not establish, and unresolved questions. An official course completion is not required or claimed by this library.

## Concepts and worked example, 60 minutes

Use 35 minutes for the explanatory text and 25 for WEX-C15. Reproduce the unit calculation, improved control and version-preserving workflow, then reset the illustration. These minutes are separate from the 89-minute process route and are not additional reading time.

## C15-G — guided process and supplier review, 25 minutes

Situation: Dana needs a reliable import/release checklist. You are the analyst with no master-release authority. Use the [[Sources/01_Shared/Case_Master/R8_Master_and_Contact_Records_v1.0.md|master/contact packet]], R7 state, and [[Sources/Part_C_Learning_Library/03_R8/C15_Process_and_Master_Data/03_Inputs/C15_Import_and_Access_Requests_v1.0.md|C15-INPUT-01]]. In ten minutes map the goods PR/contract/POstages and identify three fields whose meaning matters. In ten map the service period/acceptance/invoice relationship. In five improve the weak shared-account request. Save C15-PROCESS-01 draft in `Learner_Work/C15/C15_Process_v1.md`.

## C15-I — independent import and access review, 55 minutes

Use [[Sources/Part_C_Learning_Library/03_R8/C15_Process_and_Master_Data/03_Inputs/C15_Draft_Import_v1.0.csv|three raw draft rows]], not a completed answer. Spend 15 minutes comparing identity/unit/currency/contact fields with the canonical source; 15 preparing an issue table with exact affected field, source, effect, owner and hold; 15 producing a two-case process map and role/access matrix; and ten writing a concise local correction request and C16 handover. Use the [[Sources/Part_C_Learning_Library/03_R8/C15_Process_and_Master_Data/04_Templates/C15_Process_and_Master_Review_Blank.md|blank record]] and original A T03 fields.

Submit C15-MASTER-REVIEW-01 and C15-ACCESS-01 as `Learner_Work/C15/C15_Master_Review_v1.csv` and `C15_Access_v1.md`, with C15-HANDOVER-01. Preserve raw rows unchanged. You may propose correction, but must distinguish a verified starting master from your unapproved new draft and explain the duplicate-entity risk without deleting a row. No actual account or bank detail is required.

## C15-D — emergency rights, 20 minutes

After saving C15-I, read event E15 in the input. Use ten minutes to identify incompatible actions, affected records and facts versus assumptions; ten to draft C15-DEC-01 with immediate protection, owner, required authorization/evidence and closure condition. The bank-change request is not itself proof of fraud. Hold an unsupported action rather than invent a delegation, shared pass word or call.

## C15-O — explanation, 10 minutes

Explain for five minutes why a clean software status cannot replace acceptance or authority, then answer for five: Why does EACH versus PACK5 matter? Why cannot CONTACT-CP01 verify Cobalt? What did you actually do in an ERP? A solo learner saves a memo or equivalent transcript. Cite actual evidence, not an imagined screen.

## C15-F — feedback/revision and recap, 26 minutes

Save v1 before [[Sources/Part_C_Learning_Library/03_R8/C15_Process_and_Master_Data/90_Solutions/Worked_Solutions.md|solutions]]. Spend ten minutes comparing arithmetic and field/role issues, ten correcting a consequential error in v2, and six indexing exact outputs/versions for C16. Record optional further remediation separately. Success requires both case chains, correct identity/unit/currency meaning, a defensible hold/approval route and truthful evidence mode. A model is not your assessed result.
