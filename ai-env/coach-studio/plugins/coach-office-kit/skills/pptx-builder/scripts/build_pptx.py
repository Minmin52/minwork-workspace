# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "python-pptx>=1.0.2",
#   "Pillow>=11.0.0",
# ]
# ///
"""Build Editorial-styled 16:9 PowerPoint (.pptx) decks from a JSON spec."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


DEFAULT_THEME: dict[str, Any] = {
    "colors": {
        "paper": "#FAF9F6",
        "surface": "#FFFFFF",
        "surfaceAlt": "#F1EFEA",
        "navy": "#1B365D",
        "navyDark": "#102440",
        "navyTint": "#EAF0F8",
        "accent": "#B34A1C",
        "accentTint": "#FDF2EC",
        "ink": "#1E293B",
        "muted": "#475569",
        "soft": "#64748B",
        "border": "#CBD5E1",
        "borderSubtle": "#E2E8F0",
    },
    "fonts": {
        "officeHeading": "Segoe UI Semibold",
        "officeBody": "Segoe UI",
        "officeMono": "Cascadia Mono",
    },
    "pptx": {
        "widthInches": 13.333,
        "heightInches": 7.5,
        "marginLeft": 0.65,
        "marginRight": 0.65,
        "marginTop": 0.45,
        "marginBottom": 0.5,
    },
}


def rgb(hex_color: str) -> RGBColor:
    h = hex_color.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def resolve_theme(theme_path: str | None) -> dict[str, Any]:
    if theme_path:
        return json.loads(Path(theme_path).read_text(encoding="utf-8"))
    candidates = [
        Path.cwd() / "theme" / "editorial-clean.json",
        Path(__file__).resolve().parents[5] / "theme" / "editorial-clean.json",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return json.loads(candidate.read_text(encoding="utf-8"))
    return DEFAULT_THEME


def set_slide_bg(slide: Any, hex_color: str) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(hex_color)


def add_rect(
    slide: Any,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_hex: str | None = None,
    line_hex: str | None = None,
    line_pt: float = 0.75,
    rounded: bool = False,
) -> Any:
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and shape.adjustments:
        shape.adjustments[0] = 0.04
    if fill_hex:
        shape.fill.solid()
        shape.fill.fore_color.rgb = rgb(fill_hex)
    else:
        shape.fill.background()
    if line_hex:
        shape.line.color.rgb = rgb(line_hex)
        shape.line.width = Pt(line_pt)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_textbox(
    slide: Any,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    font_name: str,
    font_size: float,
    color_hex: str,
    bold: bool = False,
    italic: bool = False,
    align: Any = PP_ALIGN.LEFT,
    valign: Any = MSO_ANCHOR.TOP,
    line_spacing: float = 1.15,
) -> Any:
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.color.rgb = rgb(color_hex)
    run.font.bold = bold
    run.font.italic = italic
    return box


def add_bullets(
    slide: Any,
    left: float,
    top: float,
    width: float,
    height: float,
    items: list[str],
    font_name: str,
    font_size: float,
    color_hex: str,
    bullet_hex: str,
    space_after: float = 8,
) -> Any:
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, text in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.2
        b = p.add_run()
        b.text = "▪  "
        b.font.name = font_name
        b.font.size = Pt(font_size)
        b.font.bold = True
        b.font.color.rgb = rgb(bullet_hex)
        r = p.add_run()
        r.text = text
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.color.rgb = rgb(color_hex)
    return box


def add_chrome(
    slide: Any,
    meta: dict[str, Any],
    spec: dict[str, Any],
    theme: dict[str, Any],
    slide_no: int,
    total_slides: int,
    edition: str,
) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    w = theme["pptx"]["widthInches"]
    h = theme["pptx"]["heightInches"]
    ml = theme["pptx"]["marginLeft"]
    mr = theme["pptx"]["marginRight"]
    content_w = w - ml - mr

    # Top slim structural navy bar + compact 10% focal accent tick
    add_rect(slide, 0, 0, w, 0.07, fill_hex=c["navy"])
    add_rect(slide, 0, 0, 1.2, 0.07, fill_hex=c["accent"])

    eyebrow = spec.get("eyebrow") or meta.get("eyebrow") or ""
    is_coach_only = bool(spec.get("coach_only"))
    if is_coach_only:
        eyebrow = f"COACH ONLY • {eyebrow}".strip(" •")
    if eyebrow:
        eyebrow_color = c["accent"] if is_coach_only else c["muted"]
        add_textbox(slide, ml, 0.24, content_w - 1.5, 0.28, eyebrow.upper(), f["officeBody"], 9.5, eyebrow_color, bold=True)

    add_textbox(slide, ml, 0.48, content_w, 0.62, spec.get("title", ""), f["officeHeading"], 24, c["navy"], bold=True)
    add_rect(slide, ml, 1.12, content_w, 0.02, fill_hex=c["border"])

    # Footer hairline & provenance metadata
    add_rect(slide, ml, h - 0.48, content_w, 0.015, fill_hex=c["borderSubtle"])
    footer_text = meta.get("footer", "coach-studio")
    edition_label = "COACH EDITION" if edition == "coach" else "LEARNER EDITION"
    add_textbox(slide, ml, h - 0.42, content_w - 2.6, 0.28, f"{footer_text}  |  {edition_label}", f["officeBody"], 8.5, c["soft"])
    add_textbox(
        slide,
        w - mr - 1.5,
        h - 0.42,
        1.5,
        0.28,
        f"{slide_no} / {total_slides}",
        f["officeMono"],
        8.5,
        c["muted"],
        align=PP_ALIGN.RIGHT,
    )


def resolve_edition_asset(asset: Any, edition: str) -> Path | None:
    if not asset:
        return None
    if isinstance(asset, str):
        return Path(asset)
    if isinstance(asset, dict):
        chosen = asset.get(edition) or asset.get("path") or asset.get("default")
        return Path(chosen) if chosen else None
    return None


def add_picture_fitted(
    slide: Any,
    image_path: Path,
    left: float,
    top: float,
    max_w: float,
    max_h: float,
) -> Any:
    if not image_path.is_file():
        raise FileNotFoundError(f"Slide image not found: {image_path}")
    with Image.open(image_path) as im:
        img_w, img_h = im.size
    if img_w <= 0 or img_h <= 0:
        raise ValueError(f"Invalid image dimensions for {image_path}: {img_w}x{img_h}")
    scale = min(max_w / img_w, max_h / img_h)
    draw_w = img_w * scale
    draw_h = img_h * scale
    x = left + (max_w - draw_w) / 2
    y = top + (max_h - draw_h) / 2
    pic = slide.shapes.add_picture(str(image_path), Inches(x), Inches(y), width=Inches(draw_w), height=Inches(draw_h))
    pic.name = image_path.name
    return pic


def render_cover(slide: Any, spec: dict[str, Any], meta: dict[str, Any], theme: dict[str, Any], edition: str) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    w = theme["pptx"]["widthInches"]
    h = theme["pptx"]["heightInches"]
    set_slide_bg(slide, c["navy"])
    add_rect(slide, 0, 0, 0.28, h, fill_hex=c["accent"])
    add_rect(slide, 0.28, h - 0.85, w - 0.28, 0.85, fill_hex=c["navyDark"])

    hero_path = resolve_edition_asset(spec.get("hero_image"), edition)
    text_w = 6.2 if hero_path else 11.2
    sub_w = 6.0 if hero_path else 10.6

    eyebrow = spec.get("eyebrow") or meta.get("eyebrow") or "COACH-STUDIO"
    add_textbox(slide, 0.9, 1.45, text_w, 0.4, eyebrow.upper(), f["officeBody"], 11, "#F4B193", bold=True)
    title_size = 34 if hero_path else 38
    add_textbox(slide, 0.9, 1.95, text_w, 1.75, spec.get("title", meta.get("title", "")), f["officeHeading"], title_size, "#FFFFFF", bold=True, line_spacing=1.12)
    subtitle = spec.get("subtitle", meta.get("subtitle", ""))
    if subtitle:
        add_textbox(slide, 0.9, 3.85, sub_w, 1.0, subtitle, f["officeBody"], 16 if hero_path else 18, "#DCE6F2", line_spacing=1.25)

    if hero_path:
        add_rect(slide, 7.42, 1.28, 5.28, 4.42, fill_hex=c["navyDark"], line_hex="#5A77A0", line_pt=1.0, rounded=True)
        add_picture_fitted(slide, hero_path, 7.56, 1.42, 5.0, 4.14)

    tags = list(spec.get("tags", []))
    if meta.get("language") == "vi":
        tags.append("Bản Giảng viên (Coach)" if edition == "coach" else "Bản Học viên (Learner)")
    else:
        tags.append("Coach edition" if edition == "coach" else "Learner edition")
    tx = 0.9
    max_tx = 7.1 if hero_path else 12.2
    for tag in tags[:4]:
        tw = max(1.5, min(3.2, len(tag) * 0.11 + 0.5))
        if tx + tw > max_tx:
            break
        pill = add_rect(slide, tx, 5.15, tw, 0.42, fill_hex=c["navyDark"], line_hex="#5A77A0", line_pt=1.0, rounded=True)
        pill.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = pill.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = tag
        r.font.name = f["officeBody"]
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(0xF1, 0xF5, 0xF9)
        tx += tw + 0.2

    footer_line = f"{meta.get('date', '')}  •  {meta.get('footer', 'coach-studio')}".strip(" •")
    add_textbox(slide, 0.9, h - 0.58, 11.5, 0.32, footer_line, f["officeBody"], 10, "#B8C7DC")


def render_objectives(slide: Any, spec: dict[str, Any], theme: dict[str, Any]) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    items = spec.get("items", [])
    y = 1.55
    gap = 0.28
    avail_h = 5.0
    card_h = min(1.25, (avail_h - gap * max(0, len(items) - 1)) / max(1, len(items)))
    for item in items:
        is_focal = bool(item.get("focal"))
        badge_color = c["accent"] if is_focal else c["navy"]
        add_rect(slide, 0.65, y, 12.03, card_h, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
        badge = add_rect(slide, 0.9, y + (card_h - 0.58) / 2, 0.72, 0.58, fill_hex=badge_color, rounded=True)
        badge.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = badge.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = str(item.get("label", "•"))
        r.font.name = f["officeMono"]
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        add_textbox(slide, 1.85, y + 0.16, 10.4, 0.38, item.get("heading", ""), f["officeHeading"], 16, c["navy"], bold=True)
        add_textbox(slide, 1.85, y + 0.54, 10.4, max(0.35, card_h - 0.65), item.get("detail", ""), f["officeBody"], 13, c["ink"])
        y += card_h + gap


def render_two_column(slide: Any, spec: dict[str, Any], theme: dict[str, Any]) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    col_w = 5.82
    has_callout = bool(spec.get("callout"))
    box_h = 4.25 if has_callout else 5.15
    for idx, side in enumerate(("left", "right")):
        data = spec.get(side, {})
        x = 0.65 + idx * (col_w + 0.39)
        if data.get("focal") and not has_callout:
            top_color = c["accent"]
        else:
            top_color = c["muted"] if idx == 0 else c["navy"]
        add_rect(slide, x, 1.48, col_w, box_h, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
        add_rect(slide, x, 1.48, col_w, 0.08, fill_hex=top_color)
        add_textbox(slide, x + 0.28, 1.72, col_w - 0.56, 0.45, data.get("heading", ""), f["officeHeading"], 17, top_color, bold=True)
        add_bullets(slide, x + 0.28, 2.28, col_w - 0.56, box_h - 1.0, data.get("bullets", []), f["officeBody"], 13.5, c["ink"], top_color)
    if has_callout:
        add_rect(slide, 0.65, 5.98, 12.03, 0.72, fill_hex=c["accentTint"], line_hex=c["border"], line_pt=0.75, rounded=True)
        add_rect(slide, 0.65, 5.98, 0.1, 0.72, fill_hex=c["accent"])
        add_textbox(
            slide, 0.92, 6.08, 11.5, 0.52, spec["callout"], f["officeHeading"], 13.5, c["navy"], bold=True, valign=MSO_ANCHOR.MIDDLE
        )


def render_cards(slide: Any, spec: dict[str, Any], theme: dict[str, Any]) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    cards = spec.get("cards", [])
    n = max(1, len(cards))
    cols = 2 if n == 4 else min(3, n)
    rows = (n + cols - 1) // cols
    total_w = 12.03
    total_h = 5.05
    gx, gy = 0.35, 0.3
    cw = (total_w - gx * (cols - 1)) / cols
    ch = (total_h - gy * (rows - 1)) / rows
    for i, card in enumerate(cards):
        col = i % cols
        row = i // cols
        x = 0.65 + col * (cw + gx)
        y = 1.52 + row * (ch + gy)
        accent_bar = c["accent"] if card.get("focal") else c["navy"]
        add_rect(slide, x, y, cw, ch, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
        add_rect(slide, x, y, cw, 0.08, fill_hex=accent_bar)
        badge_txt = str(card.get("badge", f"0{i + 1}"))
        add_textbox(slide, x + 0.28, y + 0.22, cw - 0.56, 0.35, badge_txt.upper(), f["officeMono"], 11, accent_bar, bold=True)
        add_textbox(slide, x + 0.28, y + 0.55, cw - 0.56, 0.48, card.get("title", ""), f["officeHeading"], 17, c["navy"], bold=True)
        add_textbox(slide, x + 0.28, y + 1.08, cw - 0.56, ch - 1.28, card.get("body", ""), f["officeBody"], 13, c["ink"], line_spacing=1.22)


def render_table(slide: Any, spec: dict[str, Any], theme: dict[str, Any]) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    headers = spec.get("headers", [])
    rows = spec.get("rows", [])
    if not headers:
        return
    n_rows = len(rows) + 1
    n_cols = len(headers)
    table_h = min(4.65, max(1.4, n_rows * 0.58))
    tbl_shape = slide.shapes.add_table(n_rows, n_cols, Inches(0.65), Inches(1.58), Inches(12.03), Inches(table_h))
    tbl = tbl_shape.table
    for ci, header in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(c["navy"])
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
        r = p.add_run()
        r.text = str(header)
        r.font.name = f["officeHeading"]
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for ri, row in enumerate(rows, start=1):
        bg = c["surface"] if ri % 2 == 1 else c["surfaceAlt"]
        is_highlight = isinstance(row, dict)
        values = row.get("cells", []) if is_highlight else row
        if is_highlight and row.get("highlight"):
            bg = c["accentTint"]
        for ci in range(n_cols):
            val = values[ci] if ci < len(values) else ""
            cell = tbl.cell(ri, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(bg)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.RIGHT
            r = p.add_run()
            r.text = str(val)
            r.font.name = f["officeHeading"] if (ci == 0 or (is_highlight and row.get("highlight"))) else f["officeBody"]
            r.font.size = Pt(12)
            r.font.bold = bool(is_highlight and row.get("highlight"))
            r.font.color.rgb = rgb(c["navy"] if (is_highlight and row.get("highlight")) else c["ink"])
    if spec.get("note"):
        add_textbox(slide, 0.65, 1.72 + table_h, 12.03, 0.45, spec["note"], f["officeBody"], 11, c["muted"], italic=True)


def render_worked_example(slide: Any, spec: dict[str, Any], theme: dict[str, Any]) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    y = 1.52
    if spec.get("formula"):
        add_rect(slide, 0.65, y, 12.03, 0.78, fill_hex=c["navyTint"], line_hex=c["navy"], line_pt=1.0, rounded=True)
        add_textbox(
            slide, 0.9, y + 0.08, 11.5, 0.62, spec["formula"], f["officeMono"], 14, c["navy"], bold=True, valign=MSO_ANCHOR.MIDDLE
        )
        y += 1.05
    steps = spec.get("steps", [])
    step_h = min(1.1, (6.55 - y - 0.22 * max(0, len(steps) - 1)) / max(1, len(steps)))
    for idx, st in enumerate(steps, start=1):
        step_color = c["accent"] if st.get("focal") else c["navy"]
        add_rect(slide, 0.65, y, 12.03, step_h, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
        add_textbox(slide, 0.9, y + 0.14, 2.0, step_h - 0.28, st.get("step", f"Step {idx}"), f["officeHeading"], 14, step_color, bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, 2.95, y + 0.14, 9.45, step_h - 0.28, st.get("text", ""), f["officeBody"], 13.5, c["ink"], valign=MSO_ANCHOR.MIDDLE)
        y += step_h + 0.22


def render_exercise(slide: Any, spec: dict[str, Any], theme: dict[str, Any], language: str = "en") -> None:
    task = "NHIỆM VỤ / TASK" if language == "vi" else "TASK"
    deliverables = "SẢN PHẨM CẦN NỘP / DELIVERABLES" if language == "vi" else "DELIVERABLES"
    c = theme["colors"]
    f = theme["fonts"]
    add_rect(slide, 0.65, 1.55, 12.03, 1.4, fill_hex=c["surface"], line_hex=c["border"], line_pt=0.75, rounded=True)
    add_rect(slide, 0.65, 1.55, 0.1, 1.4, fill_hex=c["accent"])
    add_textbox(slide, 0.95, 1.72, 9.0, 0.32, task, f["officeBody"], 10.5, c["accent"], bold=True)
    if spec.get("timebox"):
        tb = add_rect(slide, 10.65, 1.72, 1.7, 0.42, fill_hex=c["accent"], rounded=True)
        tb.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = spec["timebox"]
        r.font.name = f["officeHeading"]
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    add_textbox(slide, 0.95, 2.08, 9.5, 0.72, spec.get("prompt", ""), f["officeBody"], 15, c["navy"], bold=True)

    add_rect(slide, 0.65, 3.25, 12.03, 3.25, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
    add_textbox(slide, 0.95, 3.48, 11.4, 0.36, deliverables, f["officeHeading"], 13, c["navy"], bold=True)
    add_bullets(slide, 0.95, 3.98, 11.4, 2.25, spec.get("deliverables", []), f["officeBody"], 14, c["ink"], c["navy"], space_after=12)


def render_visual(slide: Any, spec: dict[str, Any], theme: dict[str, Any], edition: str) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    has_callout = bool(spec.get("callout"))
    has_caption = bool(spec.get("caption"))
    frame_h = 4.35 if has_callout else (4.95 if has_caption else 5.25)
    add_rect(slide, 0.65, 1.42, 12.03, frame_h, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
    img_path = resolve_edition_asset(spec.get("image"), edition)
    if img_path:
        add_picture_fitted(slide, img_path, 0.85, 1.56, 11.63, frame_h - 0.28)
    y_after = 1.42 + frame_h + 0.1
    if has_caption:
        add_textbox(slide, 0.65, y_after, 12.03, 0.32, spec["caption"], f["officeBody"], 10, c["muted"], italic=True, align=PP_ALIGN.CENTER)
        y_after += 0.34
    if has_callout:
        add_rect(slide, 0.65, max(y_after, 6.08), 12.03, 0.66, fill_hex=c["accentTint"], line_hex=c["border"], rounded=True)
        add_rect(slide, 0.65, max(y_after, 6.08), 0.1, 0.66, fill_hex=c["accent"])
        add_textbox(slide, 0.92, max(y_after, 6.08) + 0.08, 11.5, 0.5, spec["callout"], f["officeHeading"], 13, c["navy"], bold=True, valign=MSO_ANCHOR.MIDDLE)


def render_split_visual(slide: Any, spec: dict[str, Any], theme: dict[str, Any], edition: str) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    side = str(spec.get("visual_side", "right")).lower()
    has_callout = bool(spec.get("callout"))
    panel_h = 4.35 if has_callout else 5.15

    text_x, visual_x = (0.65, 5.75) if side == "right" else (8.03, 0.65)
    text_w, visual_w = 4.75, 6.93
    if side == "left":
        text_x, text_w = 7.93, 4.75
        visual_x, visual_w = 0.65, 6.93

    add_rect(slide, text_x, 1.46, text_w, panel_h, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
    add_rect(slide, text_x, 1.46, text_w, 0.08, fill_hex=c["navy"])
    if spec.get("heading"):
        add_textbox(slide, text_x + 0.28, 1.7, text_w - 0.56, 0.44, spec["heading"], f["officeHeading"], 16, c["navy"], bold=True)
    add_bullets(slide, text_x + 0.28, 2.24, text_w - 0.56, panel_h - 1.0, spec.get("bullets", []), f["officeBody"], 13, c["ink"], c["navy"], space_after=10)

    add_rect(slide, visual_x, 1.46, visual_w, panel_h, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
    img_path = resolve_edition_asset(spec.get("image"), edition)
    if img_path:
        add_picture_fitted(slide, img_path, visual_x + 0.16, 1.62, visual_w - 0.32, panel_h - (0.6 if spec.get("caption") else 0.32))
    if spec.get("caption"):
        add_textbox(slide, visual_x + 0.18, 1.46 + panel_h - 0.36, visual_w - 0.36, 0.28, spec["caption"], f["officeBody"], 9, c["muted"], italic=True, align=PP_ALIGN.CENTER)

    if has_callout:
        add_rect(slide, 0.65, 6.02, 12.03, 0.68, fill_hex=c["accentTint"], line_hex=c["border"], rounded=True)
        add_rect(slide, 0.65, 6.02, 0.1, 0.68, fill_hex=c["accent"])
        add_textbox(slide, 0.92, 6.1, 11.5, 0.52, spec["callout"], f["officeHeading"], 13, c["navy"], bold=True, valign=MSO_ANCHOR.MIDDLE)


def render_summary(slide: Any, spec: dict[str, Any], theme: dict[str, Any]) -> None:
    c = theme["colors"]
    f = theme["fonts"]
    items = spec.get("points", [])
    add_rect(slide, 0.65, 1.55, 12.03, 4.95, fill_hex=c["surface"], line_hex=c["border"], rounded=True)
    add_rect(slide, 0.65, 1.55, 0.12, 4.95, fill_hex=c["accent"] if spec.get("coach_only") else c["navy"])
    add_bullets(slide, 1.05, 1.92, 11.2, 4.25, items, f["officeBody"], 15, c["ink"], c["accent"] if spec.get("coach_only") else c["navy"], space_after=14)


def build_deck(spec: dict[str, Any], theme: dict[str, Any], out_path: Path, edition: str) -> None:
    prs = Presentation()
    prs.slide_width = Inches(theme["pptx"]["widthInches"])
    prs.slide_height = Inches(theme["pptx"]["heightInches"])
    blank = prs.slide_layouts[6]

    meta = spec.get("meta", {})
    raw_slides = spec.get("slides", [])
    slides_spec = [s for s in raw_slides if edition == "coach" or not s.get("coach_only", False)]
    total = len(slides_spec)

    for idx, s_spec in enumerate(slides_spec, start=1):
        slide = prs.slides.add_slide(blank)
        layout = s_spec.get("layout", "summary")
        if layout == "cover":
            render_cover(slide, s_spec, meta, theme, edition)
        else:
            set_slide_bg(slide, theme["colors"]["paper"])
            add_chrome(slide, meta, s_spec, theme, idx, total, edition)
            if layout == "objectives":
                render_objectives(slide, s_spec, theme)
            elif layout == "two_column":
                render_two_column(slide, s_spec, theme)
            elif layout == "cards":
                render_cards(slide, s_spec, theme)
            elif layout == "table":
                render_table(slide, s_spec, theme)
            elif layout == "worked_example":
                render_worked_example(slide, s_spec, theme)
            elif layout == "exercise":
                render_exercise(slide, s_spec, theme, meta.get("language", "en"))
            elif layout == "visual":
                render_visual(slide, s_spec, theme, edition)
            elif layout == "split_visual":
                render_split_visual(slide, s_spec, theme, edition)
            else:
                render_summary(slide, s_spec, theme)

        if edition == "coach" and s_spec.get("notes"):
            notes_tf = slide.notes_slide.notes_text_frame
            notes_tf.text = s_spec["notes"]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    print(f"[OK] Wrote {edition} deck ({total} slides): {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Editorial 16:9 PPTX decks from JSON spec.")
    parser.add_argument("--spec", required=True, help="Path to JSON deck specification.")
    parser.add_argument("--out", required=True, help="Output .pptx file path or directory.")
    parser.add_argument("--edition", choices=["learner", "coach", "both"], default="both")
    parser.add_argument("--theme", help="Optional path to editorial-clean.json.")
    parser.add_argument("--split-dirs", action="store_true", help="Write into <out>/learner and <out>/coach subdirectories.")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    theme = resolve_theme(args.theme)
    slug = spec.get("meta", {}).get("slug", "Presentation")
    out = Path(args.out)

    editions = ["learner", "coach"] if args.edition == "both" else [args.edition]
    for ed in editions:
        if out.suffix.lower() == ".pptx" and len(editions) == 1:
            target = out
        else:
            label = "Learner" if ed == "learner" else "Coach"
            base_dir = out / ed if args.split_dirs else out
            target = base_dir / f"{slug}_{label}.pptx"
        build_deck(spec, theme, target, ed)


if __name__ == "__main__":
    main()
