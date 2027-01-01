# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "python-pptx>=1.0.2",
#   "Pillow>=11.0.0",
# ]
# ///
"""Verify a generated PPTX deck for aspect ratio, placeholders, fonts, overflow, images, and notes."""

from __future__ import annotations

import argparse
from io import BytesIO
import json
import re
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


PLACEHOLDER_RE = re.compile(r"\{\{[^}]+\}\}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify generated PPTX deck.")
    parser.add_argument("pptx", help="Path to .pptx file.")
    parser.add_argument("--require-notes", action="store_true", help="Fail if no speaker notes are present.")
    parser.add_argument("--forbid-text", action="append", default=[], help="Fail if this string appears in any slide.")
    parser.add_argument("--edition", choices=["learner", "coach"], default=None, help="Verify edition image separation.")
    parser.add_argument("--min-dpi", type=float, default=150.0, help="Minimum effective DPI for embedded images.")
    args = parser.parse_args()

    path = Path(args.pptx)
    if not path.is_file():
        raise SystemExit(f"[FAIL] File not found: {path}")

    prs = Presentation(str(path))
    width_in = prs.slide_width / 914400
    height_in = prs.slide_height / 914400
    aspect = width_in / height_in if height_in else 0

    errors: list[str] = []
    warnings: list[str] = []
    fonts_used: set[str] = set()
    image_dpi: list[dict[str, object]] = []
    notes_count = 0

    if len(prs.slides) == 0:
        errors.append("Deck contains 0 slides.")
    if abs(aspect - (16 / 9)) > 0.05:
        errors.append(f"Expected 16:9 aspect ratio, got {width_in:.2f}x{height_in:.2f} ({aspect:.2f}).")

    for s_idx, slide in enumerate(prs.slides, start=1):
        slide_texts: list[str] = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                txt = shape.text_frame.text
                slide_texts.append(txt)
                area_sq_in = (shape.width / 914400) * (shape.height / 914400)
                if area_sq_in > 0.2 and len(txt) / area_sq_in > 42:
                    warnings.append(f"Slide {s_idx}: dense text box ({len(txt)} chars in {area_sq_in:.1f} sq in).")
                for p in shape.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.name:
                            fonts_used.add(r.font.name)
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        slide_texts.append(cell.text)
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                img_name = getattr(shape, "name", "") or ""
                if args.edition == "learner" and ("_coach" in img_name.lower() or "coach_only" in img_name.lower()):
                    errors.append(f"Slide {s_idx}: coach image leaked into learner deck: '{img_name}'.")
                try:
                    blob = shape.image.blob
                    with Image.open(BytesIO(blob)) as im:
                        px_w, px_h = im.size
                    in_w = max(0.01, shape.width / 914400)
                    in_h = max(0.01, shape.height / 914400)
                    eff_dpi = round(min(px_w / in_w, px_h / in_h), 1)
                    image_dpi.append({"slide": s_idx, "name": img_name, "px": [px_w, px_h], "effectiveDpi": eff_dpi})
                    if eff_dpi < args.min_dpi:
                        errors.append(f"Slide {s_idx}: image '{img_name}' effective DPI {eff_dpi} < {args.min_dpi}.")
                except Exception as exc:
                    errors.append(f"Slide {s_idx}: unreadable embedded image '{img_name}': {exc}")
        joined = "\n".join(slide_texts)
        for m in PLACEHOLDER_RE.findall(joined):
            errors.append(f"Slide {s_idx}: unresolved placeholder {m}.")
        for bad in args.forbid_text:
            if bad in joined:
                errors.append(f"Slide {s_idx}: forbidden text leaked: '{bad}'.")
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            notes_count += 1

    if args.require_notes and notes_count == 0:
        errors.append("Expected speaker notes in coach edition, found 0 slides with notes.")

    report = {
        "file": str(path),
        "slides": len(prs.slides),
        "dimensionsInches": [round(width_in, 3), round(height_in, 3)],
        "slidesWithNotes": notes_count,
        "fontsUsed": sorted(fonts_used),
        "images": len(image_dpi),
        "imageDpi": image_dpi,
        "warnings": warnings,
        "errors": errors,
        "status": "PASS" if not errors else "FAIL",
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
