# SOURCE REGISTRY — English General / IELTS Source System

| Field | Registry Value |
|---|---|
| Student | Not provided |
| Student ID | Not provided |
| Current Level | Unknown — no diagnostic or verified student output uploaded |
| IELTS Target | Unknown — no student overview uploaded |
| Main Learning Context | Not provided |
| Target Skills | Not provided |
| Project Name | English General |
| Date | 20 September 2026 |
| Registry Version | v1 |
| Registry Scope | Master-level source registry; not a student-specific placement record |

## Source Priority Used in This Registry

When sources conflict, future work must use this order:

1. Latest teacher request.
2. Student overview / compact student profile.
3. Diagnostic results / student output / populated error logs.
4. Student-specific roadmap placement.
5. Master IELTS Workflow.
6. IELTS Four-Skill / Grammar / Vocabulary / Summary Roadmaps.
7. IELTS books and task-style references.
8. Previous materials and homework.
9. General IELTS / English teaching knowledge.

This current rule overrides the older priority lists printed inside the Master Workflow. No uploaded file qualifies for Tiers 1–4 because no current teacher task specification, populated student overview, diagnostic evidence, populated student log, or student-specific placement file is included in the 16-file source set.

# SECTION 1. Registry Overview

**Total sources reviewed:** 16: three Markdown operating/reference files, four teacher-created roadmap PDFs, four Collins skill books, four Cambridge IELTS practice-test books, and one Cambridge vocabulary book.

**Source groups found:** Master Workflow, Roadmap, Template/Error Log, Methodology/Other, IELTS Book, and Vocabulary Reference. No populated Student Profile, Diagnostic, Student Output, Previous Material, Test Result, Homework, Progress Report, current official rubric pack, or student-specific roadmap was found.

**Main strengths**

- The Master Workflow defines a coherent production cycle: source check, roadmap placement, Input → Noticing → Guided Practice → Controlled Practice → Semi-Controlled Practice → Task-Based Output → Feedback → SRS.
- The Four-Skill, Grammar, and Vocabulary Roadmaps provide usable stage sequences, stage-gate logic, output evidence, and review cycles.
- The Collins series supplies skill-specific topic maps, question-type progression, exam techniques, and vocabulary/grammar/pronunciation links.
- Cambridge IELTS 1–4 provide authentic historical test-design examples, while Cambridge Vocabulary for IELTS provides topic, collocation, word-family, and test-linked vocabulary coverage.
- The Error Log template is operationally strong and includes priority errors, SRS, grammar automation, pronunciation, receptive-skill patterns, and monthly summaries.

**Main risks and gaps**

- There is no student evidence. The library cannot safely control level, personalization, current priorities, or difficulty decisions.
- The commercial books are old: Cambridge IELTS 1–4 date from the 1996–2005 period; Collins skill books are first editions from 2011; Cambridge Vocabulary for IELTS is from 2008. They remain useful for patterns and pedagogy but must not define current administrative rules, current band conversion, or the latest delivery format.
- Three Collins PDFs and Cambridge Vocabulary for IELTS are image-only. Collins Speaking has OCR; several Cambridge files have irregular text layers, custom encodings, or two-page spreads. Automatic extraction can silently scramble questions, answers, tables, and page order.
- The roadmaps overlap but use different stage systems: Summary 0–5, Four-Skill 0–6, and Grammar/Vocabulary 0–8. A crosswalk is needed before automation.
- The Summary Roadmap includes simplified band ranges and a “15/40” progression criterion that should not be treated as a universal placement or promotion rule.
- The Grammar Roadmap cites *Understanding and Using English Grammar, Fourth Edition*, Grammar Roadmap v1, and student grammar summaries/error logs that are not present in this upload set.

**Readiness judgment:** The system is ready for **semi-automated generic curriculum drafting and original source-informed material production**, provided roadmap stage and task type are supplied. It is **not ready for student-specific semi-automation** until a student overview, diagnostic baseline, current placement, learned-language trackers, and populated evidence logs exist.

# SECTION 2. Source Classification Table

