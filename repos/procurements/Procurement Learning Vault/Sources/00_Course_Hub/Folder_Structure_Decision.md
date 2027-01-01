# Folder structure decision

Version 1.0 | November 13, 2026 | Scope: A/B/C navigation and new Part C materials

## Decision and status

Keep the existing `Procurements` course root and its current `Learning`, `Sources`, `Archive`, `Records`, and `Management` roles. Preserve every existing Part A and Part B path and lesson ID. Place the new authoritative, editable Part C library under `Sources/Part_C_Learning_Library`, with shared course navigation in `Sources/00_Course_Hub` and new cross-part extensions in `Sources/01_Shared`.

This decision follows the current, verified arrangement. It does **not** impose the prompt's fallback `Procurement_Learning_Library` directory, and that fallback is not described as a previously agreed structure. The module-to-lesson package structure for new Part C is a curriculum-design extension of the existing source-library convention; the older lessons are not being reorganized.

This file documents the layout decision. It does not assert that planned Part C files exist, that research or validation is finished, or that a learner has passed a gate. The catalog and final manifest distinguish planned outputs from files whose existence and checks have been verified.

The actual Part C study entries are [[Sources/Part_C_Learning_Library/00_course/Course_Guide.md|Course_Guide.md]] and [[Sources/Part_C_Learning_Library/00_course/Learner_Index.md|Learner_Index.md]]. Their capitalization is intentional. Navigation was refreshed against staged paths on November 14; each catalog row reports its own path status, and final library verification remains a separate record.

## Evidence inspected

| Available evidence | Observed fact and its implication |
| --- | --- |
| [[START_HERE.md\|Current Procurement entry point]] | The current root directs study through `Learning`, authoritative content lookup through `Sources`, source ZIP recovery through `Archive/Source_Packages`, and location/audit lookup through `Records`. |
| [[Records/Verification_Report.json\|Relocation verification report]] | The saved arrangement was completed November 13, 2026 at 00:05:20 UTC+07:00 and reports `COMPLETE_VERIFIED`. Its canonical-content choices identify Part A v1.0 and Part B v1.1 in `Sources`; their Office editions remain complementary working materials in `Learning`. This report was read as evidence of the arrangement, not as proof of a learner outcome. |
| [[Records/File_Catalog.csv\|Original-to-current file catalog]] | Existing source-library locations were moved as whole packages. Old paths remain traceable to their current locations; the new course navigation uses the current locations. |
| [[Sources/Part_A_Learning_Library/README.md\|Part A source entry point]], [[Sources/Part_A_Learning_Library/00_course/lesson_index.md\|lesson index]], and [[Sources/Part_A_Learning_Library/00_course/eight_week_schedule.md\|eight-week schedule]] | Part A v1.0 contains L01–L16, separate solutions, and 80 core hours: R0 20, R1 30, R2 30. Its separate 90-minute diagnostic is outside the 80 hours. |
| [[Sources/Part_B_Learning_Library/README.md\|Part B source entry point]], [[Sources/Part_B_Learning_Library/00_course/learner_index.md\|learner index]], [[Sources/Part_B_Learning_Library/00_course/12_week_schedule.md\|schedule]], and [[Sources/Part_B_Learning_Library/00_course/Part_C_handover.md\|C handover]] | Part B v1.1 contains B01–B24, existing global references L17–L40, separate solutions/model workbooks, and 120 core hours: R3–R5 40 each. B01 readiness, G2, feedback, and planned revision are included. |
| Actual A/B source files | A read-only inventory found all 40 learner lessons and their 40 matching separate solution files. Each actual lesson specifies 300 core minutes. Source fingerprints cover 104 Part A content files and 178 Part B content files; 25 Windows `desktop.ini` files are recorded separately. The inventory checks availability and identity, not learner attainment. |

The root entry point and relocation report agree with the accessible directories. No newer incompatible folder manifest was found in the inspected root and source-library entries. No applicable `AGENTS.md` was found at the checked parent locations. Default mounted-drive reads initially failed; the successful inventory used a scoped, approved read and did not modify A/B files.

## Existing paths retained

| Canonical source or complementary edition | Continuing role |
| --- | --- |
| `Sources/Part_A_Learning_Library/` | Existing authoritative Part A Markdown/CSV and original supporting files; original internal paths and L01–L16 remain intact. |
| `Sources/Part_B_Learning_Library/` | Existing authoritative Part B Markdown/CSV/XLSX and original supporting files; original internal paths and B01–B24 remain intact. |
| `Learning/Part_A_Word_Excel/` | Existing complementary Part A Office working edition. No new Word files are produced for Part C. |
| `Learning/Part_B_Word_Excel_Delivery_2026-11-05/` | Existing complementary Part B Office delivery and downloads. Its historical release evidence is preserved. |
| `Sources/Procurement_Roadmap_V2_Mindmap.pdf` | Existing roadmap input. It is read for curriculum scope; it is not a newly created PDF output. |

