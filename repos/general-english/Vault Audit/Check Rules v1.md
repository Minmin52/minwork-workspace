# English Knowledge Vault — Check Rules v1

**8 December 2026 (ICT) · For teacher approval**

This protocol governs the health check of the vault, the Obligation and Advice pilot and the vault-wide reorganization. Approval of v1 starts the pilot. Approval of the pilot and its evidence starts vault-wide migration. Record the approved version, approval date and evidence in the audit register. If an acceptance rule changes, obtain approval for the new version and rerun the affected checks.

## 1. Freeze the scope and prove coverage

Create a dated inventory before assigning verdicts. For the pilot, freeze the pilot slice and its dependencies. Before the full pass, freeze the full population. Enumerate the vault, the six course months, instructor and assessment materials, the reference library, the course source registry, English General Project Sources and the teacher's supplied attachments. Inventory each source surface separately, then cross-reference mirrors, formats and versions. Record where each source was found and whether it could be opened.

| Inventory unit | Required record |
| --- | --- |
| File or native document | Stable ID, source surface, path or URL, revision or edition, content hash where bytes are available, audience, review state and disposition |
| Page, ordered section or asset | Parent ID and locator. For PDFs, use the 1-based PDF page and the printed page label where present. For a scan of a spread, record both printed labels. For an unlabeled page, record that it is unlabeled. |
| Note, example, exercise, key or task | File ID, section or item number, exact form or claim where applicable, course month, lesson ID and form version. Link each substantive occurrence to its claim, exercise finding or teaching relationship. |
| Link or graphical reference | File and location, written destination, resolved destination and expected behavior. Include Markdown headings and block IDs, embeds, Canvas nodes, Base filters and website routes. Keep restricted routes in teacher records. |

A substantive claim can change what a learner believes or does. Count rules, meanings, exceptions, usage and register guidance, pronunciation, examples that imply a rule, and directions or keys that imply a correct response. Give each distinct assertion an ID. Map every occurrence, including repeated examples and materially different wording. Check claims in tables, diagrams, keys and scripts as well as running text. Give navigation, administrative rows, intentionally blank pages and pages with no substantive claims a recorded review outcome. Keep the underlying inventory row even when it maps to zero claims.

Record a disposition for every unit, such as retained, corrected, moved, merged, duplicate or excluded, with a reason and a surviving destination where applicable. Map duplicate and superseded editions to their reviewed counterpart and identify any differences. Keep inaccessible material in the denominator and record its blocker. A legitimate exclusion needs a recorded scope reason confirmed by the reviewer.

Reconcile expected units with reviewed units using their IDs. Derive expected files from independent source listings and expected pages from the original documents before tallying review records. Read the books and roadmaps page by page. Inspect scans, diagrams, tables and visual page order from a render. For each JPG, record the original edition and page or the blocking mismatch. For listening, log asset or script availability separately from successful playback. For playback, record the source and segment, environment, observed outcome, and duration where measured. A finding that depends on audio stays unverified until the relevant playback is checked.

Reconcile the plan's 297 vault Markdown notes with the contents index's 283 using named rows and documented reasons. Apply the same reconciliation to the 3,472 written Graphify edges, six Canvases, three Bases, the 13 Project Sources PDFs with 1,332 pages and the 294 JPGs reported in planning. These figures are reference points for the new inventory. Log drift with its cause or keep the discrepancy open.

**Coverage passes** when every frozen item has a disposition, every expected unit is accounted for, and every substantive occurrence leads to a review row. Unreconciled omissions or unavailable required evidence keep the full verification open.

## 2. Check language claims against original sources

Write the claim as one testable sentence with its limits, such as level, register, dialect, meaning and construction. Check the exact claim and examples against at least two independently authored authorities. For each authority, reopen the original publisher, edition or archived source and identify the author, underlying work, version, locator and short passage or faithful paraphrase. Explain how each passage supports or contradicts the claim, including the context of examples. Use a short extract when necessary and keep commercial material in its source.

