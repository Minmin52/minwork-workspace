# T08 — Completed request selection, RFx crosswalk, and response example

Version 1.0 | SIMULATED model | Reviewed against the final R5 case; not an actual invitation or commitment

Read the [[Sources/Part_B_Learning_Library/08_templates/T08_rfx_and_response.md|blank tool]] and attempt your draft first. This example demonstrates the completed control record; the linked RFx files contain the full editable issued requirement, terms, process and response schedules.

## A. Decision and gate record

**Prepared by Dana, December 8, 2026, 10:00, case local UTC+07:00.** NG-27 buys 20 complete computers for January 11, 2027, 09:00 readiness, within USD 14,500 net delivered acquisition. NS-27 buys 600-square-meter cleaning for February 1, 2027–January 31, 2028, 250 ordinary visits, within USD 15,000 net. Buyer-provided displays/image deployment and utilities/storage/induction/access stay explicit. Neither ceiling is an award. The original frameworks remain separate.

**Instrument choice.** Use RFQ-NG-27 v1.0 because Q1-TECH and market/stock checks support a defined complete configuration and comparable price/TCO schedule; relevant implementation, delivery and support merits remain disclosed. RFQ does not inherently mean price alone. Use RFP-NS-27 v1.0 because the common outcome is defined while task sequence, quality checks, relief and rework approach need evidenced proposals. Another RFI would repeat resolved feasibility questions. If a new material market gap appears, a targeted inquiry may be justified before release; no rule requires all three requests. See the [GSA purpose definitions](https://www.gsa.gov/small-business/training-and-events/rfis-rfqs-and-rfps), with federal-context limits.

**Predecessor and permission.** SP-NGNS-01 v1.0 was prepared December 7. [[Sources/Part_B_Learning_Library/05_shared/SG1_review_and_closure.md|SG1-CLOSE-01]] closes H01/H02 planning holds at December 8, 08:45, supported by separate provider/stock, feasibility, funding/cash and authority records. R4-HANDOFF-01 at 09:00 permits final preparation. H03 remains open until the actual pack is reviewed. [[Sources/Part_B_Learning_Library/05_shared/R5_release_and_method.md|SG2-REVIEW-01/SG2-DEC-01/RELEASE-01]] record the actual v1.0 files reviewed at 10:30, Jordan's invitation-only freeze at 11:00 and Dana's equal simulated issue at 11:15. No bid or ranking exists at this case gate. The production CSVs later supply bid-exercise inputs; they are not evidence that supplier prices were known at SG2.

## B. Completed pack and evidence crosswalk

| Controlled component | Completed location and use |
|---|---|
| Common instructions, method, timetable, qualification and descriptors | [[Sources/Part_B_Learning_Library/05_shared/R5_release_and_method.md\|R5-METHOD-01 v1.0]], sections 2–7; retain with both packs |
| Goods requirement, acceptance, response and proposed terms | [[Sources/Part_B_Learning_Library/05_shared/RFx_goods_pack.md\|RFQ-NG-27 v1.0]], sections A–E |
| Services SOW, acceptance, response and proposed terms | [[Sources/Part_B_Learning_Library/05_shared/RFx_services_pack.md\|RFP-NS-27 v1.0]], sections A–E |
| Q-01 qualification | Signed entity/authority/changes declaration plus named dossier/IC/Q1–Q3 and SG1 evidence; no points carried into award merit |
| Goods mandatory M-G01–M-G06 | Complete technical/BOM/OS/adapter scope; date/stock; warranty; data; price/payment/validity; acceptance/change/exit. Supplier answers each with exact evidence. |
| Goods weighted merits | G-TCO45, G-QI25, G-DEL15, G-AF15; six 0–5 grade levels for each nonprice criterion are in method section 5. |
| Services mandatory M-S01–M-S06 | Scope/calendar; supplier/buyer resources; acceptance/rework; staff/mobilization; paper/key/data; complete price/payment/validity/terms. |
| Services weighted merits | S-PRICE45, S-MQ25, S-ST20, S-RW10; criteria-specific 0–5 descriptors in method section 5. |
| Cost assumptions | SG2-FX-01: fictional fixed 1.10 USD/EUR dated December 8; SG2-TCO-01 and [[Sources/Part_B_Learning_Library/06_datasets/r5_tco_assumptions.csv\|assumption table]]: three-year goods horizon and separately identified estimates. |
| Process and exceptions | Secure receipt December 15, 12:00; originals retained; common A01 December 11 by 17:00; permitted original-fact clarification by December 16, 12:00; strict published late rule. |

Two concrete requirement-to-question examples: M-G01 asks for signed complete BOM and entitlement/interface evidence because every seat needs the OS/accessories; the buyer checks this before any quality score. G-QI separately asks for serial traceability, mismatch quarantine/retest and buyer handoff, letting the panel compare method merit. M-S03 requires the 08:00/09:00/12:00 acceptance/rework clock; S-RW separately asks for dispatch/rehearsal/backup evidence. A minimum commitment and stronger supporting method have different decision purposes. The alignment reflects [NZ tender-pack guidance](https://www.procurement.govt.nz/guides/guide-to-procurement/plan-your-procurement/putting-your-tender-documents-together/), while these exact case requirements are fictional owner decisions.

## C. Completed commercial-response illustrations

**Goods G-B / Harbor, O-G-B-01 v1.0.** The offered sale unit is PACK of five complete computers, USD 3,350 per pack. For 20: 20÷5=4 packs; 4×3,350+250 fixed delivery=USD 13,650 net. Assumed tax 1,365 gives gross acquisition 15,015. The native source schedule stays USD; there is no second currency conversion. Complete scope includes the licensed compatible OS and necessary adapters, bundled three-year hardware repair/transport and published acceptance. Delivery January 5,08:00 depends on valid separately authorized December 23 order/reconfirmation. Twenty-eight free complete kits is current evidence, not reservation. Default 30 days/no advance is accepted at this same price; the separate 14 day request is unapproved. Do not replace the default silently or infer a financing saving. Full proposal/evidence and source fields are in [[Sources/Part_B_Learning_Library/05_shared/R5_goods_offers.md|goods originals]] and [[Sources/Part_B_Learning_Library/06_datasets/r5_goods_offer_inputs.csv|raw table]].

**Services S-C / Riverbend, O-S-C-01 v1.0.** USD 13 per worker-hour×two workers×two hours×250 visits=USD 13,000, plus the original signed USD 600 annual products/equipment appendix=USD 13,600 complete one-year cap. The 500 elapsed window-hours is not the source billing quantity. Assumed gross cash 14,960 is separate from net comparison. The offer includes staff/supervision/products/equipment, ordinary rework and paper/no-photo/no-geolocation mode. It accepts the readiness/ten-day dependency sequence; January induction slots are proposed and must occur before each person's work. Original signed source scope/cap is essential: without it, the buyer cannot invent a complete price. See [[Sources/Part_B_Learning_Library/05_shared/R5_services_offers.md|services originals]] and [[Sources/Part_B_Learning_Library/06_datasets/r5_services_offer_inputs.csv|raw table]]. Default monthly accepted-service invoicing/no advance applies; neither an annual fixed charge nor mobilization heading authorizes pre-service payment.

The responses also identify authorized signatory roles, validity through January 31, 2027, 17:00, mandatory evidence and departures. Price schedules are offered prices, not verified supplier cost or wage data. Completed supplier forms do not replace the buyer's evidence review.

## D. Completed clarification and version decisions

| Issue | Source and controlled response | Audience and decision |
|---|---|---|
| Common buyer clarification A01 | Explain existing acceptance, scope, clock and pricing basis under the unchanged v1.0 method; issue December 11 by 17:00. | All affected bidders receive common buyer facts simultaneously; no competitor identity or confidential price. No material change is hidden as clarification. |
| G-C OS/adapter ambiguity | Ask which original signed BOM evidence supports the ambiguous price row; CL-G-C-01 confirms G-C-BOM-01 already received with RC-G-C-01. | Restricted authorized panel. Keep pending until the permitted reply; no new license/adapter or price is added. |
| S-C products/equipment ambiguity | CL-S-C-01 confirms original S-C-PRICE-APP-01, including the 600 fixed charge received at close. | Restricted authorized panel. The reply explains existing scope/price, rather than offering a new charge. |
| Lower-priced Harbor revision after close | O-G-B-02 is logged/quarantined/excluded; retain eligible original O-G-B-01. | No documented buyer-system failure exists; supplier internet delay/lower price does not meet the published exception. |

Preserve the actual dated questions, replies and receipt/approval chain in [[Sources/Part_B_Learning_Library/05_shared/R5_correspondence.md|correspondence]]. If an original instead expressly excludes a mandatory item, use the separate confirmed-failure variant; a cheap price does not cure it. If a buyer materially changes scope or criteria, pause the affected exercise, obtain revised approval and provide consistent reissue/time.

## E. Release and learning boundary

This completed control file identifies exact method/pack versions and invitation permission. It creates no real communication, supplier reservation, contract, funding expenditure, acceptance or payment. A material learner alternative needs its own simulated review; it cannot borrow the model's approval. Later evaluation conflicts and CH-01 are reviewed when they arise, rather than backdated into December 8. Continue with [[Sources/Part_B_Learning_Library/08_templates/model/T09_evaluation_and_moderation_example.md|T09]] after attempting your own normalization and evidence decisions.