| No. | File Name | Source Group | Source Type | Student-Specific? | Primary Use | Secondary Use | Do Not Use For | Source Priority Tier | Machine Readability | Reliability | Update Frequency | Usage Risk | Action Needed |
|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|
| SR-01 | MasterIELTS_AIWorkflow_FullInstruction.md | Master Workflow | MD | No | Control the operating workflow, material architecture, TBLT sequence, version split, feedback, SRS, QA, and export rules | Supply templates, error codes, file naming, and stage-gate principles | Determining a student’s actual level, mastery, current priorities, or current IELTS administrative rules | 5 | High | High for internal workflow; current teacher rule overrides conflicts | Fixed; revise when policy changes | Medium — its internal priority order and some formatting defaults differ from the current project instruction | **Update** priority order and formatting rules; retain as the main operating manual |
| SR-02 | Student_Error_Log_Template.md | Template | MD / Table | No — blank template | Define how a future student error log must record evidence, priorities, SRS, grammar automation, pronunciation, receptive-skill errors, and monthly review | Standardize feedback and difficulty decisions | Treating blank fields as student evidence; estimating level or band | 5 as template; a populated student copy becomes Tier 3 | High | High as a schema; no evidential value while blank | Fixed as template; student copy after each lesson/test | Medium — filename may cause a blank template to be mistaken for an actual log | **Keep**; create one populated copy per student |
| SR-03 | StructuredThinking_TBLT_Methods.md | Other | MD / Teacher Reference | No | Support beginner A1–A2 scaffolding, cumulative sentence/idea building, and task-based output design | Inform 90-minute lesson balance, confidence-building, and productive-skill practice | Student placement, roadmap stage, IELTS scoring, current test format, or proof that “LinearThinking” alone causes progress | 9 | High | Medium — useful synthesis, but evidence includes secondary/commercial sources and anecdotal claims | Fixed | Medium — beginner scope can be overgeneralized; evidence quality is uneven | **Keep and summarize** in a source card; teacher verify strong causal claims |
| SR-04 | IELTS Vocabulary_Roadmap.pdf | Roadmap | PDF / Tables | No | Control lexical stage sequence from Pre-A1 readiness to Band 8 lexical readiness, including collocations, word families, register, output, and SRS | Guide topic families, vocabulary-to-grammar transfer, and review tasks | Proving that a student knows or has mastered listed vocabulary; selecting difficulty without student evidence | 6 | High | High as an internal curriculum map; teacher verification still needed for placement | Fixed | Medium — its recommended “20–40” sequence conflicts with the Master’s 40–50 default and must be resolved by level/time | **Keep**; reconcile item-count policy and create a stage source card |
| SR-05 | IELTS Sumary_Roadmap.pdf | Roadmap | PDF / Mindmap conversion | No | Provide a concise macro view from Pre-A1 to C1/Band 8 readiness | Give a quick orientation to skills, assessment cycles, and broad exit direction | Fine-grained sequencing, independent placement, exact band prediction, or universal raw-score thresholds | 6 | High | Medium — converted from screenshots; broad bands and progression criteria are simplified | Fixed | High if used alone — Stage 0–5 differs from other roadmaps; “15/40” is too weak and context-dependent as a promotion gate | **Teacher verify and harmonize**; rename “Sumary” to “Summary”; merge into a roadmap crosswalk |
| SR-06 | IELTS 4 Skills_Roadmap.pdf | Roadmap | PDF / Tables | No | Control Listening, Reading, Speaking, and Writing progression, task exposure, integration, stage gates, and output evidence | Guide weekly cycles, task sequencing, IELTS pressure, and difficulty decisions | Diagnosing a learner from labels alone; using raw-score examples as fixed current conversions | 6 | High | High as an internal skill roadmap; current test details require official verification | Fixed | Medium — broad stage mapping needs student evidence; current-format statements may age | **Keep**; create a stage/task source card and map it to the other roadmaps |
| SR-07 | IELTS Grammar_Roadmap_v2.pdf | Roadmap | PDF / Tables | No | Control grammar sequence G0–G8, grammar-in-use stage gates, IELTS transfer, and weekly/SRS review | Supply a broad inventory, receptive/productive transfer, common error targets, and assessment ideas | Inferring grammar learned, usable, or mastered; replacing a student grammar tracker; reproducing unseen reference-book content | 6 | High | High as an internal curriculum map; its cited main grammar book is absent and cannot be independently checked here | Fixed | Medium — extensive coverage can encourage over-teaching; stage claims require diagnostic evidence | **Keep**; add the cited grammar reference or a verified source card; align G-stages with skill/vocabulary stages |
| SR-08 | Collins - Reading For IELTS.pdf | IELTS Book | Image-based PDF | No | Reference Reading question types, strategy progression, topic sequence, and Band 5–5.5 to 6+ teaching patterns | Reference vocabulary-in-context, task explanations, and final practice-test structure | Copying passages/questions/answers; current test policy; student placement or mastery | 7 | Image-based | High as a published 2011 teaching reference; Medium for currentness | Fixed | High — no text layer, copyright risk, old edition | **Convert to searchable OCR**, create a unit/task source card, retain as reference only |
| SR-09 | Collins - Listening For IELTS.pdf | IELTS Book | Image-based PDF | No | Reference Listening question types, unit progression, prediction/paraphrase strategies, and topic sequencing | Reference vocabulary, map/form/note/MCQ design, and transcript-analysis ideas | Copying scripts/items/keys; creating audio from copyrighted scripts; assuming accompanying audio is available; current delivery rules | 7 | Image-based | High as a published 2011 teaching reference; Medium for currentness | Fixed | High — no text layer, no audio files in this project, copyright and extraction risk | **Convert to searchable OCR**, add licensed-audio status, and create a task source card |
| SR-10 | Collins - Writing For IELTS.pdf | IELTS Book | Image-based PDF | No | Reference Academic Writing process, Task 1/2 task families, topic progression, planning, cohesion, proofreading, and model-analysis techniques | Reference vocabulary/grammar functions and scaffold progression | Copying prompts, exercises, answer keys, or model essays; current official band scoring; General Training control | 7 | Image-based | High as a published 2011 teaching reference; Medium for currentness | Fixed | High — no text layer, copyrighted models, older task guidance | **Convert to searchable OCR** and create a unit/function source card |
| SR-11 | Collins - Speaking for IELTS.pdf | IELTS Book | Scanned PDF with OCR text | No | Reference Speaking Parts 1–3 practice, topic progression, response-length control, planning, fluency, pronunciation, and repair strategies | Reference pronunciation themes, sample-answer analysis, and recording/self-evaluation routines | Copying questions/sample answers/scripts; using its 2011 test information or band guidance as current authority | 7 | Medium | High as a published 2011 teaching reference; Medium for currentness | Fixed | Medium–High — OCR errors, copyright, and outdated administrative detail | **Create a clean source card**; manually verify any extracted passage or table before use |
| SR-12 | Cambridge Practice Tests for IELTS 2.pdf | IELTS Book | PDF / two-page spreads / mixed text | No | Reference authentic historical IELTS test architecture, question wording patterns, and answer-key structure | Compare Listening/Reading task mixes and sample-writing commentary | Reusing live test content, copying passages/scripts/items/answers, current scoring conversion, or student-specific placement without secure test conditions | 7 | Medium | High for official historical examples; Low–Medium for currentness; edition metadata incomplete in this copy | Fixed | High — 80 physical pages contain two-page spreads; extraction order is unreliable; front matter is incomplete | **Create source card**, verify edition/completeness, OCR/layout-map key pages, label “legacy format” |
| SR-13 | Cambridge Practice Tests for IELTS 3.pdf | IELTS Book | PDF / text plus images | No | Reference official 2002 test structure across Academic and General Training, task types, scripts, keys, and sample writing | Historical benchmarking and question-design comparison | Copying or repackaging test content; treating old band conversion or administration as current | 7 | Medium | High for official historical examples; Low–Medium for currentness | Fixed | Medium–High — old edition and copyrighted test bank, despite relatively good extraction | **Keep as legacy reference** and create a test/task source card |
| SR-14 | Cambridge Practice Tests for IELTS 1.pdf | IELTS Book | PDF / legacy encoded text | No | Reference the 1996 revised-test historical format and early question-type patterns | Compare how task designs evolved across Cambridge 1–4 | Current task policy, current scoring, current language/topic norms, or copying test content | 7 | Medium | High for historical authenticity; Low for currentness | Fixed | High — oldest source, custom encoding/spacing artifacts, and obsolete administrative detail | **Archive as legacy pattern bank**; use only through a verified source card |
| SR-15 | Cambridge Practice Tests for IELTS 4.PDF | IELTS Book | PDF / custom fonts / partial extraction | No | Reference official 2005 test architecture, Academic/General task patterns, scripts, keys, and sample answers | Compare task mix and answer conventions with other volumes | Copying content; relying on automatic extraction; current scoring/administration | 7 | Low | High for official historical examples; Low–Medium for currentness | Fixed | High — only partial text extracts reliably; custom font encoding and copyrighted test content | **OCR and create source card**; label “legacy format”; manually verify extracts |
| SR-16 | Cambridge_Vocabulary_for_IELTS.pdf | Vocabulary Reference / IELTS Book | Image-based PDF | No | Reference topic coverage, vocabulary-in-context, collocation, word families, pronunciation, and test-linked practice | Reference a 25-unit sequence, five review tests, academic/GT writing vocabulary, and wordlist organization | Copying exercises, scripts, wordlists, answer keys, or model answers; treating unit completion as mastery | 7 | Image-based | High as a published 2008 vocabulary reference; Medium for currentness | Fixed | High — image-only, copyright risk, and not calibrated to an identified student | **Convert to searchable OCR**, create unit/topic source cards, use only for selection patterns |

