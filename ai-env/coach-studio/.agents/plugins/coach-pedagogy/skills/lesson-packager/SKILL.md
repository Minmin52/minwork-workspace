---
name: lesson-packager
description: Scaffold and orchestrate Quick Single File deliverables or Full Lesson Packages (learner/ vs coach/ separation, brief.md, provenance.json, SOURCES.md) under D:\Workspace\local\coach-studio. Apply ASD-STE100 structural clarity and verify every generated artifact before delivery.
---

# Lesson Packager (`lesson-packager`)

Turn harvested source material into reusable, classroom-ready coaching packages under `D:\Workspace\local\coach-studio\`.

## Choose the Right Mode

1. **Quick Single File** (`--mode quick`)
   - Path: `D:\Workspace\local\coach-studio\quick\YYYY-MM-DD_<slug>\`
   - Use for one-off slides, handouts, spreadsheets, or explanations.
2. **Full Lesson Package** (`--mode package`)
   - Path: `D:\Workspace\local\coach-studio\packages\<course>\<lesson-slug>\`
   - Creates `brief.md`, `provenance.json`, `SOURCES.md`, `learner/`, and `coach/`.
   - Use when building reusable lessons, workshops, or graded practice exercises.

## Scaffolding Command

```powershell
python plugins/coach-pedagogy/skills/lesson-packager/scripts/init_package.py `
  --mode package `
  --course "<course-slug>" `
  --slug "<lesson-slug>" `
  --title "<Lesson Title>" `
  --audience "<Target Audience>" `
  --duration "60 min"
```

## Authoring Standards

- Confirm the question/decision, target audience, observable objective, and requested output formats.
- Write all deliverables in English by default, even when the user writes in Vietnamese. Use Vietnamese only when the user explicitly requests it for a deliverable. Apply that request only to the specified content.
- Follow ASD-STE100. Use active voice, simple tenses, and short sentences. Use lists for three or more steps.
- Keep `learner/` completely free of coach-only solutions, speaker notes, private role cards, and rubrics.
- Label simulated examples `[SIMULATED DATA]`. Translate the label only for explicitly requested translations.
- Run every applicable validator (`verify_pptx.py`, `verify_docx.py`, `verify_xlsx.py`) and complete [references/pedagogy-checklist.md](./references/pedagogy-checklist.md) before reporting done.