Assign a common work ID to mirrors, reprints, translations and excerpts of the same underlying work for that claim. A second URL, export, summary, or work drawing its point from the first authority supplies provenance but adds zero independent support. Record how independence was established. Keep credible conflicting evidence and qualify a revised claim only where the passages support the qualification. Review the revised wording and all affected occurrences.

**A language claim passes** when two independent sources support the exact, scoped claim and both locators reopen. A directly refuted claim is `Contradicted`. An unresolved conflict, missing support, unresolved independence or ambiguity prevents a `Verified` verdict.

## 3. Check teaching relationships against the actual lesson

Record one row per concept or form, lesson ID and relationship. Capture the edition and exact student task or explanation, related teacher key or planning locator when relevant, and what the material actually requires. A roadmap, note, filename, model answer or Graphify edge can point reviewers to the evidence. Give each relationship its own proof.

| Relationship | Evidence that earns a pass |
| --- | --- |
| Taught in | The lesson explicitly explains or models the target form or use as something the learner is expected to learn. Pin the explanation or teaching prompt. |
| Practised in | An actual learner task elicits use of or discrimination between the specified forms or meanings. Pin the prompt and the key or accepted responses when supplied. Record whether the target is required or an accepted option. A form that appears only in an input text or model response leaves this relationship unverified. |
| Reviewed in | The lesson deliberately retrieves or revisits a previously taught target. Pin the earlier teaching and the review instruction or item that calls it back. |
| Assessed in | An identified scored item in the matching Student Version and Teacher Key or rubric checks the specified form or meaning. Pin the form ID, version, item and credited response or criterion. Unscored practice, optional wording in a model and general task marks provide insufficient proof that the specific target is scored. |

For the pilot, check `should`, `have to`, `don't have to` and `mustn't` separately. Trace the grammar note to the actual Lesson 18 student source, matching teacher key and relevant practice. Record what is required, permitted, present only in input or absent within the reviewed materials. Findings about course design describe the opportunity to learn or demonstrate a skill. Learner attainment requires actual learner work.

**A teaching relationship passes** when the evidence matches the exact form, scope, lesson and relationship. Keep unsupported proposals in the review register. Only independently verified relationships enter the teaching graph.

## 4. Obtain an independent review

Give a separate reviewer the frozen scope and original sources. Have the reviewer enumerate the expected units and check for omissions, reopen the evidence for every claim and relationship, and record a verdict and reason before comparing judgments with the first reviewer. Record the reviewer, date, source revision and exact locator for each result. A second pass by the first reviewer remains a self-check.

| Verdict | When to use it |
| --- | --- |
| Verified | The complete evidence meets the approved rule. The independent verdict agrees. |
| Contradicted | The original evidence directly refutes the assertion or establishes an incompatible relationship, such as a clearly unscored task cited as scored. Keep the finding and its evidence. |
| Unverified | Required evidence or independent review is missing, the relevant sources are ambiguous or inaccessible, or the reviewers disagree. Keep both judgments and the reason until the issue is resolved and rerun. |

Report coverage and verification separately. Show expected and reviewed item counts by kind and scope, with omissions and exclusions identified. Show counts of claims and teaching relationships separately as Verified, Contradicted and Unverified. Include reviewed-page and independent-review totals. A recorded row, a resolved link and a verified substantive claim represent different checks.

## 5. Check the staged route and each migration batch

For the pilot, present the before-and-after Obsidian route, claim and relationship verdicts, independent review, failed-test evidence and rollback mapping. Reopen the staged route in Obsidian Desktop and click through both directions. Confirm the backlink points to the intended note and the heading or embed renders where linked. Log the app and result. Leave the route pending if live Obsidian cannot be checked.

Before each approved batch, save a recoverable snapshot with its hashes and an old-to-new path map. Record each move, merge or correction with the rollback source. Apply the batch in staging. Resolve incoming links and scan for ambiguous paths, broken headings and blocks, missing embeds, and references to moved notes. Reopen changed routes in Obsidian, validate Canvas links and Base filter results against expected items, and open the affected course website routes as their intended audience. Compare access and form versions with the baseline. Recheck a restore from the snapshot against the pre-change paths and hashes of the affected items.

