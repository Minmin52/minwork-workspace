# Pre-Delivery Pedagogy & QA Checklist

- [ ] **Audience & Objective:** `brief.md` states target audience, timebox, observable learning objective, and required submission/output.
- [ ] **Provenance Complete:** Every factual claim traces to an entry in `provenance.json` / `SOURCES.md` (repo + commit SHA + path, URL, or YouTube `[MM:SS]`).
- [ ] **Language:** Check all text, including labels, notes, and controls. Use English unless the user explicitly requests a translation.
- [ ] **Simulated Data:** Label synthetic numbers `[SIMULATED DATA]`. Translate the label only for explicitly requested translations.
- [ ] **Learner / Coach Separation:** No answer keys, facilitator notes, or scoring rubrics leaked into `learner/` files.
- [ ] **Clarity (ASD-STE100):** Explanations use active voice, simple structure, clear definitions, and consistent terms (with English lookup terms where appropriate).
- [ ] **Visual & Font Consistency:** Uses Editorial Navy (`#1B365D`) / Terracotta (`#B34A1C`) palette and Vietnamese-diacritic-safe fonts (`Segoe UI`, `Be Vietnam Pro`, `Cascadia Mono`, `Geist`, `Noto Serif`).
- [ ] **Excel Live Formulas:** `verify_xlsx.py` confirms calculated cells use `=` formulas, zero error literals, and Learner blank cells match Coach formulas.
- [ ] **Office & Deck Checks:** `verify_pptx.py` and `verify_docx.py` pass with zero unresolved `{{...}}` placeholders and expected speaker notes in Coach decks.
- [ ] **Clean Storage:** Deliverables live under `D:\Workspace\local\coach-studio\`; temporary files in `sources-cache\` are cleaned up; source repos remain untouched.
