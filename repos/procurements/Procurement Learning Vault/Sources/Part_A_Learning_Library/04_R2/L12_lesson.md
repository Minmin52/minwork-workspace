# L12 - Write measurable computer requirements

Version 1.0 | R2: Needs, stakeholders and acceptance | Prerequisite: L11 | Core time: 300 minutes

**SIMULATED:** NG-27 specifications below are teaching drafts, not market standards, orders or approvals. Use [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|NG-27 discovery/NG-D01]], your L11 need, and [[Sources/Part_A_Learning_Library/07_templates/template_library.md|T08/T09]]. Keep [[Sources/Part_A_Learning_Library/04_R2/L12_solutions.md|solutions]] closed until feedback. Do not import FA-G01's commercial terms into this new requirement.

## Objectives and time

You will distinguish an intended function from a technical characteristic; justify and classify essential requirements and preferences; define a verification method; prepare a source-linked goods specification; and handle a proposed technical substitution within authority. These support requirements that another person can price and inspect without guessing.

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | Functional/technical requirements, classification and evidence |
| Analyze | 60 | Retrieval 15; opening 20; worked specification reasoning 25 |
| Produce/practice | 120 | Guided improvement 45; independent specification 55; substitution exception 20 |
| Feedback | 30 | Compare coverage, reasoning and evidence definitions |
| Revise/explain | 30 | Repair draft and explain one requirement |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

State NG-27's purpose, quantity, use date and budget basis without the case. Who supplies displays, validates configuration and confirms funding? Check: 20 functioning annex seats, January 11 at 09:00, USD 14,500 net delivered; Northstar supplies displays, Ben validates technical matters, Finance confirms funding. Explain why “silver” and “compatible with the teaching workflow” belong in different priority classes.

## Opening problem - 20 minutes

A supplier can answer “20 fast silver PCs” with almost any silver computer. A reviewer cannot test “fast” without a defined task or measurement. Another draft says “16 GB RAM,” but omits the operating-system license and display interface. A machine may meet that single characteristic and still fail the lesson application. Improving the requirement means connecting the business task, technical constraints and evidence of success.

Weak: “Must be the fastest brand.” Improved: “All 20 units must complete Ben's supplied teaching workflow without an application error and connect to the managed network; Ben validates the proposed configuration and records results per serial.” The improved statement describes a checkable outcome. It does not claim a benchmark time, a preferred brand or a completed test.

