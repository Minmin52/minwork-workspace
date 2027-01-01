# Layout QA for Lessons 5 to 9

Reviewed on 21 October 2026. Scope: five Student versions and five Teacher Keys. Sources remained unchanged.

## Final result

All five Student versions contain six pages. All five Teacher Keys contain three pages. The ten document pairs contain 45 PDF pages in total. Canonical PDFs in `final/02 Student Lessons` and `final/04 Answer Keys` were copied from the latest DOCX renders. Every canonical PDF is at least as recent as its DOCX. Each rendering directory contains exactly one current page PNG per PDF page.

Actual page PNGs were opened for visual inspection, including every original page and every page affected by repairs. The final L7 to L9 Student layouts and all Teacher Key pages were inspected at original image resolution. For the final small revisions, unchanged pages were verified by SHA256 identity with already inspected images; changed pages were opened again.

All ten DOCX files use A4 portrait, Times New Roman and 13 pt Normal text. No font was reduced for fitting. No clipping, overlap, missing glyphs, broken table rows, wrapped answer-line fragments, blank numbered pages or isolated final fragments remain. English text and the pronunciation notation used in these lessons are legible. Vietnamese meanings and fuller IPA tables are in the vocabulary packs, outside this review scope.

## Page review

| File | Pages opened and checked | Final result |
| --- | --- | --- |
| L05 Student EverydayProblems | 1 retrieval and vocabulary; 2 reading and explanation; 3 guided and independent work; 4 listening; 5 speaking; 6 writing plan exit and SRS | 6 pages clean |
| L06 Student LifeUpToNow | 1 retrieval and vocabulary; 2 reading and explanation; 3 guided and independent work; 4 listening; 5 interview; 6 writing plan exit and SRS | 6 pages clean |
| L07 Student BackupPlans | 1 retrieval and vocabulary; 2 reading and explanation; 3 conditional practice; 4 listening; 5 planning exchange; 6 writing plan exit and SRS | 6 pages clean |
| L08 Student PlanningAVisit | 1 retrieval and vocabulary; 2 reading and integration; 3 practice; 4 listening; 5 role facts and negotiation; 6 writing plan exit and SRS | 6 pages clean |
| L09 Student IndependentReview | 1 retrieval and review vocabulary; 2 reading and review; 3 independent practice; 4 listening; 5 two round speaking task; 6 writing plan exit and SRS | 6 pages clean |
| L05 TeacherKey | 1 closed answers; 2 complete listening table and speaking model and rubric; 3 writing model rubric and repair | 3 pages clean |
| L06 TeacherKey | 1 closed answers; 2 complete listening table and speaking model and rubric; 3 writing model rubric and repair | 3 pages clean |
| L07 TeacherKey | 1 closed answers; 2 complete listening table and speaking model and rubric; 3 writing model rubric and repair | 3 pages clean |
| L08 TeacherKey | 1 closed answers; 2 complete listening table and speaking model and rubric; 3 writing model rubric and repair | 3 pages clean |
| L09 TeacherKey | 1 closed answers; 2 complete listening table and speaking model and rubric; 3 writing model rubric and repair | 3 pages clean |

## Repairs and verification

1. L7 and L8 initially had a blank numbered second page. L9 initially spilled four vocabulary questions onto a nearly empty second page. Reduced paragraph space after to 2 pt only on their first pages, retaining 13 pt text. L9 also needed the five redundant inline lesson-reference labels removed from the unchanged review definitions; the page still explicitly identifies all vocabulary as review. Each final Student document has six logical pages.
2. Teacher Keys initially split listening tables between pages and left a short final page. Added local explicit breaks before Listening answers and Writing model, removed the earlier break before Speaking. All five keys now have complete listening tables on page 2 and complete writing feedback on page 3.
3. Clarified the seven-minute planning instruction and explicitly directed full homework writing to the learner's notebook. The instruction and planning space fit on page 6.
4. Fixed the L9 first-person can-do wording and spacing around numeric facts and punctuation. No task facts or constraints changed.
5. Parent corrected shared listening strings to Chapter 18, Platform 9 and Gate 13. Reassembled and rerendered L7 and L8 Teacher Keys. Their pages 1 and 3 have identical SHA256 hashes to the inspected revision; revised page 2 images were opened and checked.
6. The final L9 punctuation repair changed only Student page 5 and TeacherKey page 1. Both were opened and checked. All other pages are SHA256 identical to the inspected six-page and three-page revisions.
7. Removed only stale QA page PNGs beyond the actual current PDF page count. This removed old page 7 images for L7 to L9 Students and old page 4 images for all keys; no source or deliverable was deleted.

Evidence files: `qa_l5_9_final_report.json`, `qa_l7_l8_key_previous_hashes.json`, `qa_l9_previous_hashes.json`. Local layout repair code is in `fix_layout_l5_9.py`; canonical reviewed content is in `specs` and fully assembled content is in `ready_specs`.

No outstanding layout issues within this scope. Listening playback and source-content verification remain covered by the parent listening audit, separately from this layout review.