**Duplicate check:** File hashes show no exact duplicate files. There is intentional content overlap among the four roadmaps, Collins skill books, and Cambridge test books. Treat this as triangulation, not as independent proof. The main near-duplication risk is repeated workflow/stage language across SR-01 and SR-04–SR-07.

# SECTION 3. Source Role Map

| Teaching Decision | Primary Source(s) | Supporting Source(s) | Teacher Check Needed? | Notes |
|---|---|---|---|---|
| Current level | **MISSING:** diagnostic baseline and verified student output | SR-06 and SR-07 provide placement dimensions only | Yes — mandatory | Never infer current level from target band, completed files, or a general roadmap. |
| IELTS target | **MISSING:** Student Overview or latest teacher request | None of the uploaded books can set the target | Yes — mandatory | Record target and deadline separately; target guides direction, not current difficulty. |
| Skill priority | **MISSING:** skill diagnostic, recent output, populated Error Log, teacher observation | SR-06; SR-08–SR-11 for task options | Yes | Choose priority from evidence of performance and context, not book unit order. |
| Grammar priority | **MISSING:** Grammar Learned/Automation Tracker, output, populated Error Log | SR-07; SR-01; SR-02 as schema | Yes | Use one new target plus one review target. “Taught” is not “usable” or “mastered.” |
| Vocabulary priority | **MISSING:** Vocabulary Mastery Tracker, recent output, populated Error Log | SR-04 and SR-16; topic support from SR-08–SR-11 | Yes | Current level controls load and difficulty; vocabulary must support the target output. |
| Roadmap stage | **MISSING:** student-specific placement record | SR-06 primary stage map; SR-07 and SR-04 domain maps; SR-05 macro orientation | Yes — mandatory | Use a crosswalk. Never assume the same stage number means the same thing across files. |
| Weekly pack design | Latest teacher request + **MISSING** student profile/placement/trackers | SR-01, SR-04, SR-06, SR-07, SR-03 | Yes | One coherent topic/output; vocabulary, grammar, skills, test, homework, and SRS must connect. |
| Speaking worksheet design | Recent speaking recording/transcript + populated Error Log — **MISSING** | SR-06; SR-11; historical task patterns in SR-12–SR-15 | Yes | Use current level for scaffolding. Generate original Part 1/2/3-style prompts. |
| Writing worksheet design | Recent writing sample/correction history — **MISSING** | SR-06; SR-07; SR-10; historical patterns in SR-12–SR-15 | Yes | Use original tasks and models. Current student sentence/paragraph control decides task length. |
| Reading worksheet design | Reading diagnostic/question-type error log — **MISSING** | SR-06; SR-08; historical patterns in SR-12–SR-15 | Yes | Choose task type by stage and documented error pattern; write an original passage. |
| Listening worksheet design | Listening diagnostic/transcript-performance notes — **MISSING** | SR-06; SR-09; historical patterns in SR-12–SR-15 | Yes | Create an original audio-ready script. Do not extract or adapt book scripts. |
| Mini-test design | Current roadmap stage + recent learned-language status — **MISSING** | SR-01 test rules; SR-04/SR-06/SR-07; SR-08–SR-15 for pattern reference | Yes | Student Version and Teacher Key are separate. A mini-test should measure taught/recycled targets, not surprise content. |
| Feedback and correction | Actual student output + populated Error Log — **MISSING** | SR-02 schema; SR-01 feedback rules; SR-06/SR-07 criteria | Yes | Use evidence-only errors, Top 3 priorities, micro-drills, retry, and next focus. |
| SRS review | Vocabulary Tracker, Grammar Tracker, Error Log, previous results — **MISSING** | SR-01; SR-02; SR-04; SR-07 | Yes | Follow D1/D3/D7/D14/D30, but schedule exact items from actual learned/error evidence. |
| Monthly progress report | Test results, outputs, trackers, attendance/material record — **MISSING** | SR-01 monthly template; SR-02 monthly error summary; roadmap gates | Yes — mandatory | Report observed evidence; do not convert activity completion into level progress. |
| Difficulty increase / maintain / decrease | Delayed performance evidence across tasks — **MISSING** | SR-06/SR-07 stage gates; SR-01 accuracy-before-complexity rule | Yes — final decision | Increase only after accurate independent transfer and delayed review; target band alone never raises difficulty. |