The new integration does not relocate, rename, overwrite, regenerate, or delete completed A/B teaching content. Any later navigation-only additions must be explicitly logged with before/after fingerprints. Existing historical absolute paths in earlier audit records remain historical evidence; they are not silently rewritten as current paths.

## New extension within the current arrangement

| New path below `Procurements/` | Purpose |
| --- | --- |
| `Sources/00_Course_Hub/` | A/B/C course map, lesson catalog, dependency and artifact registers, path/numbering map, glossary, handovers, and this decision. |
| `Sources/01_Shared/Case_Master/` | Canonical Part C continuation records and explicitly identified simulation policies; upstream A/B originals stay in place and are cited by exact path/version. |
| `Sources/01_Shared/Datasets/` | Shared raw inputs, dictionaries, and frozen versioned snapshots required by C. |
| `Sources/01_Shared/Templates/` | New blank tools used by more than one C lesson; existing suitable A/B tools are reused by link rather than silently replaced. |
| `Sources/01_Shared/Sources/` | Integrated source register and research notes, preserving existing A/B source IDs and adding distinct R6/R7/R8 IDs. |
| `Sources/Part_C_Learning_Library/00_course/` | C guide, learner index, 10-week schedule, integrated readiness, coverage, and bridge navigation. |
| `Sources/Part_C_Learning_Library/01_R6/` | C01–C06 complete lesson folders: negotiation, 30 core hours. |
| `Sources/Part_C_Learning_Library/02_R7/` | C07–C14 complete lesson folders: contracting and implementation, 40 core hours. |
| `Sources/Part_C_Learning_Library/03_R8/` | C15–C20 complete lesson folders: execution, exceptions, and G3, 30 core hours. |
| `Sources/Part_C_Learning_Library/04_G3/` | Fresh integrated assessment and equivalent reassessment, with learner and assessor material separated. |
| `Sources/Part_C_Learning_Library/90_Assessor_Index/` | Separate navigation to matching solutions, supplier role cards, scoring, feedback, and remediation. |
| `Sources/Part_C_Learning_Library/99_Quality_and_Progress/` | Current progress, assumptions, changes, manifest, validation, and exact resume instructions where required. |
| `Learning/Part_C_START_HERE.md` | A study-entry bridge to the canonical Markdown library. This is navigation, not a duplicate set of lessons or a new Office edition. |

Each new lesson uses a complete package: `README.md`, `01_Learner.md`, `02_Practice.md`, populated lesson-specific `03_Inputs` and `04_Templates` where needed, and separate `90_Solutions`. Shared material has one canonical location; lesson folders link to it. Empty folders and empty placeholder files are not deliverables.

## Identity, compatibility, and versions

The actual existing sequence contains 40 lessons. Therefore C01–C20 may also use global aliases L41–L60, or the corresponding numbers 41–60, for cross-course navigation. These aliases do not replace C01–C20, L01–L16, or B01–B24. Existing filenames remain unchanged. The [[Sources/00_Course_Hub/Path_and_Numbering_Map.csv|path and numbering map]] records current paths, retained identities, and any compatibility mappings.

The [[Sources/00_Course_Hub/ABC_Lesson_Catalog.csv|lesson catalog]] uses paths relative to this hub. Existing A/B practice is often embedded in the learner lesson; the catalog links to an actual practice heading where available rather than inventing a separate practice file. C practice and solutions have their own explicit paths. Source-library versions, individual document versions, and learner-attempt states are separate fields and must not be conflated.

Exercise inputs must name their frozen document version and, where applicable, worksheet/table and range. A new C record that intentionally changes a case fact must identify its effective point and upstream basis. A missing upstream original is written as plain text with an explicit status; any usable substitute is labeled `RECONSTRUCTED_FOR_PART_C` and is never represented as the unseen original.

## Separation and evidence limits

Start from learner files and blank tools. Save the attempt before opening the separate matching solutions or supplier role cards. Folder separation supports study order and is not an access-security control.

Part C adds 100 core hours to the verified A/B design totals of 80 + 120, reaching 300 cumulative roadmap hours. It does not establish that any actual learner completed those hours, passed G1/G2/G3, used a real ERP, negotiated with a supplier, or held commitment/payment authority. All Part C commercial actions and approvals remain simulations. New deliverables are English Markdown, suitable CSV data, and useful XLSX tools; no new Word or PDF output is created.
