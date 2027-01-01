"""12 parameterized editorial domain metaphor stencils compiled through real vectorcraft-cli."""

from __future__ import annotations

from html import escape
import math
from pathlib import Path
import shutil
import tempfile
from typing import Any, Callable

from cli_anything.vectorcraft.core.theme import load_theme
from cli_anything.vectorcraft.utils.vectorcraft_backend import convert_file


USER_STENCIL_DIR = Path(r"D:\Workspace\local\coach-studio\stencils")


def _svg_wrap(w: float, h: float, groups: dict[str, list[str]]) -> str:
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" viewBox="0 0 {int(w)} {int(h)}">',
    ]
    for gid in ("background", "structure", "focal", "labels", "coach_only"):
        body = groups.get(gid) or []
        if body:
            parts.append(f'  <g id="{gid}">')
            for line in body:
                if line.startswith("<line ") and "fill=" not in line:
                    line = line.replace("<line ", '<line fill="none" ', 1)
                parts.append(f"    {line}")
            parts.append("  </g>")
    parts.append("</svg>\n")
    return "\n".join(parts)


def _t(x: float, y: float, text: str, size: float = 12, color: str = "#1B365D", weight: str = "600", anchor: str = "start", font: str = "Segoe UI") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{escape(font)}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(text))}</text>'
    )


def _palette() -> dict[str, str]:
    c = load_theme().get("colors", {})
    return {
        "paper": c.get("paper", "#FAF9F6"),
        "surface": c.get("surface", "#FFFFFF"),
        "surfaceAlt": c.get("surfaceAlt", "#F1EFEA"),
        "navy": c.get("navy", "#1B365D"),
        "navyDark": c.get("navyDark", "#102440"),
        "navyTint": c.get("navyTint", "#EAF0F8"),
        "accent": c.get("accent", "#B34A1C"),
        "accentTint": c.get("accentTint", "#FDF2EC"),
        "ink": c.get("ink", "#1E293B"),
        "muted": c.get("muted", "#475569"),
        "soft": c.get("soft", "#64748B"),
        "border": c.get("border", "#CBD5E1"),
        "success": c.get("success", "#1E6B52"),
        "successTint": c.get("successTint", "#ECF7F2"),
    }


