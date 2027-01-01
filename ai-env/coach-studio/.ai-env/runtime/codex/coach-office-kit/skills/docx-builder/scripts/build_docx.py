# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "python-docx>=1.1.2",
# ]
# ///
"""Build Editorial-styled Word (.docx) teaching documents from a JSON spec."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor


DEFAULT_THEME: dict[str, Any] = {
    "colors": {
        "paper": "#FAF9F6",
        "surface": "#FFFFFF",
        "surfaceAlt": "#F1EFEA",
        "navy": "#1B365D",
        "navyTint": "#EAF0F8",
        "accent": "#B34A1C",
        "accentTint": "#FDF2EC",
        "ink": "#1E293B",
        "muted": "#475569",
        "soft": "#64748B",
        "border": "#CBD5E1",
        "info": "#1B365D",
        "infoTint": "#EAF0F8",
        "success": "#1E6B52",
        "successTint": "#ECF7F2",
        "warning": "#9A5B00",
        "warningTint": "#FEF6E7",
        "danger": "#9B2C2C",
        "dangerTint": "#FDECEC",
    },
    "fonts": {
        "officeHeading": "Segoe UI Semibold",
        "officeBody": "Segoe UI",
        "officeMono": "Cascadia Mono",
    },
    "docx": {
        "pageWidthInches": 8.27,
        "pageHeightInches": 11.69,
        "marginInches": 0.85,
    },
}


def hex_no_hash(c: str) -> str:
    return c.lstrip("#").upper()


def rgb(c: str) -> RGBColor:
    h = hex_no_hash(c)
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def resolve_theme(theme_path: str | None) -> dict[str, Any]:
    if theme_path:
        return json.loads(Path(theme_path).read_text(encoding="utf-8"))
    for candidate in (
        Path.cwd() / "theme" / "editorial-clean.json",
        Path(__file__).resolve().parents[5] / "theme" / "editorial-clean.json",
    ):
        if candidate.is_file():
            return json.loads(candidate.read_text(encoding="utf-8"))
    return DEFAULT_THEME


def set_cell_shading(cell: Any, fill_hex: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_no_hash(fill_hex)}"/>')
    tc_pr.append(shd)


def set_cell_margins(cell: Any, top: int = 100, bottom: int = 100, left: int = 140, right: int = 140) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def set_cell_borders(cell: Any, left_color: str | None = None, left_sz: int = 24, other_color: str = "CBD5E1", other_sz: int = 4) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{side}")
        if side == "left" and left_color:
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), str(left_sz))
            el.set(qn("w:color"), hex_no_hash(left_color))
        elif other_color:
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), str(other_sz))
            el.set(qn("w:color"), hex_no_hash(other_color))
        else:
            el.set(qn("w:val"), "none")
        borders.append(el)
    tc_pr.append(borders)


def add_page_number_field(paragraph: Any, font_name: str, color_hex: str) -> None:
    run = paragraph.add_run()
    run.font.name = font_name
    run.font.size = Pt(8.5)
    run.font.color.rgb = rgb(color_hex)
    fld_begin = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    instr = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    fld_sep = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>')
    fld_end = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(fld_end)


def set_run_font(run: Any, font_name: str, size_pt: float, color_hex: str, bold: bool = False, italic: bool = False) -> None:
    run.font.name = font_name
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), font_name)
    run.font.size = Pt(size_pt)
    run.font.color.rgb = rgb(color_hex)
    run.font.bold = bold
    run.font.italic = italic


def build_doc(spec: dict[str, Any], theme: dict[str, Any], out_path: Path, edition: str) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    d_cfg = theme["docx"]
    meta = spec.get("meta", {})

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(d_cfg["pageWidthInches"])
    sec.page_height = Inches(d_cfg["pageHeightInches"])
    m = Inches(d_cfg["marginInches"])
    sec.left_margin = m
    sec.right_margin = m
    sec.top_margin = Inches(0.8)
    sec.bottom_margin = Inches(0.75)

    # Configure default Normal style
    normal = doc.styles["Normal"]
    normal.font.name = f["officeBody"]
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = rgb(c["ink"])

    # Running Header & Footer
    edition_label = "COACH EDITION" if edition == "coach" else "LEARNER EDITION"
    hdr = sec.header.paragraphs[0]
    hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hdr.add_run(f"{meta.get('header', meta.get('title', 'coach-studio'))}  |  {edition_label}")
    set_run_font(hr, f["officeBody"], 8.5, c["soft"])

    ftr = sec.footer.paragraphs[0]
    ftr.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fr = ftr.add_run(f"{meta.get('footer', 'coach-studio')}    •    Page ")
    set_run_font(fr, f["officeBody"], 8.5, c["soft"])
    add_page_number_field(ftr, f["officeBody"], c["soft"])

    # Title Banner
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = banner.cell(0, 0)
    set_cell_shading(cell, c["navy"])
    set_cell_margins(cell, top=220, bottom=220, left=260, right=260)
    set_cell_borders(cell, left_color=c["accent"], left_sz=42, other_color=c["navy"], other_sz=0)

    p_eye = cell.paragraphs[0]
    p_eye.paragraph_format.space_after = Pt(4)
    eyebrow_txt = f"{meta.get('eyebrow', 'COACH-STUDIO')}  •  {edition_label}"
    set_run_font(p_eye.add_run(eyebrow_txt.upper()), f["officeBody"], 8.5, "#F4B193", bold=True)

    p_title = cell.add_paragraph()
    p_title.paragraph_format.space_after = Pt(4)
    set_run_font(p_title.add_run(meta.get("title", "Document")), f["officeHeading"], 20, "#FFFFFF", bold=True)

    if meta.get("subtitle"):
        p_sub = cell.add_paragraph()
        p_sub.paragraph_format.space_after = Pt(0)
        set_run_font(p_sub.add_run(meta["subtitle"]), f["officeBody"], 11, "#DCE6F2")

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(6)

    variant_map = {
        "info": (c["info"], c["infoTint"]),
        "tip": (c["success"], c["successTint"]),
        "exercise": (c["accent"], c["accentTint"]),
        "caution": (c["warning"], c["warningTint"]),
        "danger": (c["danger"], c["dangerTint"]),
        "answer": (c["success"], c["successTint"]),
    }

    sections = spec.get("sections", [])
    emitted = 0
    for block in sections:
        if edition != "coach" and block.get("coach_only", False):
            continue
        btype = block.get("type", "paragraph")
        emitted += 1

        if btype == "heading":
            level = int(block.get("level", 1))
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            color = c["navy"] if level == 1 else c["accent"] if level == 2 else c["ink"]
            size = 15 if level == 1 else 12.5 if level == 2 else 11
            set_run_font(p.add_run(block.get("text", "")), f["officeHeading"], size, color, bold=True)
            if level == 1:
                p_pr = p._p.get_or_add_pPr()
                p_bdr = parse_xml(
                    f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="3" w:color="{hex_no_hash(c["border"])}"/></w:pBdr>'
                )
                p_pr.append(p_bdr)

        elif btype == "paragraph":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.2
            set_run_font(p.add_run(block.get("text", "")), f["officeBody"], 10.5, c["ink"], bold=bool(block.get("bold")), italic=bool(block.get("italic")))

        elif btype in ("bullets", "numbered"):
            for i, item in enumerate(block.get("items", []), start=1):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.28)
                p.paragraph_format.first_line_indent = Inches(-0.16)
                p.paragraph_format.space_after = Pt(3.5)
                p.paragraph_format.line_spacing = 1.18
                prefix = f"{i}. " if btype == "numbered" else "▪  "
                set_run_font(p.add_run(prefix), f["officeHeading"], 10, c["accent"], bold=True)
                set_run_font(p.add_run(str(item)), f["officeBody"], 10.2, c["ink"])

        elif btype == "callout":
            variant = block.get("variant", "info")
            accent_hex, tint_hex = variant_map.get(variant, variant_map["info"])
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tc = tbl.cell(0, 0)
            set_cell_shading(tc, tint_hex)
            set_cell_margins(tc, top=110, bottom=110, left=180, right=160)
            set_cell_borders(tc, left_color=accent_hex, left_sz=28, other_color=tint_hex, other_sz=0)
            p0 = tc.paragraphs[0]
            p0.paragraph_format.space_after = Pt(3)
            label = block.get("title", variant.upper())
            if block.get("coach_only"):
                label = f"[COACH ONLY] {label}"
            set_run_font(p0.add_run(label), f["officeHeading"], 10, accent_hex, bold=True)
            p1 = tc.add_paragraph()
            p1.paragraph_format.space_after = Pt(0)
            p1.paragraph_format.line_spacing = 1.18
            set_run_font(p1.add_run(block.get("text", "")), f["officeBody"], 10, c["ink"])
            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(4)

        elif btype == "code":
            tbl = doc.add_table(rows=1, cols=1)
            tc = tbl.cell(0, 0)
            set_cell_shading(tc, c["surfaceAlt"])
            set_cell_margins(tc, top=100, bottom=100, left=150, right=150)
            set_cell_borders(tc, left_color=c["navy"], left_sz=12, other_color=c["border"], other_sz=4)
            p0 = tc.paragraphs[0]
            p0.paragraph_format.space_after = Pt(0)
            set_run_font(p0.add_run(block.get("text", "")), f["officeMono"], 9.2, c["ink"])
            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(4)

        elif btype in ("table", "rubric"):
            if block.get("title"):
                tp = doc.add_paragraph()
                tp.paragraph_format.space_before = Pt(8)
                tp.paragraph_format.space_after = Pt(3)
                tp.paragraph_format.keep_with_next = True
                lbl = f"[COACH ONLY] {block['title']}" if block.get("coach_only") else block["title"]
                set_run_font(tp.add_run(lbl), f["officeHeading"], 11, c["navy"], bold=True)
            headers = block.get("headers") or []
            if btype == "rubric" and not headers:
                headers = (
                    ["Tiêu chí", "Đạt yêu cầu", "Cần cải thiện", "Trọng số"]
                    if meta.get("language") == "vi"
                    else ["Criterion", "Meets requirements", "Needs improvement", "Weight"]
                )
            rows = block.get("rows", [])
            blank_cols = set(block.get("blank_columns_in_learner", [])) if edition == "learner" else set()
            if headers:
                tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                for ci, h_txt in enumerate(headers):
                    tc = tbl.cell(0, ci)
                    set_cell_shading(tc, c["navy"])
                    set_cell_margins(tc, top=90, bottom=90, left=120, right=120)
                    set_cell_borders(tc, other_color=c["navy"], other_sz=4)
                    p = tc.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    set_run_font(p.add_run(str(h_txt)), f["officeHeading"], 9.5, "#FFFFFF", bold=True)
                for ri, row in enumerate(rows, start=1):
                    bg = c["surface"] if ri % 2 == 1 else c["paper"]
                    for ci in range(len(headers)):
                        tc = tbl.cell(ri, ci)
                        val = "" if ci in blank_cols else (str(row[ci]) if ci < len(row) else "")
                        set_cell_shading(tc, "#FEF9E7" if ci in blank_cols else bg)
                        set_cell_margins(tc, top=80, bottom=80, left=120, right=120)
                        set_cell_borders(tc, other_color=c["border"], other_sz=4)
                        p = tc.paragraphs[0]
                        p.paragraph_format.space_after = Pt(0)
                        if ci in blank_cols:
                            p.paragraph_format.space_after = Pt(14)
                        set_run_font(p.add_run(val), f["officeBody"], 9.5, c["ink"], bold=(ci == 0))
                sp = doc.add_paragraph()
                sp.paragraph_format.space_after = Pt(4)

        elif btype == "figure":
            img_ref = block.get("image")
            if isinstance(img_ref, dict):
                raw_path = img_ref.get(edition) or img_ref.get("path")
            else:
                raw_path = block.get(f"{edition}_path") or block.get("path") or img_ref
            if raw_path:
                img_path = Path(str(raw_path))
                if not img_path.is_file():
                    raise FileNotFoundError(f"DOCX figure image not found: {img_path}")
                max_w = float(d_cfg["pageWidthInches"]) - 2.0 * float(d_cfg["marginInches"])
                fig_w = min(float(block.get("width_inches", max_w)), max_w)
                fp = doc.add_paragraph()
                fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                fp.paragraph_format.space_before = Pt(8)
                fp.paragraph_format.space_after = Pt(3)
                fp.paragraph_format.keep_with_next = True
                run = fp.add_run()
                shape = run.add_picture(str(img_path), width=Inches(fig_w))
                # Store source basename inside docPr descr/name for edition leak auditing
                try:
                    c_nv_pr = shape._inline.docPr
                    c_nv_pr.set("name", img_path.name)
                    c_nv_pr.set("descr", str(block.get("alt_text") or img_path.name))
                except Exception:
                    pass
                caption = block.get("caption")
                if caption:
                    cp = doc.add_paragraph()
                    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    cp.paragraph_format.space_after = Pt(2)
                    set_run_font(cp.add_run(str(caption)), f["officeBody"], 8.5, c["muted"], italic=True)
                src_note = block.get("source_note")
                if src_note:
                    np = doc.add_paragraph()
                    np.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    np.paragraph_format.space_after = Pt(8)
                    set_run_font(np.add_run(str(src_note)), f["officeMono"], 7.5, c["soft"])

        elif btype == "page_break":
            doc.add_page_break()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))
    print(f"[OK] Wrote {edition} DOCX ({emitted} blocks): {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Editorial Word (.docx) documents from JSON spec.")
    parser.add_argument("--spec", required=True, help="Path to JSON document specification.")
    parser.add_argument("--out", required=True, help="Output .docx file path or directory.")
    parser.add_argument("--edition", choices=["learner", "coach", "both"], default="both")
    parser.add_argument("--theme", help="Optional path to editorial-clean.json.")
    parser.add_argument("--split-dirs", action="store_true", help="Write into <out>/learner and <out>/coach subdirectories.")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    theme = resolve_theme(args.theme)
    slug = spec.get("meta", {}).get("slug", "Document")
    out = Path(args.out)

    editions = ["learner", "coach"] if args.edition == "both" else [args.edition]
    for ed in editions:
        if out.suffix.lower() == ".docx" and len(editions) == 1:
            target = out
        else:
            label = "Handout" if ed == "learner" else "Coach_Guide"
            base_dir = out / ed if args.split_dirs else out
            target = base_dir / f"{slug}_{label}.docx"
        build_doc(spec, theme, target, ed)


if __name__ == "__main__":
    main()
