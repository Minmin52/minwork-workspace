"""Editorial theme tokens and canvas presets for coach-studio VectorCraft visuals."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


FALLBACK_THEME: dict[str, Any] = {
    "name": "editorial-clean",
    "version": "1.1.0",
    "colors": {
        "paper": "#FAF9F6",
        "surface": "#FFFFFF",
        "surfaceAlt": "#F1EFEA",
        "navy": "#1B365D",
        "navyDark": "#102440",
        "navyTint": "#EAF0F8",
        "accent": "#B34A1C",
        "accentDark": "#8F3813",
        "accentTint": "#FDF2EC",
        "ink": "#1E293B",
        "muted": "#475569",
        "soft": "#64748B",
        "border": "#CBD5E1",
        "borderSubtle": "#E2E8F0",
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
}

STANDARD_LAYERS = ("background", "structure", "focal", "labels", "coach_only")

CANVAS_PRESETS: dict[str, dict[str, Any]] = {
    "cover-16x9": {
        "width": 960.0,
        "height": 540.0,
        "margin": 48.0,
        "description": "16:9 widescreen cover or full-slide hero visual (points; 4000x2250 px at 300 PPI).",
        "default_bg": "navy",
    },
    "slide-split": {
        "width": 640.0,
        "height": 500.0,
        "margin": 32.0,
        "description": "Split-slide companion visual for PPTX split_visual layout.",
        "default_bg": "paper",
    },
    "card-4x3": {
        "width": 800.0,
        "height": 600.0,
        "margin": 40.0,
        "description": "4:3 editorial infographic or concept card.",
        "default_bg": "paper",
    },
    "figure-a4": {
        "width": 720.0,
        "height": 420.0,
        "margin": 32.0,
        "description": "Landscape figure sized cleanly for A4 Word handouts.",
        "default_bg": "paper",
    },
    "icon-1x1": {
        "width": 256.0,
        "height": 256.0,
        "margin": 20.0,
        "description": "Square badge, emblem, or standalone concept icon.",
        "default_bg": "paper",
    },
}

DEFAULT_THEME_CANDIDATES = (
    Path(r"D:\Workspace\ai-env\coach-studio\theme\editorial-clean.json"),
)


def load_theme(theme_path: str | Path | None = None) -> dict[str, Any]:
    candidates: list[Path] = []
    if theme_path:
        candidates.append(Path(theme_path))
    candidates.append(Path.cwd() / "theme" / "editorial-clean.json")
    # Walk relative to this module inside coach-studio/plugins/coach-vector-kit/...
    here = Path(__file__).resolve()
    for parent in here.parents:
        cand = parent / "theme" / "editorial-clean.json"
        if cand.is_file():
            candidates.append(cand)
            break
    candidates.extend(DEFAULT_THEME_CANDIDATES)
    for cand in candidates:
        if cand.is_file():
            return json.loads(cand.read_text(encoding="utf-8"))
    return json.loads(json.dumps(FALLBACK_THEME))


def normalize_hex(color: str) -> str:
    raw = color.strip().upper()
    if raw in ("NONE", "TRANSPARENT"):
        return raw
    if not raw.startswith("#"):
        raw = f"#{raw}"
    if len(raw) == 4:
        raw = "#" + "".join(ch * 2 for ch in raw[1:])
    return raw


def resolve_color(color_or_token: str, theme: dict[str, Any] | None = None) -> str:
    t = theme or load_theme()
    colors = t.get("colors", {})
    key = color_or_token.strip()
    if key.lower() in ("none", "transparent"):
        return "none"
    if key in colors:
        return normalize_hex(colors[key])
    lower_map = {k.lower(): v for k, v in colors.items()}
    if key.lower() in lower_map:
        return normalize_hex(lower_map[key.lower()])
    # Common CSS aliases mapped strictly to approved theme tokens
    aliases = {
        "white": "#FFFFFF",
        "black": colors.get("ink", "#1E293B"),
    }
    if key.lower() in aliases:
        return normalize_hex(aliases[key.lower()])
    return normalize_hex(key)


def allowed_hex_set(theme: dict[str, Any] | None = None) -> set[str]:
    t = theme or load_theme()
    allowed = {normalize_hex(v) for v in t.get("colors", {}).values() if isinstance(v, str) and v.startswith("#")}
    # Include dark-cover text colors and subtle helper tints used in editorial-clean docs
    allowed.update({"#FFFFFF", "#F4B193", "#DCE6F2", "#B8C7DC", "#5A77A0", "#F1F5F9"})
    return allowed


def get_canvas_preset(name: str) -> dict[str, Any]:
    if name not in CANVAS_PRESETS:
        valid = ", ".join(sorted(CANVAS_PRESETS))
        raise ValueError(f"Unknown canvas preset '{name}'. Valid presets: {valid}")
    return dict(CANVAS_PRESETS[name])
