# Vocabulary document and PDF quality review

Reviewed on 21 October 2026. All eight final DOCX files were rendered through the shared bundled DOCX renderer and exported to PDF. All 40 final page PNGs were opened and visually inspected individually after the relevant final revision.

| Final document stem | Version | Pages inspected | Result |
|---|---|---:|---|
| 261021_GeneralEnglish_A1-A2_M03_W01_Vocabulary_Student_v1 | Student | 1 to 7 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W01_Vocabulary_TeacherKey_v1 | Separate key | 1 to 3 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W02_Vocabulary_Student_v1 | Student | 1 to 7 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W02_Vocabulary_TeacherKey_v1 | Separate key | 1 to 3 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W03_Vocabulary_Student_v1 | Student | 1 to 7 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W03_Vocabulary_TeacherKey_v1 | Separate key | 1 to 3 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W04_Vocabulary_Student_v1 | Student | 1 to 7 | Pass |
| 261021_GeneralEnglish_A1-A2_M03_W04_Vocabulary_TeacherKey_v1 | Separate key | 1 to 3 | Pass |

## Visual checks

The final pages use A4 landscape with 13 pt sustained text and table text. Vietnamese diacritics and American IPA display correctly. Four-column vocabulary tables retain complete words, examples and collocations, with visible light borders and adequate padding. Repeated headers are legible. No clipped text, overlap, missing glyph boxes, isolated table headers, missing table bodies, or footer-only blank pages remain.

Each student entry explicitly carries New focus, Review reactivated, or Review in its item cell. Week 4 contains review only. Name fields and requests to write a name were removed. The practice sections provide recall lines, retrieval space, context gaps, collocation response lines, speaking notes and a separate 12-line writing area. Exercise pages start clearly, and Week 4 recall prompts stay with their answer lines.

## Corrections made after rendering

- Replaced forced small table-group breaks with continuous tables within each category.
- Combined the word class and item status in the same cell line while preserving 13 pt type.
- Started each separate Review table on a fresh page. This fixes a LibreOffice pagination defect that showed a header at the foot of a page while omitting the following table body from the exported PDF.
- Removed redundant source prose from student tables; source evidence remains in the separate keys.
- Reduced earlier-learning response lines from three to two to remove an otherwise empty overflow page while retaining space for the two requested sentences.
- Removed an unnecessary forced page break in the keys and grouped source evidence into connected paragraphs.
- Revised the Week 3 sample so both required possible problems have conditional responses. Its final model is 82 words.
- Removed an irrelevant active-target statement from the Week 4 key; it states that all 20 targets are review.

## Content and export checks

`check_vocab_specs.py` passed for all eight specifications. Student item counts are 23, 18, 20 and 20. The New focus, Review reactivated and Review counts are respectively 13/2/8, 5/5/8, 11/1/8 and 0/0/20. Closed recall, context and collocation items have separate keys. Model writing lengths are 84, 88, 82 and 89 words, within the 80 to 100 word tasks.

`audit_vocab_pdfs.py` passed against the final PDF exports. Every student IPA transcription, Vietnamese meaning, original example and common-partner field was found in the actual PDF text. This explicitly checks against silent table-body loss. No replacement characters or footer-only blank pages were found. Rendered PNG counts match final PDF page counts; stale PNGs from longer drafts were removed only from these eight generated rendering directories.

The final student files are in `final/03 Vocabulary Packs`; separate keys are in `final/04 Answer Keys`. Matching editable JSON specifications are synchronized in `specs` and `ready_specs`. Page images are under `rendered/<full document stem>/page-N.png`. See `vocabulary_pdf_audit.json` for the per-page word counts and retention results.

No vocabulary document limitation remains. Some white space at the end of a vocabulary category is retained so the following exercise can start on a clean, usable page.
