# Language, Privacy, DOCX Formatting & Delivery QA

## Language & Learner Privacy

- Write headings, instructions, prompts, questions, answers, transcripts, rubrics, feedback, and teaching records in English.
- Use limited Vietnamese only in `meaning_vi`, brief Pre-A1/A1 inline glosses, or when the latest teacher request explicitly specifies Vietnamese task rubrics. Use English almost entirely from `B1` or `IELTS 5.5` upward.
- Keep shared materials anonymous (include learner names or Student IDs such as `E01` only at the teacher's request and never mix data across learners).
- Store restricted teacher keys, listening scripts/audio, marking guides, trackers, error logs, and identifiable learner evidence in verified instructor-only locations (`English Knowledge Vault/08 Instructor/`). Verify audience boundaries before linking instructor assets from learner-facing pages or slides.

## Material Metadata Block

Include applicable fields at the top of teaching and assessment deliverables:
`Course`, `Current Level`, `Target Level or IELTS Band`, `Roadmap Stage`, `Module or Unit`, `Topic`, `Skill Focus`, `Grammar Focus`, `Vocabulary Focus`, `Pronunciation Focus`, `Target Output`, `Assessment Criteria`, `Time`, `Date`, and `Version`.

## Word (DOCX) & Printable Formatting

- Export editable materials as `DOCX` unless the teacher specifies another format (paired with `PDF` when printable output is requested).
- **Page & Typography:** A4 portrait by default; `Times New Roman` across all text and tables; `H1` at `15 pt`, `H2` at `14 pt`, body text and all table text at `13 pt`.
- **Wide Tables:** Never shrink table text below `13 pt`. Adjust column widths, wrap text, split tables, or use landscape orientation for wide tables. Repeat table header rows (`<w:tblHeader/>`) across page breaks.
- **Layout & Blanks:** Use consistent heading styles, clean borders, intentional page breaks, and Word tab stops with an underscore leader for student write-in blanks (avoid raw typed underscore runs that wrap unevenly).
- **Filenames & Versions:** Name new exports `YYMMDD_Course_Level_Type_Topic_v1.docx` (or `YYMMDD_StudentID_Type_Topic_v1.docx` for individual learner packs). Preserve established lesson (`L01`–`L60`) and checkpoint form identifiers, and increment `v2`, `v3` for revisions.

## Vault Governance & Delivery QA

- Keep durable teaching records in `English Knowledge Vault` using vault-relative `[[wikilinks]]`. Check `English Knowledge Vault/08 Instructor/Course Migration and Completion Record.md` and `Vault Audit/` before altering audited vault note counts, IDs, or cross-links.
- Before reporting completion on printable or web deliverables:
  1. Validate OOXML structure, styles, repeating table headers, and write-in tab stops.
  2. Render printable pages and visually inspect every page for overflow, orphan headings, or answer leakage.
  3. Open and verify index links, launch paths, and source pins in the local repository.
  4. Summarize objectives covered, expected learner ability, errors to monitor, next review schedule, evidence to save, and difficulty recommendation.