def _stencil_iceberg_tco(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 720)), float(params.get("height", 480))
    title = params.get("title", "Total Cost of Ownership (TCO) Iceberg")
    subtitle = params.get("subtitle", "Visible invoice price vs submerged lifecycle costs")
    above_label = params.get("above_label", "Visible Price (Invoice)")
    below_items = params.get("below_items", [
        "Freight, customs & storage",
        "Quality defects & rework",
        "Late delivery & downtime risk",
        "Warranty, switching & disposal",
    ])
    coach_notes = params.get("coach_notes", [
        "COACH KEY: Hidden costs often represent 25-60% of TCO.",
        "Debrief: Ask which bid looks cheapest above the line.",
    ])

    water_y = 178
    bg = [
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>',
        f'<rect x="28" y="{water_y}" width="{w - 56}" height="{h - water_y - 24}" rx="8" fill="{p["navyTint"]}" stroke="{p["border"]}" stroke-width="1"/>',
    ]
    struct = [
        # Subtle waterline
        f'<line x1="28" y1="{water_y}" x2="{w - 28}" y2="{water_y}" stroke="{p["navy"]}" stroke-width="2" stroke-dasharray="7,5"/>',
        # Above-water iceberg tip
        f'<polygon points="215,{water_y} 265,98 315,126 345,{water_y}" fill="{p["surface"]}" stroke="{p["navy"]}" stroke-width="2"/>',
        # Submerged iceberg mass
        f'<polygon points="215,{water_y} 345,{water_y} 388,285 330,408 212,422 152,326 175,232" fill="{p["navy"]}" stroke="{p["navyDark"]}" stroke-width="1.5"/>',
        # Internal facet lines for editorial craft
        f'<polyline points="265,98 282,{water_y} 260,316 212,422" fill="none" stroke="{p["border"]}" stroke-width="1"/>',
        f'<line x1="260" y1="316" x2="388" y2="285" stroke="{p["border"]}" stroke-width="0.9"/>',
        f'<line x1="358" y1="214" x2="404" y2="214" stroke="{p["navy"]}" stroke-width="1.4"/>',
    ]
    focal = [
        # Compact 10% focal callout badge on the submerged boundary
        f'<rect x="404" y="196" width="276" height="36" rx="6" fill="{p["accentTint"]}" stroke="{p["accent"]}" stroke-width="1.5"/>',
    ]
    labels = [
        _t(34, 42, title, 20, p["navy"], "700"),
        _t(34, 66, subtitle, 11.5, p["muted"], "400"),
        _t(404, 128, above_label, 14, p["navy"], "700"),
        _t(404, 148, "10-40% of real lifecycle spend", 11, p["muted"], "400"),
        _t(42, water_y - 10, "WATERLINE — BID SHEET", 9, p["soft"], "600"),
        _t(418, 219, "SUBMERGED LIFECYCLE COSTS", 11, p["accent"], "700"),
    ]
    ry = 258
    for idx, item in enumerate(below_items[:4], start=1):
        labels.append(f'<line x1="368" y1="{ry - 4}" x2="404" y2="{ry - 4}" stroke="{p["navy"]}" stroke-width="1"/>')
        labels.append(_t(414, ry, f"{idx}. {item}", 11.8, p["ink"], "500"))
        ry += 31

    coach = []
    if coach_notes:
        cy = 398
        coach.append(f'<rect x="404" y="{cy - 18}" width="276" height="48" rx="5" fill="{p["surface"]}" stroke="{p["accent"]}" stroke-width="1.2" stroke-dasharray="4,3"/>')
        for idx, note in enumerate(coach_notes[:2]):
            coach.append(_t(414, cy + idx * 17, note, 8.6, p["accent"], "600"))

    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_conversion_funnel(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 720)), float(params.get("height", 440))
    title = params.get("title", "Sales Conversion Funnel")
    stages = params.get("stages", ["Leads", "Qualified", "Proposal", "Negotiation", "Closed Won"])
    focal_idx = int(params.get("focal_index", 2))
    coach_note = params.get("coach_note", "COACH ONLY: Target bottleneck = stage conversion drop.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct, focal, labels, coach = [], [], [_t(36, 44, title, 20, p["navy"], "700")], []
    top_y, stage_h, gap = 82, 54, 10
    cx = 265
    widths = [380, 310, 245, 185, 130]
    for i, label in enumerate(stages[:5]):
        w1 = widths[i]
        w2 = widths[i + 1] if i + 1 < len(widths) else w1 * 0.78
        y1 = top_y + i * (stage_h + gap)
        y2 = y1 + stage_h
        pts = f"{cx - w1/2},{y1} {cx + w1/2},{y1} {cx + w2/2},{y2} {cx - w2/2},{y2}"
        is_focal = i == focal_idx
        fill = p["accent"] if is_focal else (p["navy"] if i == 0 else p["surface"])
        stroke = p["accent"] if is_focal else p["navy"]
        tcol = "#FFFFFF" if (is_focal or i == 0) else p["navy"]
        (focal if is_focal else struct).append(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        labels.append(_t(cx, y1 + 32, f"{i+1}. {label}", 13, tcol, "600", "middle"))
        labels.append(_t(486, y1 + 32, "Bottleneck focus" if is_focal else f"Stage 0{i+1}", 11.5, p["accent"] if is_focal else p["muted"], "600" if is_focal else "400"))
    if coach_note:
        coach.append(f'<rect x="40" y="{h - 52}" width="{w - 80}" height="32" rx="4" fill="{p["accentTint"]}" stroke="{p["accent"]}" stroke-width="1"/>')
        coach.append(_t(56, h - 31, coach_note, 10.5, p["accent"], "600"))
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_value_bridge(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 720)), float(params.get("height", 430))
    title = params.get("title", "Value & Revenue Bridge")
    steps = params.get("steps", [
        ("Base", 100, 140),
        ("Volume", 140, 195),
        ("Price Mix", 195, 225),
        ("Churn", 225, 190),
        ("Net Target", 0, 190),
    ])
    coach_note = params.get("coach_note", "COACH ONLY: Verify bridge math adds back to Net Target.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [f'<line x1="60" y1="340" x2="{w - 60}" y2="340" stroke="{p["navy"]}" stroke-width="1.5"/>']
    focal, labels, coach = [], [_t(44, 44, title, 20, p["navy"], "700")], []
    bw, gap = 90, 32
    sx = 76
    base_y = 340
    scale = 0.92
    for idx, (lbl, lo, hi) in enumerate(steps[:5]):
        x = sx + idx * (bw + gap)
        y_top = base_y - max(lo, hi) * scale
        bh = max(18, abs(hi - lo) * scale)
        is_focal = idx == len(steps) - 2
        fill = p["navy"] if idx in (0, len(steps) - 1) else (p["accent"] if is_focal else p["navyTint"])
        stroke = p["accent"] if is_focal else p["navy"]
        (focal if is_focal else struct).append(f'<rect x="{x}" y="{y_top}" width="{bw}" height="{bh}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        labels.append(_t(x + bw / 2, base_y + 24, lbl, 11.5, p["ink"], "600", "middle"))
    if coach_note:
        coach.append(_t(44, h - 22, coach_note, 10, p["accent"], "600"))
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_flywheel_loop(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 440))
    title = params.get("title", "Growth Flywheel Loop")
    nodes = params.get("nodes", ["Attract", "Engage", "Deliver", "Retain"])
    coach_note = params.get("coach_note", "COACH ONLY: Ask which node has highest friction.")
    cx, cy, r = 350, 238, 122
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{p["navy"]}" stroke-width="4"/>',
        f'<circle cx="{cx}" cy="{cy}" r="52" fill="{p["navy"]}"/>',
    ]
    focal = [f'<circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{p["accent"]}" stroke-width="3"/>']
    labels = [_t(38, 44, title, 20, p["navy"], "700"), _t(cx, cy + 5, "MOMENTUM", 10.5, "#FFFFFF", "700", "middle")]
    angles = [-90, 0, 90, 180]
    for i, label in enumerate(nodes[:4]):
        ang = math.radians(angles[i])
        nx, ny = cx + math.cos(ang) * r, cy + math.sin(ang) * r
        struct.append(f'<rect x="{nx - 66}" y="{ny - 22}" width="132" height="44" rx="8" fill="{p["surface"]}" stroke="{p["navy"]}" stroke-width="1.5"/>')
        labels.append(_t(nx, ny + 5, label, 12.5, p["navy"], "600", "middle"))
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_tradeoff_scale(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 420))
    title = params.get("title", "Price vs Risk Tradeoff Scale")
    left_label = params.get("left_label", "Unit Price")
    right_label = params.get("right_label", "Lifecycle Risk")
    coach_note = params.get("coach_note", "COACH ONLY: Balanced weighting favors total value.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [
        f'<polygon points="350,150 322,340 378,340" fill="{p["navy"]}"/>',
        f'<rect x="255" y="340" width="190" height="16" rx="4" fill="{p["navyDark"]}"/>',
        f'<line x1="150" y1="150" x2="550" y2="195" stroke="{p["navy"]}" stroke-width="5"/>',
        f'<rect x="85" y="185" width="130" height="42" rx="6" fill="{p["surface"]}" stroke="{p["navy"]}" stroke-width="1.5"/>',
        f'<line x1="150" y1="150" x2="150" y2="185" stroke="{p["muted"]}" stroke-width="1.5"/>',
        f'<line x1="550" y1="195" x2="550" y2="230" stroke="{p["muted"]}" stroke-width="1.5"/>',
    ]
    focal = [f'<rect x="485" y="230" width="130" height="42" rx="6" fill="{p["accentTint"]}" stroke="{p["accent"]}" stroke-width="2"/>']
    labels = [
        _t(38, 44, title, 20, p["navy"], "700"),
        _t(150, 211, left_label, 12.5, p["navy"], "600", "middle"),
        _t(550, 256, right_label, 12.5, p["accent"], "700", "middle"),
    ]
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_risk_shield_matrix(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 420))
    title = params.get("title", "Layered Risk Defense")
    layers = params.get("layers", ["Prevent", "Detect", "Mitigate", "Recover"])
    focal_idx = int(params.get("focal_index", 1))
    coach_note = params.get("coach_note", "COACH ONLY: Detection gap increases tail risk.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct, focal, labels = [], [], [_t(38, 44, title, 20, p["navy"], "700")]
    sx = 80
    for i, lbl in enumerate(layers[:4]):
        x = sx + i * 145
        is_f = i == focal_idx
        fill = p["accentTint"] if is_f else p["surface"]
        stroke = p["accent"] if is_f else p["navy"]
        (focal if is_f else struct).append(f'<rect x="{x}" y="128" width="118" height="190" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        labels.append(_t(x + 59, 178, f"0{i+1}", 13, stroke, "700", "middle"))
        labels.append(_t(x + 59, 224, lbl, 14, p["navy"], "700", "middle"))
        if i < len(layers[:4]) - 1:
            struct.append(f'<line x1="{x + 118}" y1="223" x2="{x + 145}" y2="223" stroke="{p["navy"]}" stroke-width="2"/>')
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_pillar_temple(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 430))
    title = params.get("title", "Strategic Value Pillars")
    roof_label = params.get("roof_label", "MEASURABLE OUTCOME")
    pillars = params.get("pillars", ["Governance", "Data", "Process", "People"])
    coach_note = params.get("coach_note", "COACH ONLY: One weak pillar destabilizes the outcome.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [
        f'<polygon points="350,82 88,150 612,150" fill="{p["navy"]}"/>',
        f'<rect x="88" y="340" width="524" height="32" rx="4" fill="{p["navyDark"]}"/>',
    ]
    focal = [f'<rect x="88" y="150" width="524" height="6" fill="{p["accent"]}"/>']
    labels = [_t(38, 44, title, 20, p["navy"], "700"), _t(350, 134, roof_label, 12.5, "#FFFFFF", "700", "middle")]
    pw = 104
    gap = 28
    sx = 100
    for i, name in enumerate(pillars[:4]):
        x = sx + i * (pw + gap)
        struct.append(f'<rect x="{x}" y="170" width="{pw}" height="162" rx="4" fill="{p["surface"]}" stroke="{p["navy"]}" stroke-width="1.5"/>')
        labels.append(_t(x + pw / 2, 256, name, 12.5, p["navy"], "700", "middle"))
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_concentric_moat(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 440))
    title = params.get("title", "Concentric Market Moat")
    rings = params.get("rings", ["Market Context", "Switching Cost", "Core Advantage"])
    coach_note = params.get("coach_note", "COACH ONLY: Defend the inner ring first.")
    cx, cy = 260, 240
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [
        f'<circle cx="{cx}" cy="{cy}" r="145" fill="{p["navyTint"]}" stroke="{p["navy"]}" stroke-width="1.5"/>',
        f'<circle cx="{cx}" cy="{cy}" r="96" fill="{p["surface"]}" stroke="{p["navy"]}" stroke-width="1.5"/>',
    ]
    focal = [f'<circle cx="{cx}" cy="{cy}" r="48" fill="{p["accent"]}"/>']
    labels = [
        _t(38, 44, title, 20, p["navy"], "700"),
        _t(cx, cy + 4, "CORE", 11, "#FFFFFF", "700", "middle"),
    ]
    for i, lbl in enumerate(rings[:3]):
        ry = 158 + i * 74
        labels.append(_t(445, ry, f"Ring {i+1}: {lbl}", 13, p["accent"] if i == 2 else p["navy"], "600"))
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_timeline_milestones(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 740)), float(params.get("height", 360))
    title = params.get("title", "Editorial Milestone Timeline")
    items = params.get("items", [("Step 1", "Baseline"), ("Step 2", "Pilot"), ("Step 3", "Decision"), ("Step 4", "Scale")])
    focal_idx = int(params.get("focal_index", 2))
    coach_note = params.get("coach_note", "COACH ONLY: Checkpoint gate is Step 3.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [f'<line x1="72" y1="196" x2="{w - 72}" y2="196" stroke="{p["navy"]}" stroke-width="3"/>']
    focal, labels = [], [_t(42, 46, title, 20, p["navy"], "700")]
    count = max(1, len(items[:5]))
    step_x = (w - 180) / max(1, count - 1) if count > 1 else 0
    for i, (tag, desc) in enumerate(items[:5]):
        x = 90 + i * step_x
        is_f = i == focal_idx
        col = p["accent"] if is_f else p["navy"]
        (focal if is_f else struct).append(f'<circle cx="{x}" cy="196" r="11" fill="{col}" stroke="{p["surface"]}" stroke-width="2.5"/>')
        labels.append(_t(x, 152, tag, 12, col, "700", "middle"))
        labels.append(_t(x, 238, desc, 11.5, p["ink"], "500", "middle"))
    coach = [_t(42, h - 24, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_venn_overlap(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 420))
    title = params.get("title", "Strategic Sweet-Spot Overlap")
    left_label = params.get("left_label", "Desirable")
    right_label = params.get("right_label", "Viable")
    center_label = params.get("center_label", "Sweet Spot")
    coach_note = params.get("coach_note", "COACH ONLY: Focus discussion inside the overlap.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [
        f'<circle cx="285" cy="226" r="118" fill="{p["navyTint"]}" stroke="{p["navy"]}" stroke-width="2"/>',
        f'<circle cx="415" cy="226" r="118" fill="{p["surface"]}" stroke="{p["navy"]}" stroke-width="2" fill-opacity="0.72"/>',
    ]
    focal = [
        f'<path d="M 350,127 A 118,118 0 0,1 350,325 A 118,118 0 0,1 350,127 Z" fill="{p["accent"]}" fill-opacity="0.28" stroke="{p["accent"]}" stroke-width="2"/>',
    ]
    labels = [
        _t(38, 44, title, 20, p["navy"], "700"),
        _t(215, 228, left_label, 13, p["navy"], "700", "middle"),
        _t(485, 228, right_label, 13, p["navy"], "700", "middle"),
        _t(350, 228, center_label, 12, p["accent"], "700", "middle"),
    ]
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_annotated_anatomy(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 700)), float(params.get("height", 430))
    title = params.get("title", "Component Anatomy")
    center_title = params.get("center_title", "Core System")
    callouts = params.get("callouts", ["Inputs", "Rules", "Controls", "Outputs"])
    coach_note = params.get("coach_note", "COACH ONLY: Probe weak handoffs between components.")
    bg = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["paper"]}"/>']
    struct = [
        f'<rect x="245" y="146" width="210" height="148" rx="14" fill="{p["navy"]}"/>',
    ]
    focal = [f'<rect x="245" y="146" width="210" height="10" fill="{p["accent"]}"/>']
    labels = [_t(38, 44, title, 20, p["navy"], "700"), _t(350, 226, center_title, 15, "#FFFFFF", "700", "middle")]
    anchors = [(74, 154, 245, 190), (74, 274, 245, 250), (498, 154, 455, 190), (498, 274, 455, 250)]
    for i, lbl in enumerate(callouts[:4]):
        bx, by, lx, ly = anchors[i]
        struct.append(f'<line x1="{bx + (128 if bx < 250 else 0)}" y1="{by + 18}" x2="{lx}" y2="{ly}" stroke="{p["navy"]}" stroke-width="1.3"/>')
        struct.append(f'<rect x="{bx}" y="{by}" width="128" height="36" rx="6" fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1.2"/>')
        labels.append(_t(bx + 64, by + 23, f"{i+1}. {lbl}", 11.5, p["navy"], "600", "middle"))
    coach = [_t(38, h - 22, coach_note, 10, p["accent"], "600")] if coach_note else []
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels, "coach_only": coach}), w, h