# SECTION 4. Machine Readability and Extraction Risk

| File Name | Readability Status | What Can Be Extracted Reliably | What Cannot Be Trusted Fully | Recommended Fix |
|---|---|---|---|---|
| MasterIELTS_AIWorkflow_FullInstruction.md | High; native text | Headings, tables, rules, templates, priority statements | Rules that conflict with the current teacher request or latest project instruction | Maintain one canonical version and changelog; update conflicting rules |
| Student_Error_Log_Template.md | High; native text | Schema, error codes, update rules, table fields | Any student status because all fields are blank | Create dated per-student instances; keep the template read-only |
| StructuredThinking_TBLT_Methods.md | High; native text | Method descriptions and cited reference list | Strength of causal claims or applicability beyond beginner adults | Create a short evidence-rated source card; periodically verify references |
| IELTS Vocabulary_Roadmap.pdf | High text extraction; tables readable | Stages 0–8, stage goals, topic families, SRS, output tasks | Exact table relationships if extracted without layout; student mastery | Keep PDF plus a structured source card/CSV of stage fields |
| IELTS Sumary_Roadmap.pdf | High text extraction; tables readable | Macro stages 0–5 and broad goals | Screenshot-origin fidelity, exact band equivalence, “15/40” gate | Teacher-verify and rebuild as a harmonized roadmap summary |
| IELTS 4 Skills_Roadmap.pdf | High text extraction; tables readable | Skill stages, deep skill maps, stage gates, integration, SRS | Currentness of administrative/test details; universal raw-score conversion | Add current official-format source; create structured stage/task cards |
| IELTS Grammar_Roadmap_v2.pdf | High text extraction; dense tables | G0–G8 inventory, transfer, stage gates, SRS, weekly cycle | Coverage claims about the absent grammar book; student learned status | Add referenced grammar source or verified chapter map; create stage cards |
| Collins - Reading For IELTS.pdf | Image-based; no useful text layer | Visual pages and manual/OCR extraction of unit map | Automatic passage/question/answer extraction, table boundaries, exact spelling | Full searchable OCR; manually verify any cited unit/page |
| Collins - Listening For IELTS.pdf | Image-based; no useful text layer | Visual unit map and manual/OCR extraction | Scripts, answer keys, labels, word limits, and any audio relationship | Full OCR plus a source card; record that audio is not uploaded |
| Collins - Writing For IELTS.pdf | Image-based; no useful text layer | Visual unit map and manual/OCR extraction | Charts, prompts, models, annotations, and answer-key alignment | Full OCR with page-level QA; source card by task/function |
| Collins - Speaking for IELTS.pdf | Medium; scanned with hidden OCR | Contents, unit themes, general prose, broad script text | Names, punctuation, phonetic detail, tables, and exact sample answers | Clean OCR/source card; verify against the page image before use |
| Cambridge Practice Tests for IELTS 2.pdf | Medium; two-page spreads and mixed extraction | Most test text, scripts, keys, and sample commentary with careful layout handling | Reading order across spreads; front-matter/edition completeness; table/diagram order | Split spreads or create a page map; OCR and verify metadata |
| Cambridge Practice Tests for IELTS 3.pdf | High–Medium; text plus images | Contents, tests, scripts, keys, and sample-answer commentary | Graphics, answer-sheet layout, and any extraction affected by image placement | Create a task index/source card; manually verify diagrams/tables |
| Cambridge Practice Tests for IELTS 1.pdf | Medium; legacy custom encoding | Much prose and question text | Spacing, special characters, some labels, old scan artifacts, currentness | OCR normalization; archive as legacy; use page-image verification |
| Cambridge Practice Tests for IELTS 4.PDF | Low–Medium; custom fonts and partial extraction | Front matter and some question/key text | Completeness and reading order of automatic extraction, especially later pages | Full OCR plus page/task index; verify every extract visually |
| Cambridge_Vocabulary_for_IELTS.pdf | Image-based; no useful text layer | Visual/OCR unit map, topics, test links, and introduction | Wordlists, phonetic forms, exercises, scripts, keys, and layout relations | Full searchable OCR; create unit/topic/skill source cards |

