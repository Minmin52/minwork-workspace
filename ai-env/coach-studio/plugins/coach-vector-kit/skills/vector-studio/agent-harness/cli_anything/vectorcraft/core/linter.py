"""Layer 3 editorial linter: 60-30-10 color rules, palette tokens, and text collision checks."""

from __future__ import annotations

from pathlib import Path
import tempfile
from typing import Any

from PIL import Image

from cli_anything.vectorcraft.core.theme import allowed_hex_set, load_theme, normalize_hex
from cli_anything.vectorcraft.utils.vectorcraft_backend import convert_file, inspect_document


def _hex_to_rgb(h: str) -> tuple[int, int, int]:
    s = h.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def _color_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5


def _iter_nodes(node: dict[str, Any], layer_name: str = "") -> list[tuple[str, dict[str, Any]]]:
    items: list[tuple[str, dict[str, Any]]] = []
    cur_layer = str(node.get("name", "")) if node.get("kind") == "Layer" else layer_name
    items.append((cur_layer, node))
    for child in node.get("children", []) or []:
        if isinstance(child, dict):
            items.extend(_iter_nodes(child, cur_layer))
    return items


def _boxes_overlap(a: dict[str, float], b: dict[str, float], pad: float = 1.0) -> bool:
    ax0, ay0 = a["x"] + pad, a["y"] + pad
    ax1, ay1 = a["x"] + a["width"] - pad, a["y"] + a["height"] - pad
    bx0, by0 = b["x"] + pad, b["y"] + pad
    bx1, by1 = b["x"] + b["width"] - pad, b["y"] + b["height"] - pad
    return ax0 < bx1 and ax1 > bx0 and ay0 < by1 and ay1 > by0


def _measure_pixels(png_path: Path, theme: dict[str, Any]) -> dict[str, float]:
    colors = theme.get("colors", {})
    neutral_rgb = [
        _hex_to_rgb(colors.get("paper", "#FAF9F6")),
        _hex_to_rgb(colors.get("surface", "#FFFFFF")),
        _hex_to_rgb(colors.get("surfaceAlt", "#F1EFEA")),
    ]
    navy_rgb = [
        _hex_to_rgb(colors.get("navy", "#1B365D")),
        _hex_to_rgb(colors.get("navyDark", "#102440")),
        _hex_to_rgb(colors.get("navyTint", "#EAF0F8")),
    ]
    accent_rgb = [
        _hex_to_rgb(colors.get("accent", "#B34A1C")),
        _hex_to_rgb(colors.get("accentDark", "#8F3813")),
    ]

    with Image.open(png_path) as im:
        rgb_im = im.convert("RGB")
        rgb_im.thumbnail((240, 240))
        pixels = list(rgb_im.getdata())
    total = max(1, len(pixels))
    neutral = navy = accent = 0
    for px in pixels:
        if any(_color_dist(px, ref) < 30 for ref in accent_rgb):
            accent += 1
        elif any(_color_dist(px, ref) < 24 for ref in neutral_rgb):
            neutral += 1
        elif any(_color_dist(px, ref) < 42 for ref in navy_rgb):
            navy += 1
    return {
        "neutralRatio": round(neutral / total, 4),
        "navyRatio": round(navy / total, 4),
        "accentRatio": round(accent / total, 4),
    }


