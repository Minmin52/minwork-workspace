# T04 - Purchase requisition and purchase order

Version 1.0 | October 25, 2026 | **SIMULATED forms and completed examples** | [[Sources/Part_A_Learning_Library/07_templates/template_library.md|Index]]

A purchase requisition (PR) requests internal permission; a purchase order (PO) communicates the authorized order. The learner prepares drafts and records supplied approvals; writing an approver's name is not obtaining approval. SAP illustrates the distinction in [Define the Purchase Order Lifecycle](https://learning.sap.com/courses/managing-purchase-orders-in-sap-ariba-buying-and-invoicing/define-the-purchase-order-lifecycle); the fields, roles and limits here follow simulated P-01, not software requirements.

Use the common document-control header for both records.

## Blank PR

| Field | Learner entry |
|---|---|
| PR ID; requester; request date | — |
| Business need and site | — |
| Item/service; quantity; unit; period | — |
| Required delivery/use date | — |
| Specification/SOW and acceptance owner/evidence | — |
| Proposed framework/supplier and permitted order route | — |
| Unit price, discount basis, charges, currency | — |
| Net commitment; tax assumption; cash total | — |
| Budget ceiling; funding status; cost owner | — |
| Related commitments and aggregation check | — |
| Required approver; approval reference/date/status | — |
| Missing facts, risks and next action | — |

**Instructions:** ID/requester/date establish origin; need/site explain purpose and location; quantity/unit/period specify what is requested; dates separate receipt from use; spec/acceptance define objective completion; framework/route require actual eligibility checks; price components make the estimate reproducible; net/tax/cash separate comparison and funding; budget/funding are not approval; aggregation includes the full known need; approver/reference must match delegation; unresolved facts identify an owner and stop condition.

## Completed PR-G01

| Field | Completed record |
|---|---|
| Origin | PR-G01; Ava Chen, IT requester; October 30, 2026 |
| Need/site | 20 standard training computers for existing training site under approved FA-G01 |
| Item/quantity | C16; 20 each; 16 GB RAM, 512 GB SSD, managed-image-compatible licensed OS, keyboard/mouse |
| Delivery | November 16, 2026 |
| Acceptance | Ben: quantity/condition and per-unit technical tests; linked test/receipt evidence |
| Framework | FA-G01, Cedar Devices; stated authorized direct call-off after approval; no installation or substitution |
| Calculation | `20 x USD 700 x 0.98 + USD 180 = USD 13,900 net`; tax assumption `10% x 13,900 = 1,390`; cash USD 15,290 |
| Budget/funding | USD 14,500 net ceiling; AP-G01 is budget authorization; separate FUND-G01 dated November 1 confirms the USD 15,290 gross funding plan, subject to invoice eligibility and payment approval; no future additions authorized |
| Aggregation | One known 20-unit requirement; no splitting into four orders |
| Approval | Eli Brooks, AP-G01 dated November 1; net USD 13,900; supplied signed simulated approval |
| Status | Approved request for Dana's release checks; not itself an order |

Annotation: AP-G01 is later than the PR creation date, so preserve the PR's submission history and record approval as a subsequent event. This is a completed training reconstruction, not a claim of signing in Eli's name.

## Blank PO

| Field | Learner entry |
|---|---|
| PO ID/version; buyer; release date/status | — |
| Supplier; delivery/service site; contact reference | — |
| PR, budget approval, funding and framework references | — |
| Line description; quantity; purchase unit; service period | — |
| Price/currency; discount; charges; net; tax; gross | — |
| Required delivery/performance date and confirmation | — |
| Scope exclusions; acceptance reference/owner | — |
| Invoice instructions and agreed payment basis | — |
| Validity, remaining ceiling and approved release-route checks | — |
| Authorized release evidence; revision reason if amended | — |

**Instructions:** PO identity/version distinguishes amendments; supplier/site prevents misdirection; source links prove authorization; line data are the order basis; monetary fields must match approved terms; confirmation records an actual promise, not wishful planning; exclusions prevent hidden scope; invoice/payment cites the agreement; framework checks verify that the call-off fits; release records Dana's action only after authorization. A changed PO needs a controlled revised version and approval where required.

## Completed PO-G01 v1

`Dana Patel | Released November 2, 2026 | Cedar Devices | Existing training site | PR-G01 / AP-G01 / FUND-G01 / FA-G01`

| Line | Description | Qty/UOM | Unit list | Goods discount | Net goods |
|---|---|---:|---:|---:|---:|
| 10 | C16 computers with stated accessories/license; no installation | 20 each | USD 700 | 2% | USD 13,720 |
| 20 | One delivery | 1 order | USD 180 | None | USD 180 |

Net USD 13,900; assumed recoverable tax 10% USD 1,390; cash USD 15,290. Delivery November 16, confirmed as 14 calendar days from release. Ben records goods tests. Invoices identify PO-G01 and the goods delivered; terms are 30 calendar days after receipt of a valid, undisputed invoice, subject to the supplied agreement and Finance's review. FA-G01 is within its stated validity; remaining authorized ceiling USD 13,900 net covers this exact commitment; direct call-off is permitted on its stated conditions. Dana's recorded release follows budget authorization AP-G01 and separate funding confirmation FUND-G01. Neither establishes receipt, invoice eligibility or payment release. No additional scope or legal terms are inferred.

**Service adaptation, completed key fields:** PR-S01 October 27; Cora; FA-S01 ClearPath; AP-S01 October 28 Eli; PO-S01 October 29 Dana; existing site 500 square meters; November 1, 2026-October 31, 2027; 12 monthly units x USD 1,200 = USD 14,400 net; tax USD 1,440; gross USD 15,840. Budget USD 15,000 net. Remaining authorized ceiling USD 14,400 net. FUND-S01 dated October 28 separately confirms the annual USD 15,840 gross funding plan through twelve monthly USD 1,320 payments, subject to accepted service, valid invoice and normal payment approval. Monthly invoices require period/site/PO/acceptance. The whole year requires Eli's approval, even though each monthly invoice is USD 1,200 net.

Before copying, check the controlling [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|policy and framework pack]]. If a genuine exercise fact differs from this example, record the version change instead of silently forcing it to match.
