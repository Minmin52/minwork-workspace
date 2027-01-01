"""Scaffold a Quick Single File or Full Lesson Package directory under D:\\Workspace\\local\\coach-studio."""

from __future__ import annotations

import argparse
from datetime import date
import json
from pathlib import Path


DEFAULT_OUTPUT_ROOT = Path(r"D:\Workspace\local\coach-studio")


def write_if_missing(path: Path, content: str, force: bool) -> bool:
    if path.exists() and not force:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a coach-studio deliverable directory.")
    parser.add_argument("--mode", choices=["quick", "package"], required=True)
    parser.add_argument("--slug", required=True, help="Short lowercase hyphenated slug.")
    parser.add_argument("--course", default="general", help="Course/domain folder (for package mode).")
    parser.add_argument("--title", default="", help="Human-readable lesson or deliverable title.")
    parser.add_argument("--audience", default="TBD", help="Target learners.")
    parser.add_argument("--duration", default="TBD", help="Estimated session duration.")
    parser.add_argument("--root", default=str(DEFAULT_OUTPUT_ROOT), help="Output root directory.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing scaffold files.")
    args = parser.parse_args()

    root = Path(args.root)
    today = date.today().isoformat()
    title = args.title or args.slug

    if args.mode == "quick":
        target = root / "quick" / f"{today}_{args.slug}"
        target.mkdir(parents=True, exist_ok=True)
    else:
        target = root / "packages" / args.course / args.slug
        (target / "learner").mkdir(parents=True, exist_ok=True)
        (target / "coach").mkdir(parents=True, exist_ok=True)

    brief = "\n".join([
        f"# Brief: {title}",
        "",
        f"- **Mode:** `{args.mode}`",
        f"- **Created:** {today}",
        f"- **Audience:** {args.audience}",
        f"- **Duration:** {args.duration}",
        "- **Language:** English by default. Use Vietnamese only if the user explicitly requests it for this deliverable.",
        "",
        "## Learning Objective",
        "",
        "*(State 1–3 observable outcomes learners can demonstrate after this session.)*",
        "",
        "## Planned Deliverables",
        "",
        "- [ ] Deck (`.pptx` / HTML slides)",
        "- [ ] Handout / Guide (`.docx`)",
        "- [ ] Practice Workbook (`.xlsx`)",
        "- [ ] Visual Diagram (HTML/SVG/PNG)",
        "",
    ])

    prov = {
        "schemaVersion": 1,
        "package": target.name,
        "mode": args.mode,
        "created": today,
        "sources": [],
    }
    sources_md = "\n".join([
        f"# Sources & Provenance — {target.name}",
        "",
        "| ID | Type | Title | Reference / Revision | Section / Range | Data Status |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
        "| - | - | *(Use record_provenance.py to add sources)* | - | - | - |",
        "",
    ])

    write_if_missing(target / "brief.md", brief, args.force)
    write_if_missing(target / "provenance.json", json.dumps(prov, ensure_ascii=False, indent=2) + "\n", args.force)
    write_if_missing(target / "SOURCES.md", sources_md, args.force)
    print(f"[OK] Scaffolded {args.mode} directory: {target}")


if __name__ == "__main__":
    main()