**Extraction control rule:** OCR output is a discovery aid, not authoritative text. Before a book-derived detail controls a task, the teacher or AI must verify the exact page image. For tables, diagrams, maps, charts, answer keys, or word-limit instructions, visual verification is mandatory.

# SECTION 5. Copyright and Originality Control

| Source | Copyright / Originality Risk | Allowed Use | Not Allowed Use | Safe Production Rule |
|---|---|---|---|---|
| SR-01–SR-07 teacher-created workflow, templates, and roadmaps | Low–Medium; internal ownership/licensing should still be confirmed before external distribution | Guide structure, sequencing, stage gates, QA, SRS, and internal teacher decisions | Presenting general roadmap claims as verified student evidence; silently carrying forward superseded rules | Cite filename/section in teacher-facing planning notes; write new lesson content |
| SR-08–SR-11 Collins skill books | High | Identify unit topics, skill progression, question types, strategies, vocabulary/grammar/pronunciation functions, and expected task characteristics | Copying or lightly paraphrasing passages, scripts, exercises, answer keys, prompts, or model answers; recreating a unit | Use only abstract patterns. Generate new texts, scripts, data, questions, distractors, models, and keys |
| SR-12–SR-15 Cambridge IELTS 1–4 | High | Study official historical task architecture, instruction conventions, task mix, answer formats, and examiner-comment style | Reusing, translating, rearranging, or distributing test passages, scripts, items, keys, or model answers | Build original IELTS-style tasks from the pattern, not from the content; never expose book answer keys in a Student Version |
| SR-16 Cambridge Vocabulary for IELTS | High | Use topic coverage, vocabulary-learning principles, test linkage, collocation/word-family categories, and review architecture | Copying wordlists, exercises, scripts, keys, test items, or model answers | Select new level-appropriate vocabulary from current learner need; create original examples and practice |
| Future student output and recordings | High privacy risk; student-generated content | Diagnose errors, update trackers, create private feedback, and select next tasks | Reusing identifiable student work in another learner’s materials or public examples without permission | Keep within the student project; anonymize any reusable error pattern |
| Future official IELTS format/rubric source | Medium copyright; high authority | Use current criterion names, concise paraphrases, test structure, timing, and official links | Copying full protected descriptor tables or treating unofficial summaries as official | Store link/date/version; quote minimally; paraphrase and cite the official page |

# SECTION 6. Student-Specific Source Control

| Student-Specific Source | What It Controls | What It Does Not Control | Required Update Trigger |
|---|---|---|---|
| **MISSING — Student Overview** | Identity, current verified level, target, context, schedule, priorities, roadmap placement, tempo | Exact mastery without evidence; current errors without recent output | Intake; after diagnostic; monthly; whenever target/context changes |
| **MISSING — Grammar Learned Summary / Tracker** | Introduced, practised, controlled, usable, mastered status; review and next grammar target | Overall CEFR/band alone; vocabulary or skill priority | After each grammar lesson, retry, test, or delayed review |
| **MISSING — Vocabulary Reference / Mastery Tracker** | Items introduced, recall status, collocation/word-form issues, SRS due dates | General word lists as proof of active control | After each pack, output, quiz, and D7/D14/D30 review |
| **MISSING — Previous Worksheets and Material Inventory** | What has been assigned, task exposure, content to recycle, duplication control | Learning or mastery merely because a file exists | After every created/assigned/completed material |
| **MISSING — Speaking/Writing Outputs** | Actual productive ability, fluency/coherence, task response, grammar/vocabulary transfer, pronunciation/writing control | Stable level from one isolated performance | Whenever new recording, transcript, paragraph, essay, or retry appears |
| **MISSING — Test Results / Diagnostic Results** | Baseline, question-level strengths/weaknesses, timed performance, stage-gate evidence | Permanent level from one test; productive ability from receptive scores alone | After each diagnostic, mini-test, checkpoint, or mock |
| **MISSING — Populated Error Log** | Current recurring evidence-based errors, micro-drills, SRS, difficulty recommendation | Errors not observed in real output; official band score | After each lesson/correction; priority summary every 2–4 lessons; monthly consolidation |
| **MISSING — Teacher Observations** | Live hesitation, pronunciation, fatigue, motivation, independence, task behavior, contextual priorities | Replacing recorded evidence or standardized criteria | After each lesson and before major pacing/placement changes |

**Effect of missing student sources:** No uploaded source can currently control personalization. Until these files exist, materials may be standardized by course/level/stage only. If the level is also unknown, create a diagnostic or ask for the minimum missing information rather than generating an advanced weekly pack.

# SECTION 7. Roadmap Alignment Control