def _stencil_cover_hero_16x9(params: dict[str, Any]) -> tuple[str, float, float]:
    p = _palette()
    w, h = float(params.get("width", 640)), float(params.get("height", 480))
    label = params.get("label", "TCO")
    caption = params.get("caption", "TOTAL COST OF OWNERSHIP")
    bg = [
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="{p["navy"]}"/>',
    ]
    struct = [
        f'<rect x="38" y="38" width="{w - 76}" height="{h - 76}" rx="14" fill="{p["navyDark"]}" stroke="#5A77A0" stroke-width="1.5"/>',
        f'<circle cx="320" cy="222" r="138" fill="none" stroke="#5A77A0" stroke-width="1.5"/>',
        f'<circle cx="320" cy="222" r="96" fill="none" stroke="#5A77A0" stroke-width="1.5" stroke-dasharray="6,6"/>',
        f'<line x1="120" y1="222" x2="520" y2="222" stroke="#5A77A0" stroke-width="1.4" stroke-dasharray="6,5"/>',
        f'<polygon points="248,222 320,118 392,222" fill="#DCE6F2"/>',
        f'<polygon points="248,222 392,222 436,336 204,336" fill="{p["navy"]}" stroke="#5A77A0" stroke-width="1.2"/>',
    ]
    focal = [
        f'<rect x="190" y="366" width="260" height="4" rx="2" fill="{p["accent"]}"/>',
    ]
    labels = [
        _t(320, 400, label, 28, "#FFFFFF", "700", "middle"),
        _t(320, 422, caption, 10, "#DCE6F2", "600", "middle"),
    ]
    return _svg_wrap(w, h, {"background": bg, "structure": struct, "focal": focal, "labels": labels}), w, h