The delivered home page opens Concepts as its primary exploration route, with Grammar, Vocabulary, Pronunciation and Skills in one Concepts folder. The six-month lesson route remains available. Keep the written Graphify graph and a separately selectable verified teaching view. Compare them against their source inventories. From each verified relationship, open its evidence at the recorded locator with the appropriate audience. Keep draft relationships in the review register.

Correct verified vault errors and fill documented teaching gaps after pilot approval. Link each change to its finding. Put course-pack errors into teacher errata with the original edition or form ID, exact item, evidence, impact and proposed correction. Preserve the published editions. Reopen the delivered vault, both graph views, coverage report, evidence register and errata. Confirm teacher-only access for restricted files and routes with actual permission evidence. Rerun the approved checks against the delivered copy. A confirmed error can close with a traceable erratum. Missing required evidence, failed checks or unresolved reviewer disagreement prevent a fully verified verdict.

## 6. Repeat the acceptance checks

Run the procedure from this folder with Python 3.10 or later.

```powershell
python -X utf8 .\verify_check_rules.py
```

The checker opens synthetic source files in a disposable copy for each case. Use [Example Evidence.json](Example%20Evidence.json) to trace claim `C-001`, its occurrence, the two cited passages and the scored item for relationship `R-001`. The example has a fictitious reviewer entry that illustrates the required fields. For a human rerun, add `--show-evidence` to print the original passages, targets and manifest differences for the six cases. Compare them with the rules and record your observations. The checker uses the simple sentences of this example. Live source interpretation and independent review require people to reopen the originals.

| Case | Expected outcome |
| --- | --- |
| Valid example | Reopen the heading, find all pages, confirm two independent authorities and match the prompt to the one-point key. Pass all checks. |
| Broken heading | The destination file exists and its named heading is missing. Reject the link. |
| Omitted page | The original has two pages and the submitted page list omits page 2. Reject coverage. |
| Duplicate authority | Two citations point to differently named copies of one work. Count one authority and reject the claim. |
| Contradictory citation | One original passage supplies a different plural for the same noun. Record a contradiction and reject the claim. |
| False assessment label | The learner is still asked for the target form, but the matching key assigns zero marks. Reject the assessed relationship. |

For the pilot and each subsequent batch, retain the command or manual procedure, input revision and paths, expected and actual results, failure IDs and evidence. Use a positive control alongside each negative case. Repeat the checks after corrections and after delivery. The six disposable cases exercise how the rules can fail. Apply the same decisions to real content with native navigation, actual page inspection, source identity review and independent judgment.

[Check Rules v1 test results](Check%20Rules%20v1%20Test%20Results.md)

## Evidence record fields

Use separate, linked rows for inventory items, occurrences, claims, citations, relationships, independent verdicts, route checks and errata. Each record carries a stable ID and the frozen scope or batch ID. Reuse IDs when a path moves. Preserve earlier findings and link each corrected record to its rerun.

- **Example claim C-001**. The plural of `box` is `boxes`. Occurrence is line 3 of `Box plurals.md`. Fictional Reference A, PDF-equivalent page 1, states the word pair. Independently authored Fictional Reference B, page 1, gives the same pair. A mirror of Reference A retains its inventory row and counts under A's work ID.
- **Example relationship R-001**. The fictional FX-01 v1 student paper asks for the plural of `box` in Q1 and shows one point. Its matching Q1 key credits `boxes` for one point. The example review records the original prompt, key, matched version, verdict and reason.

Project references. [Workspace instructions](../AGENTS.md) · [Master Instruction](../Courses/Resources/MasterIELTS_AIWorkflow_FullInstruction.md) · [Course source registry](../Courses/Resources/EnglishGeneral_SourceRegistry.md) · [Vault home](../English%20Knowledge%20Vault/Start%20Here.md)