| Roadmap Source | Stage / Area Covered | Use for Sequencing | Use for Assessment | Risk if Misused |
|---|---|---|---|---|
| SR-06 IELTS Four-Skill Roadmap | Stage 0 Pre-A1 readiness to Stage 6 Band 8 readiness; all four skills, task exposure, integration, stage gates | **Primary skill sequence** and IELTS-pressure sequence | Use output evidence and stage gates as planning criteria; pair with diagnostics and teacher judgment | Treating broad CEFR/band labels or raw-score benchmarks as an individual placement result |
| SR-07 IELTS Grammar Roadmap v2 | G0 sentence readiness to G8 Band 8 grammar control; grammar inventory, transfer, weekly cycle, SRS | **Primary grammar sequence**; one new plus one review target | Use grammar-in-use outputs, error density, transfer, and stage-gate evidence | Teaching the inventory mechanically or marking “covered” grammar as mastered |
| SR-04 IELTS Vocabulary Roadmap | Stage 0 survival vocabulary to Stage 8 lexical readiness; topics, collocations, word families, register, SRS | **Primary lexical sequence** and recycling logic | Use active recall, accurate output, collocation, spelling, register, and delayed review | Overloading low-level learners; treating a vocabulary list as mastery evidence |
| SR-05 IELTS Summary Roadmap | Stage 0–5 macro pathway from Pre-A1 to C1/Band 8 readiness | Orientation only; summarize the three detailed roadmaps | Use only for broad checkpoint planning after detailed evidence is reviewed | Its stage numbers do not match the detailed roadmaps; simplified band/raw-score gates can distort placement |
| **MISSING — Student-Specific Roadmap Placement** | Current Four-Skill stage, G-stage, Vocabulary stage, repair stage, exposure level, tempo | Must select the next actual stage and targets for the learner | Must record evidence for maintain/move/repair decisions | Without it, automation may mix stages or let the target band override the current working level |

**Required crosswalk:** Create one file mapping Summary 0–5 ↔ Four-Skill 0–6 ↔ Grammar G0–G8 ↔ Vocabulary 0–8. Stage names, not stage numbers, should be the primary join key.

# SECTION 8. Registry-Based Material Generation Rule

Before generating any material, future prompts must follow this sequence:

1. **Check the latest teacher request.** Extract course, current/target level, material type, topic/domain, skill, target output, time, language, and export requirements. This is Tier 1 and overrides older internal rules.
2. **Check the current Student Overview.** If absent, mark it MISSING. Do not invent level, target, context, pace, or preferences.
3. **Check the student’s current roadmap placement.** Use Four-Skill, Grammar, and Vocabulary stage names. If no placement exists, run or request a diagnostic before high-stakes or long-sequence material creation.
4. **Check grammar and vocabulary learned status.** Separate Introduced, Practised, Controlled, Usable, and Mastered. “Previously taught” is not evidence of mastery.
5. **Check previous errors and outputs.** Read the latest 1–3 evidence records, current priority errors, SRS queue, previous materials, and delayed-review results. Use only observed errors.
6. **Select the task type from task-style sources.** Use SR-06 for stage appropriateness and SR-08–SR-16 for patterns, themes, and question types. Verify scanned/OCR pages visually. Do not copy source content.
7. **Generate original material.** Create new passages, scripts, data, charts, prompts, questions, distractors, examples, models, and keys. Current level controls difficulty; the long-term IELTS target controls direction only.
8. **Separate Student Version and Teacher Key when needed.** Listening and all formal/diagnostic/mini/monthly/full tests always require separate versions. Student Versions contain no answers, transcripts, marking notes, or teacher guidance.
9. **Add feedback and error tracking.** Teacher Keys must include answers/suggested answers, transcript when applicable, scoring criteria, error tracking, common errors, recommended review, next lesson, and difficulty recommendation.
10. **Add SRS review.** Use D1 quick recall, D3 sentence building, D7 short output, D14 mixed review, and D30 mini-mock/cumulative review. Schedule real learned/error items, not generic placeholders.

## Future Source Citation Rule

- Put citations in a short **Teacher Source Note**, not in the student worksheet unless the task genuinely requires public attribution.
- Use this format: `Source ID — File Name — exact section/unit/stage — PDF page and printed page if different — role used`.
- Example: `SR-06 — IELTS 4 Skills_Roadmap.pdf — Stage 3 / Reading — PDF p. 7 — used for task-type sequencing.`
- For scanned/OCR books, add `visual page verified` or `OCR only — teacher verification required`.
- Cite student evidence by file/session date and task, e.g. `E##_WritingOutput_2026-09-18 — paragraph 2 — repeated article errors`; avoid copying identifying content into reusable materials.
- When two sources disagree, record the winning source and reason in the planning note. Apply the nine-tier priority rule; at the same tier, use the newer verified version and the source closest to the decision.
- Do not cite a commercial book as the source of newly generated wording. Cite it only as a **pattern/reference influence**; the generated content must be original.

# SECTION 9. Missing Source Audit