STENCILS: dict[str, tuple[str, Callable[[dict[str, Any]], tuple[str, float, float]]]] = {
    "iceberg-tco": ("Visible price tip vs submerged lifecycle cost layers (procurements/finance).", _stencil_iceberg_tco),
    "conversion-funnel": ("Stage-by-stage pipeline narrowing with focal bottleneck (sales).", _stencil_conversion_funnel),
    "value-bridge": ("Step-up and step-down conceptual waterfall bridge (finance/sales).", _stencil_value_bridge),
    "flywheel-loop": ("Circular momentum loop with four connected phases (markets/sales).", _stencil_flywheel_loop),
    "tradeoff-scale": ("Two-pan editorial balance beam for decision tradeoffs.", _stencil_tradeoff_scale),
    "risk-shield-matrix": ("Layered defense barriers with focal gap highlight (procurements).", _stencil_risk_shield_matrix),
    "pillar-temple": ("Outcome roof supported by foundational pillars.", _stencil_pillar_temple),
    "concentric-moat": ("Target core surrounded by market and defense rings (markets).", _stencil_concentric_moat),
    "timeline-milestones": ("Editorial horizontal timeline with milestone markers.", _stencil_timeline_milestones),
    "venn-overlap": ("Two-circle intersection highlighting strategic sweet spot.", _stencil_venn_overlap),
    "annotated-anatomy": ("Central system card with radial numbered callouts.", _stencil_annotated_anatomy),
    "cover-hero-16x9": ("Dark-navy editorial cover motif with geometric focal accent.", _stencil_cover_hero_16x9),
}