Requirements and preferences should be distinguished in the specification. [R2S01: CIPS, *CIPS Procurement and Supply Cycle*, documentation step](https://1prd-dxp.cips.org/intelligence-hub/procurement/procurement-supply-cycle).

## Function, technical detail and acceptance

A **functional requirement** says what the equipment must enable. A **technical requirement** specifies a relevant characteristic, interface or constraint. **Acceptance** asks what evidence shows the delivered equipment meets the requirement. These concepts connect but are not interchangeable. Terminology overlaps across disciplines; use these definitions consistently in this library. CIPS describes technical specifications and acceptance; Scottish digital guidance distinguishes functions from performance expectations. [R2S08: CIPS, *Glossary of Terms*](https://1prd-dxp.cips.org/intelligence-hub/glossary-of-terms) [R2S10: Scottish Government, *Buying and procurement*](https://servicemanual.gov.scot/getting-started-with-procurement).

For NG-27, the function is participation in office/browser teaching using the approved workflow. Ben proposes 16 GB random-access memory (RAM) and 512 GB of storage on a solid-state drive (SSD). Those are fictional draft thresholds, not independently verified universal minima. A configuration record can verify installed RAM/storage; it cannot prove the application works. The teaching script can test the defined function; it cannot prove that every hidden security, license or long-term reliability requirement has been met. Use both appropriate checks and technical-owner validation.

Avoid specifying a solution detail merely because it sounds professional. An unsupported high-end processor or gaming requirement could raise cost without serving the stated workload. Conversely, omitting a necessary network interface can prevent use. Ask Ben to explain each proposed constraint's reason, source and method of checking it. Request market feasibility confirmation later; a draft is not proof that a supplier can meet the budget and date.

## Mandatory conditions and preferences

A **mandatory requirement** is a stated essential condition for the intended decision. A **preference** is desirable but may yield to essentials. An unresolved question is neither a confirmed must-have nor a satisfied preference. Use mandatory conditions carefully and make them testable. [R2S05: New Zealand Government Procurement, *Decide your evaluation criteria*](https://www.procurement.govt.nz/guides/guide-to-procurement/plan-your-procurement/decide-your-evaluation-criteria/). Its terminology includes process-specific preconditions; Northstar's working labels are defined here, not asserted as universal legal categories.

Quantity, functioning compatibility and readiness are essential case needs. Silver and compact footprint where compatible are preferences. A low price or silver finish cannot offset failed compatibility. A technical threshold can be marked “mandatory draft, Ben to validate”; that status means it is proposed for review, not already approved. If validation finds the threshold unnecessary or infeasible, revise through the owner with evidence and preserve the earlier version. Do not secretly downgrade it during comparison.

Budget is a decision constraint: an unsupported amount above the ceiling returns for review. It is not a technical test of a computer. Neither USD 14,500 budget nor a satisfactory specification authorizes a new purchase. Keep cost, funding, technical validation and approval statuses separate.

## Build the specification - worked reasoning 25 minutes

Give every requirement an ID. State the need/reason, detail, class, quantity/date, verification and owner. Link its eventual acceptance row to the same ID. “Compliant” without method or evidence leaves the reviewer guessing. Clear requirements should be traceable and verifiable. [R2S02: New Zealand Government Procurement, *Documenting your requirements*](https://www.procurement.govt.nz/guides/guide-to-procurement/plan-your-procurement/documenting-your-requirements/).

| Draft requirement | Why it matters | Evidence and status |
|---|---|---|
| NG-F01: all 20 complete the supplied teaching workflow without error and join the managed network | Twenty cartons do not create twenty working seats | Ben's per-serial test record; test definition, not actual pass evidence |
| NG-T01: proposed minimum 16 GB RAM and 512 GB SSD | Ben's proposed workload support | Recorded configuration plus functional test; validate threshold |
| NG-T02: managed-image-compatible licensed operating system, wired network and 1080p display support | Required interfaces/license support use | Ben checks compatibility, connection and license evidence; no unprovided license terms invented |
| NG-A01: keyboard and mouse with every computer | Accessories affect a complete teaching seat | Count 20 computers/20 keyboards/20 mice; record exceptions |
| NG-DEL01: complete delivery January 6, 2027 at 08:00 to annex reception | Enables two testing/deployment days plus three contingency days | Timestamped delivery/serial record; supplier/staffing validation still required |
| NG-P01: silver and compact where compatible | Requester's appearance preference | Offer description; never overrides an essential condition |

Quantity check: `20 seats × 1 computer/seat = 20 EACH`; required accessory sets are also 20. Under NG-D01, 20 existing displays are buyer-provided, not supplier deliverables. No actual supplier unit price exists for NG-27; do not reuse Q-A or the R1 framework price as a new quotation.

Scope notes prevent gaps: supplier supplies computers, keyboards/mice and the specified compatible license; Northstar supplies existing displays and IT deployment. Ben must confirm interface/adapters before release. Do not invent warranty duration, support response or a seconds benchmark. Put any required warranty/support question in the clarification log with its owner and decision impact. Proposed waste/packaging or device-data conditions also need specialist validation and a way to verify the claim; a vague “eco-friendly” label is insufficient evidence.

## Repeatable specification workflow

| Role/step | Input and action | Output and check |
|---|---|---|
| Assistant/Ava | Read validated need and priorities | Correct quantity, site, date and version |
| Ben | Explain function and proposed technical constraints | Reason/source for each technical detail; unresolved thresholds marked |
| Assistant | Write one clear requirement per row; classify it | ID, units, mandatory/preference/open status; no combined hidden obligations |
| Ben/acceptance owner | Define check, coverage and evidence | A tester could decide pass/fail without inventing a benchmark |
| Finance/Dana | Review budget, delivery assumptions and route | Open cash/cost/authority status remains visible |
| Requester/technical reviewer | Review contradictions and authorize draft changes as applicable | Versioned specification ready for next review, not an issued PO |

## Guided improvement - 45 minutes

Role: assistant preparing Ben's review. Inputs: NG-27 replies and the six-row example. Output: `L12_requirement_repairs_v0.1.md`. Constraint: classify proposed technical details honestly; no fabricated approval.

Repair these weak rows, gradually using fewer prompts:

1. “Fast computers”: use the supplied teaching function, quantity and result.
2. “Lots of memory”: use Ben's proposed value, reason, validation owner and check.
3. “Everything included”: define supplier accessories/license and Northstar's displays/deployment boundary.
4. “Deliver before we start”: use delivery and readiness milestones with times; state dependencies.
5. “Silver is mandatory; another color fails”: classify the real preference and explain why compatibility takes priority.

For every repair include requirement ID, source and evidence method. Then write two clarification questions on interfaces/adapters and unprovided warranty/support expectations. Success: no vague adjective remains as the only pass criterion, and no source gap becomes a claimed agreement.

## Independent workplace specification - 55 minutes

Situation: Dana needs a complete NG-27 draft for stakeholder review. Inputs: case brief, your L11 need, T08/T09. Role: assistant, no selection or commitment authority. Prepare a controlled specification containing need/site/quantity/date/budget basis, the six requirement IDs, supplier/buyer scope, classification, verification and validation owner. Add a compact evidence plan for three essential rows and an open-question/risk log. Include one proportionate packaging/waste or device-data question for specialist review. Do not mandate an unsupported brand, invent supplier capacity, add new monitors or treat the draft as a release authorization. Suggested split: specification 30 minutes, evidence/log 15, review email 10. Success: another reviewer can identify what all 20 units must do, what is supplied, when they are needed and how the result would be checked.

## Exception - 20 minutes

Supplemental simulated offer L12-EX: “We can supply 8 GB instead of proposed 16 GB RAM at a lower price. One demonstration computer opened the course page. Confirm the substitution today.” No validated revised workload evidence or new approval is supplied. Write a change/decision entry and reply. Distinguish a proposed threshold that Ben may reconsider from a supplier's authority to waive it. One successful page opening is not the complete test of all 20 units. Continue independent review work, but hold any dependent acceptance or commitment until the owner resolves the proposed change.

## Mistakes, scoring and revision

| Mistake and cause | Detect and repair |
|---|---|
| Technical number mistaken for business outcome | Ask which function it supports and require the functional check |
| Every preference called mandatory | Identify reason and cost/competition consequence; obtain owner priority |
| “Pass” recorded before delivery/testing | Separate criterion definition from actual observed result |
| Old warranty or price copied | Check new-cycle source; label unprovided terms as questions |
| Supplier demonstration accepted for every unit | State test coverage and retain per-unit evidence |

Submit repairs, specification/evidence plan, log/email, exception and revision. Internal 20 points: functional clarity 5; technical/scope accuracy 5; mandatory/preference reasoning 4; acceptance traceability 4; authority/version control 2. Target 16/20 with material errors corrected; not G1 scoring.

During feedback, identify one criterion whose wording could produce two interpretations. Revise it with the source/owner and save v0.2. Explain for two minutes: “Why do RAM, a functional test and acceptance evidence answer different questions?” A transcript is acceptable. Check reason, method, coverage, validation and limit.

## Recap and glossary

Write the intended function first, justify technical detail, classify priority and define evidence before claiming compliance. An unresolved specialist question should remain visible.

**Specification:** documented required characteristics/outcomes. **Functional:** what must be enabled. **Technical:** justified attribute/interface/constraint. **RAM:** working memory. **SSD:** solid-state drive. **Acceptance criterion:** stated condition used to judge a delivery. **Coverage:** units or scope checked. **Validation:** checking that the proposed requirement is appropriate and feasible. **Verification:** checking evidence against the stated requirement.

Next: [[Sources/Part_A_Learning_Library/04_R2/L13_lesson.md|L13]] applies similar discipline to a service SOW. References: R2S01/R2S02/R2S05/R2S08/R2S10 linked above; metadata and limits in the [[Sources/Part_A_Learning_Library/09_quality/research_r2.md|R2 source register]].