def lint_document(
    project_path: Path | str,
    *,
    allow_custom_color: bool = False,
    dark_cover: bool = False,
    check_coach_layer: bool = False,
    max_focal_count: int = 2,
    max_accent_ratio: float = 0.12,
    min_neutral_ratio: float = 0.55,
    margin_pt: float = 8.0,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Document not found: {path}")

    theme = load_theme()
    allowed = allowed_hex_set(theme)
    accent_hex = normalize_hex(theme.get("colors", {}).get("accent", "#B34A1C"))
    info = inspect_document(path)
    artboards = info.get("artboards", [])
    ab = artboards[0] if artboards else {"x": 0.0, "y": 0.0, "width": 800.0, "height": 600.0}
    ab_x0, ab_y0 = float(ab.get("x", 0.0)), float(ab.get("y", 0.0))
    ab_x1, ab_y1 = ab_x0 + float(ab.get("width", 800.0)), ab_y0 + float(ab.get("height", 600.0))

    errors: list[str] = []
    warnings: list[str] = []
    unknown_colors: set[str] = set()
    accent_nodes: list[str] = []
    text_nodes: list[tuple[str, str, dict[str, float]]] = []

    all_nodes: list[tuple[str, dict[str, Any]]] = []
    for ly in info.get("layers", []):
        all_nodes.extend(_iter_nodes(ly))

    for layer_name, node in all_nodes:
        kind = node.get("kind", "")
        is_coach = layer_name.strip().lower().startswith("coach_only")
        if is_coach and not check_coach_layer:
            continue
        if kind in ("Layer", "Group"):
            continue

        for key in ("fill", "stroke"):
            if key == "fill" and node.get("kind") == "Path" and node.get("closed") is False:
                continue
            if key == "stroke" and float(node.get("strokeWidth", 0.0) or 0.0) == 0.0:
                continue
            val = node.get(key)
            if isinstance(val, str) and val.startswith("#"):
                hx = normalize_hex(val)
                if hx not in allowed:
                    unknown_colors.add(hx)
                if hx == accent_hex:
                    accent_nodes.append(f"{layer_name}:{node.get('id')}:{kind}")

        if kind == "Type" and isinstance(node.get("bounds"), dict):
            b = node["bounds"]
            text_val = str(node.get("text") or node.get("name") or "").strip()
            if text_val and node.get("visible", True):
                text_nodes.append((layer_name, text_val[:40], b))
                # Bounds check against artboard
                if (
                    b["x"] < ab_x0 + margin_pt - 1
                    or b["y"] < ab_y0 + margin_pt - 1
                    or b["x"] + b["width"] > ab_x1 - margin_pt + 1
                    or b["y"] + b["height"] > ab_y1 - margin_pt + 1
                ):
                    warnings.append(
                        f"Text '{text_val[:28]}' on layer '{layer_name}' nears or clips artboard margin."
                    )

    if unknown_colors and not allow_custom_color:
        errors.append(
            f"Unapproved colors outside editorial-clean.json: {', '.join(sorted(unknown_colors))}."
        )

    # Deduplicate same-layer accent nodes by counting focal shapes on learner layers
    unique_accent = list(dict.fromkeys(accent_nodes))
    if len(unique_accent) > max_focal_count:
        warnings.append(
            f"Found {len(unique_accent)} elements using focal accent {accent_hex} (guideline: <= {max_focal_count} focal elements)."
        )

    # Text overlap check across visible text boxes
    overlaps: list[str] = []
    for i in range(len(text_nodes)):
        l1, t1, b1 = text_nodes[i]
        for j in range(i + 1, len(text_nodes)):
            l2, t2, b2 = text_nodes[j]
            if _boxes_overlap(b1, b2, pad=2.0):
                overlaps.append(f"'{t1}' ({l1}) overlaps '{t2}' ({l2})")
    for msg in overlaps:
        errors.append(f"Text collision: {msg}")

    # Render PNG to verify actual 60-30-10 pixel balance
    pixel_metrics: dict[str, float] = {}
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        tmp_png = Path(tf.name)
    try:
        convert_file(path, tmp_png, ppi=72)
        pixel_metrics = _measure_pixels(tmp_png, theme)
    finally:
        tmp_png.unlink(missing_ok=True)

    if pixel_metrics.get("accentRatio", 0.0) > max_accent_ratio:
        errors.append(
            f"Accent pixel ratio {pixel_metrics['accentRatio']:.1%} exceeds {max_accent_ratio:.0%} cap."
        )
    if not dark_cover and pixel_metrics.get("neutralRatio", 0.0) < min_neutral_ratio:
        # Allow dark navy covers automatically if navy covers >= 65%
        if pixel_metrics.get("navyRatio", 0.0) >= 0.65:
            dark_cover = True
        else:
            warnings.append(
                f"Neutral canvas ratio {pixel_metrics['neutralRatio']:.1%} is below {min_neutral_ratio:.0%} target."
            )

    return {
        "file": str(path),
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "artboard": ab,
            "darkCoverDetected": dark_cover,
            "textBoxes": len(text_nodes),
            "accentObjects": len(unique_accent),
            "unknownColors": sorted(unknown_colors),
            **pixel_metrics,
        },
    }
