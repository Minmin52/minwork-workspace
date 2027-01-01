# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "python-docx>=1.1.2",
#   "Pillow>=11.0.0",
# ]
# ///
"""Verify a generated Word (.docx) document for content integrity, placeholders, images, and answer leakage."""

from __future__ import annotations

import argparse
from io import BytesIO
import json
import re
from pathlib import Path

from docx import Document
from PIL import Image


PLACEHOLDER_RE = re.compile(r"\{\{[^}]+\}\}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify generated DOCX document.")
    parser.add_argument("docx", help="Path to .docx file.")
    parser.add_argument("--forbid-text", action="append", default=[], help="Fail if this string appears in document text.")
    parser.add_argument("--require-images", action="store_true", help="Fail if no inline figures are embedded.")
    parser.add_argument("--forbid-image-pattern", action="append", default=[], help="Fail if any embedded image name matches this substring.")
    args = parser.parse_args()

    path = Path(args.docx)
    if not path.is_file():
        raise SystemExit(f"[FAIL] File not found: {path}")

    doc = Document(str(path))
    texts: list[str] = [p.text for p in doc.paragraphs if p.text.strip()]
    table_cells = 0
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                table_cells += 1
                if cell.text.strip():
                    texts.append(cell.text)

    joined = "\n".join(texts)
    errors: list[str] = []
    if len(texts) < 2:
        errors.append("Document contains fewer than 2 non-empty text blocks.")
    for m in PLACEHOLDER_RE.findall(joined):
        errors.append(f"Unresolved placeholder found: {m}.")
    for bad in args.forbid_text:
        if bad in joined:
            errors.append(f"Forbidden text leaked: '{bad}'.")

    images_verified: list[dict[str, object]] = []
    for shp in doc.inline_shapes:
        try:
            doc_pr = shp._inline.docPr
            name = doc_pr.get("name", "")
            descr = doc_pr.get("descr", "")
            for pat in args.forbid_image_pattern:
                if pat.lower() in name.lower() or pat.lower() in descr.lower():
                    errors.append(f"Forbidden image pattern '{pat}' leaked in figure '{name}'.")
            blip = shp._inline.graphic.graphicData.pic.blipFill.blip
            r_id = blip.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
            part = doc.part.related_parts[r_id]
            with Image.open(BytesIO(part.blob)) as im:
                px_w, px_h = im.size
            images_verified.append({"name": name, "px": [px_w, px_h]})
        except Exception as exc:
            errors.append(f"Unreadable inline image: {exc}")

    if args.require_images and not images_verified:
        errors.append("Expected embedded figures (--require-images), found 0.")

    report = {
        "file": str(path),
        "paragraphs": len(doc.paragraphs),
        "tables": len(doc.tables),
        "nonEmptyBlocks": len(texts),
        "tableCells": table_cells,
        "images": len(images_verified),
        "imageDetails": images_verified,
        "errors": errors,
        "status": "PASS" if not errors else "FAIL",
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
