# `coach-studio` Local Deliverables Root (Syncthing P2P)

This folder stores generated teaching deliverables, lesson packages, and temporary source caches. It is synchronized P2P between `vanvu` and `oaoa` via Syncthing — **never committed to Git**.

## Directory Layout

- `quick/YYYY-MM-DD_<topic-slug>/` — Single-file deliverables with a lightweight `SOURCES.md`.
- `packages/<course-or-domain>/<lesson-slug>/` — Full lesson packages containing `brief.md`, `provenance.json`, `SOURCES.md`, `learner/`, and `coach/`.
- `sources-cache/` — Temporary MarkItDown / Defuddle outputs and YouTube transcripts used during active drafting. Clean up temporary cache files when finished.