| Missing / Weak Source | Why It Matters | Impact on Material Quality | Priority | Suggested File to Create |
|---|---|---|---|---|
| Student Overview / Compact Profile | Holds current level, target, context, schedule, pace, and roadmap placement | Personalization and level control are unsafe without it | Critical | `StudentID_StudentOverview_Current.md` |
| Four-skill Diagnostic Baseline | Establishes actual starting ability and support needs | Materials may be too easy, too hard, or target the wrong skill | Critical | `YYMMDD_StudentID_DiagnosticBaseline_v1.docx` plus results data |
| Student-Specific Roadmap Placement / Crosswalk | Connects diagnostic evidence to Four-Skill, Grammar, and Vocabulary stages | Automated prompts may mix incompatible stage numbers | Critical | `StudentID_RoadmapPlacement_Current.md` and `Master_RoadmapCrosswalk_v1.md` |
| Current Populated Error Log | Controls repair, SRS, and next-lesson priorities | Feedback remains generic and recurring errors are lost | Critical | Copy SR-02 as `StudentID_ErrorLog_Current.md` |
| Grammar Automation Tracker | Separates knowledge from usable control | New grammar may be introduced before foundations automate | High | `StudentID_GrammarAutomationTracker.xlsx` or `.md` |
| Vocabulary Mastery Tracker | Tracks recall, collocation, word form, register, and SRS | Packs may repeat items or overestimate active vocabulary | High | `StudentID_VocabularyMasteryTracker.xlsx` |
| Previous Material Inventory | Records assigned/completed materials, target language, output, and result | Duplication and disconnected weekly packs become likely | High | `StudentID_MaterialInventory.xlsx` |
| Monthly Progress Dashboard | Consolidates scores, output evidence, error density, and stage decisions | Difficulty changes become subjective and hard to audit | High | `StudentID_MonthlyProgressDashboard.xlsx` |
| Speaking Recording Notes / Transcript Log | Captures fluency, pauses, pronunciation, repair, and transfer | Speaking personalization relies on memory instead of evidence | High | `StudentID_SpeakingEvidenceLog.md` |
| Writing Correction History | Shows recurring patterns, retries, and delayed transfer | Writing lessons may repeatedly reteach without measuring repair | High | `StudentID_WritingCorrectionHistory.md` |
| Listening Transcript-Performance Notes | Separates comprehension, distractor, spelling, and transcript-dependency errors | Listening tasks cannot target the actual failure mode | High | `StudentID_ListeningPerformanceLog.md` |
| Reading Question-Type Error Log | Tracks TFNG, headings, matching, inference, timing, and evidence errors | Reading selection remains topic-based rather than diagnosis-based | High | `StudentID_ReadingErrorLog.md` |
| Current Official IELTS Format and Public Criteria Pack | Old books cannot safely define current administration, delivery, scoring notes, or descriptor wording | Task format may be historically accurate but operationally outdated | Critical | `Master_CurrentIELTS_OfficialFormat_Rubrics_YYYYMM.md` with official links and access dates |
| Source Cards for SR-08–SR-16 | Long/scanned books are slow and risky to query directly | OCR errors, copyright leakage, and wrong-page extraction become more likely | High | One 1–2 page source card per book: unit map, task types, safe uses, prohibited uses, readability |
| Searchable OCR for image-based books | Makes controlled discovery possible | Manual search is slow; automatic use is unreliable | Medium–High | OCR derivatives stored separately and labeled non-authoritative |
| Licensed/available Listening Audio Inventory | Listening books refer to audio, but no audio files are uploaded | Book listening tasks cannot be administered as designed | High | `Master_ListeningAudioInventory.md` with license/access status only |
| Cited Grammar Reference or Verified Coverage Card | SR-07 claims full mapping to an absent grammar book | Chapter coverage cannot be independently audited | Medium | Add the licensed reference or `GrammarReference_CoverageCard_v1.md` |

# SECTION 10. Recommended Folder / File Architecture

| Path | Contents | Control Rule |
|---|---|---|
| `00_Master_Sources/01_Workflow/` | SR-01; registry; source-priority rules; change log | One canonical current workflow; archive superseded versions |
| `00_Master_Sources/02_Roadmaps/` | SR-04–SR-07; roadmap crosswalk; stage source cards | Roadmaps control sequence, not student evidence |
| `00_Master_Sources/03_IELTS_Books/Collins/` | SR-08–SR-11 originals | Read-only copyrighted references |
| `00_Master_Sources/03_IELTS_Books/Cambridge_Practice/` | SR-12–SR-15 originals | Read-only legacy test-style references |
| `00_Master_Sources/03_IELTS_Books/Cambridge_Vocabulary/` | SR-16 original | Read-only vocabulary reference |
| `00_Master_Sources/04_Source_Cards/` | Safe summaries, unit/task maps, page maps, OCR risk notes | Use cards for discovery; verify page images before decisions |
| `00_Master_Sources/05_Official_Current/` | Current official test format, public descriptors, scoring notes, access dates | Controls current IELTS format; refresh on change |
| `00_Master_Sources/06_Rubrics/` | Standard course rubrics and authorized criterion summaries | Same rubric for students taking the same assessment |
| `00_Master_Sources/07_Templates/` | SR-02 and material/test/report templates | Never treat blank templates as evidence |
| `Students/StudentID/01_Overview/` | Current overview, goals, schedule, roadmap placement | Current version is authoritative; retain dated history |
| `Students/StudentID/02_Diagnostic/` | Four-skill, grammar, vocabulary, pronunciation baseline and results | Required before long-range placement |
| `Students/StudentID/03_Skill_Profiles/` | Listening, Reading, Speaking, Writing, pronunciation profiles | Update from verified output only |
| `Students/StudentID/04_Trackers/` | Vocabulary, grammar automation, SRS, material inventory | Update after lessons/tests/reviews |
| `Students/StudentID/05_Error_Log/` | Populated SR-02 derivative and monthly summaries | Tier 3 evidence; update after each lesson/test |
| `Students/StudentID/06_Previous_Materials/` | Student versions, teacher keys, homework, completion status | Separate created, assigned, completed, and reviewed |
| `Students/StudentID/07_Outputs/` | Recordings, transcripts, writing, retries | Date and task-tag every item |
| `Students/StudentID/08_Tests/` | Diagnostics, mini-tests, mocks, score sheets, item analysis | Keep Student Version and Teacher Key separate |
| `Students/StudentID/09_Progress_Reports/` | Weekly notes, monthly reports, difficulty/stage decisions | Cite supporting evidence and teacher approval |
| `Archive/` | Superseded workflows, old roadmaps, legacy source cards | Never query by default; preserve for audit/history |