def list_stencils() -> dict[str, Any]:
    builtin = [{"name": k, "source": "builtin", "description": desc} for k, (desc, _) in sorted(STENCILS.items())]
    user_items: list[dict[str, Any]] = []
    if USER_STENCIL_DIR.is_dir():
        for f in sorted(USER_STENCIL_DIR.iterdir()):
            if f.is_file() and f.suffix.lower() in (".vectorcraft", ".svg"):
                user_items.append({"name": f.stem, "source": "user", "path": str(f)})
    return {"builtin": builtin, "user": user_items}


def place_stencil(
    stencil_name: str,
    output_path: Path | str,
    *,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    out = Path(output_path).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    cfg = dict(params or {})

    if stencil_name in STENCILS:
        _, builder = STENCILS[stencil_name]
        svg_text, w, h = builder(cfg)
        with tempfile.NamedTemporaryFile(mode="w", suffix=".svg", encoding="utf-8", delete=False) as tf:
            tf.write(svg_text)
            tmp_svg = Path(tf.name)
        try:
            convert_file(tmp_svg, out)
        finally:
            tmp_svg.unlink(missing_ok=True)
        return {
            "status": "ok",
            "stencil": stencil_name,
            "source": "builtin",
            "outputPath": str(out),
            "dimensionsPt": [w, h],
        }

    # Check user stencil vault (Syncthing)
    for ext in (".vectorcraft", ".svg"):
        cand = USER_STENCIL_DIR / f"{stencil_name}{ext}"
        if cand.is_file():
            if ext == ".vectorcraft":
                shutil.copy2(cand, out)
            else:
                convert_file(cand, out)
            return {"status": "ok", "stencil": stencil_name, "source": "user", "outputPath": str(out)}

    valid = ", ".join(sorted(STENCILS))
    raise ValueError(f"Unknown stencil '{stencil_name}'. Built-in stencils: {valid}")


def save_user_stencil(source_path: Path | str, name: str) -> dict[str, Any]:
    src = Path(source_path).expanduser().resolve()
    if not src.is_file():
        raise FileNotFoundError(f"Source file not found: {src}")
    USER_STENCIL_DIR.mkdir(parents=True, exist_ok=True)
    dest = USER_STENCIL_DIR / f"{name}{src.suffix.lower()}"
    shutil.copy2(src, dest)
    return {"status": "ok", "name": name, "savedPath": str(dest)}
