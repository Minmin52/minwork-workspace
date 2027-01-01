# Assessment and Sources final QA

Date: 21 October 2026. Scope: L10 Student Version, L10 Teacher Key, and Month 3 Sources and Listening Register. Original course references and master files were not edited.

## Final result

| Document | Final pages | Actual PNGs inspected | Result |
|---|---:|---|---|
| L10 Cumulative Test Student | 6 | 1–6 | Pass |
| L10 Assessment Key and Scoring Guide | 8 | 1–8; final pages 7–8 reopened after the last change | Pass |
| Sources and Listening Register | 4 | 1–4 | Pass |

All 20 pages in the initial renders were inspected before repairs. All 18 revised pages were then opened individually. The final key revision affected only pages 7–8, which were reopened. No text clipping, cut tables, displaced answer lines, blank pages, orphan headings, URL overflow, or missing footer numbers remain. Full-page writing response space is intentional. The final error-tracking table and its review schedule stay together on key page 8.

## Repairs made

- Put all ten listening questions on a dedicated Student page 2 instead of splitting six and four across pages.
- Reconciled Museum distance throughout the writing facts and model with the reading table: fifteen minutes from the station. The corrected model has 94 words by whitespace counting.
- Explicitly allow the speaking candidate to consult the writing task facts containing the Garden route.
- Replaced the three prior-learning listening questions with source-supported quantity, possession and current-negative comprehension questions. This avoids classifying undocumented birthday/pool vocabulary as prior teaching. L8–L10 answers are Two / No / No.
- Updated the detailed and summary listening assessment maps. Prior items map to M1 L2/L3/L5 and M2 L13; the Month 3 summary includes L7 for the conditional travel plan.
- Removed the answer clue from the listening introduction. It now says, “You will hear phone messages twice.” The final Student DOCX contains no count clue or old birthday/pool questions.
- Kept the listening answer table on one key page, compressed examiner prompts without removing required facts, gave the complete assessment map its own page, prevented the error-code blank from wrapping, and moved error tracking plus its schedule together.
- Removed an inefficient Sources hard page break and kept source metadata with its URL. All ten links remain readable and within the margins. Simplified the transcript-access note and used US spelling “labeled.”

## Content and scoring checks

- Listening and Reading: ten questions each, 2 points per question; seven Month 3 items plus three prior items in each section.
- Writing and Speaking: 30 points each; 21 for named Month 3 outcomes and 9 for earlier enabling language. Total allocation is exactly 70 Month 3 / 30 foundations.
- Core timing is 5 + 15 + 20 + 25 + 20 + 5 = 90 minutes. Speaking sub-stages total 20. The group administration formula is 70 + 20N minutes with one examiner; six learners require 190 minutes.
- Reading keys match the passage/table, including both time and place for R5. Writing facts, model and rubric require the same Garden recommendation, supplied route and Museum contingency. Speaking facts and examiner prompts align, including the requested meeting change to 10:30.
- The official assessment page/transcript supports all ten listening answers. The register and key accurately distinguish page/transcript checking from audio playback, exact duration and direct media URL verification, which remain unverified. No audio or transcript was invented.
- Fresh PDF text preservation passed for all three documents with no missing meaningful words. See `QA_ASSESSMENT_SOURCE_CHECKS.json`. PDFs are newer than their DOCX files. Stale page images beyond the revised PDF page counts were removed from the working render folders only.

## Build authority and handoff

The final JSON files under `specs` and task-local `listening.json` are authoritative. `assemble.py` contains the corrected student listening introduction. Selected factual exam strings in `create_root_specs.py` were synchronized, but its complete pagination and assessment-map generator and `create_sources.py` were not regenerated or fully synchronized. Do not rerun those generators over the final specs without carrying these repairs forward. No roadmap spec, source file or master instruction was changed during this QA.

The register pair was rendered in its existing `final/02 Student Lessons` location because of a routing defect. Root was notified that both files were stable and ready to move to `final/05 Sources`; no duplicate pair was created. Root owns that packaging move and the final index/manifest refresh.