## Naming and Version Control Rules

- Use stable Source IDs `SR-01` to `SR-16` in the registry and source cards.
- Use `Current` only for one authoritative student control file; keep dated versions in history.
- Use `v2`, `v3`, and so on for revisions of the same artifact. Do not create near-duplicate filenames.
- Label OCR files `OCR_NONAUTHORITATIVE` and keep them separate from original PDFs.
- Correct the filename typo `IELTS Sumary_Roadmap.pdf` only through a controlled rename; preserve the source ID.

# SECTION 11. Final Quality Judgment

**Is the source library usable now?** Yes, for curriculum planning, roadmap-guided lesson architecture, original IELTS-style task design, and teacher-facing reference. It is not enough for student placement or personalization.

**Is it suitable for semi-automation?** Conditionally. It supports semi-automated drafting when the teacher supplies a verified level, roadmap stage, target output, and learned/error status. Fully automated student-specific generation is not safe with the present source set.

**Top 3 risks**

1. **No student evidence:** no overview, diagnostic, current placement, outputs, results, or populated log.
2. **Source extraction/currentness:** several books are image-based or irregularly parsed, and all commercial books are old enough that current IELTS administration must be checked elsewhere.
3. **Roadmap governance:** overlapping stage systems and some conflicting rules can produce inconsistent sequencing if stage numbers are joined mechanically.

**Top 3 improvements**

1. Create the student control bundle: Overview, Diagnostic, Roadmap Placement, Grammar/Vocabulary Trackers, and populated Error Log.
2. Create a roadmap crosswalk and update SR-01 so one canonical priority/format policy governs the project.
3. Add a current official IELTS format/rubric pack and verified source cards/OCR indexes for SR-08–SR-16.

**Before requesting the next weekly pack, the teacher should:**

1. identify the student/course and confirm the current working level;
2. provide or complete a diagnostic/placement record;
3. record the current Four-Skill, Grammar, and Vocabulary stages;
4. update grammar/vocabulary learned status and the populated Error Log;
5. choose one target output and one primary skill for the week;
6. confirm whether difficulty should be maintained, increased, or decreased from evidence;
7. generate the pack using SR-01 for workflow, SR-04/SR-06/SR-07 for sequence, and SR-08–SR-16 only for task-style reference.

**Bottom line:** The current library has a strong curriculum skeleton but no learner state. Treat it as the master engine, not as the student record. Add student evidence and current official IELTS controls before allowing semi-automation to make placement, personalization, or progression decisions.

## Current course navigation

Use the [mounted course website](../START_HERE.html) to open the A1–A2 course, L01–L30. The English General Project Sources reference the same HTML file. Open the file from the mounted Courses folder for its relative links. [Drive reference](https://drive.google.com/file/d/1cn-dNS_2omV4jDctASFDIDuL4VcRYpfU/view)

Use the Month 01 and Month 02 listening registers with the matched lesson keys. The original Month 03 register documents the publisher transcripts and playback limits. [Month 01](../Month%2001/05%20Sources/Listening%20and%20Course%20Sources.md) · [Month 02](../Month%2002/05%20Sources/Listening%20and%20Course%20Sources.md) · [Month 03](../Month%2003/05%20Sources/LISTENING_SOURCES.json)

## Current printable course references

Open the linked Drive file from a project chat. Use the corresponding Word and teacher materials from the course workspace and instructor vault.

- [L10 D-R1 listening replacement sheet](https://drive.google.com/file/d/1EEiEZ38ROVZsZ9dXt8Pygl0NQZPOeQ8M/view)
- [L20 T2-L20-A student paper](https://drive.google.com/file/d/1d1OXSVWME-wesCKUc8fO1ILC-aCLAQmn/view)
- [Month 01 cumulative translation and solo speaking](https://drive.google.com/file/d/1Oq3qi8e3afJ0bi0C1GMueAcHnoS-AhOS/view)
- [Month 02 cumulative translation and solo speaking](https://drive.google.com/file/d/1dcohaCXBJBPw1tyPV7F1NJbthvO_k7Aw/view)
- [Month 02 detailed roadmap](https://drive.google.com/file/d/1KyjV0zcqf0NWisLTStEax0_WTkF3pyDu/view)
- [Month 02 Vocabulary Pack 01](https://drive.google.com/file/d/1uLAHF1R-Odii0FVxsMz9raY2fDKnYcpo/view)
- [Month 02 Vocabulary Pack 02](https://drive.google.com/file/d/1YaQ0qWxLsTHpriGrwXjx5MDWc3UKb18G/view)
- [Month 02 Vocabulary Pack 03](https://drive.google.com/file/d/1MFUeoZ5dLS9FoSzLwa0F0GacL3d0_RU1/view)
- [Month 02 Vocabulary Pack 04](https://drive.google.com/file/d/1ZEtLIdVZR2gDzlSqEuiHc8r7v7mse93q/view)
