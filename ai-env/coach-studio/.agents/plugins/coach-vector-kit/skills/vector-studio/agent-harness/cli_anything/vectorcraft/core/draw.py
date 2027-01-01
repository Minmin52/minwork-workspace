"""Layer 2 VectorCraft primitive drawing commands."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from cli_anything.vectorcraft.core.layers import find_layer_id, list_layers
from cli_anything.vectorcraft.core.project import record_mutation_snapshot
from cli_anything.vectorcraft.core.theme import load_theme, resolve_color
from cli_anything.vectorcraft.utils.vectorcraft_backend import run_commands


def _paint_cmds(fill: str | None, stroke: str | None, stroke_width: float) -> list[dict[str, Any]]:
    theme = load_theme()
    cmds: list[dict[str, Any]] = []
    if fill is not None:
        f_val = resolve_color(fill, theme)
        cmds.append({"command": "paint.setFill", "params": {"none": True} if f_val == "none" else {"color": f_val}})
    if stroke is not None:
        s_val = resolve_color(stroke, theme)
        cmds.append({"command": "paint.setStroke", "params": {"none": True} if s_val == "none" else {"color": s_val}})
    if stroke_width and stroke != "none":
        cmds.append({"command": "appearance.setNewArt", "params": {"weight": float(stroke_width)}})
    return cmds


def _select_layer_cmds(project_path: Path, layer_name: str | None) -> list[dict[str, Any]]:
    if not layer_name:
        return []
    existing = [ly["name"] for ly in list_layers(project_path)]
    if layer_name in existing:
        lid = find_layer_id(project_path, layer_name)
        return [{"command": "layer.setCurrent", "params": {"id": lid}}]
    return [{"command": "layer.new", "params": {"name": layer_name, "top": True}}]


def draw_shape(
    project_path: Path | str,
    kind: str,
    *,
    x: float = 80.0,
    y: float = 80.0,
    width: float = 160.0,
    height: float = 90.0,
    radius: float = 0.0,
    sides: int = 6,
    x2: float | None = None,
    y2: float | None = None,
    fill: str | None = "surface",
    stroke: str | None = "navy",
    stroke_width: float = 1.5,
    layer: str | None = "structure",
    name: str | None = None,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    cmds = _select_layer_cmds(path, layer)
    k = kind.lower()
    if k in ("rect", "rectangle"):
        params: dict[str, Any] = {"x": x, "y": y, "width": width, "height": height}
        if radius > 0:
            params["radius"] = radius
        shape_cmd = {"command": "shape.rectangle", "params": params}
    elif k in ("ellipse", "circle"):
        h = width if k == "circle" else height
        shape_cmd = {"command": "shape.ellipse", "params": {"x": x, "y": y, "width": width, "height": h}}
    elif k == "polygon":
        r = radius if radius > 0 else min(width, height) / 2.0
        shape_cmd = {"command": "shape.polygon", "params": {"cx": x, "cy": y, "radius": r, "sides": sides}}
    elif k == "line":
        shape_cmd = {
            "command": "shape.line",
            "params": {"x1": x, "y1": y, "x2": x2 if x2 is not None else x + width, "y2": y2 if y2 is not None else y},
        }
    else:
        raise ValueError(f"Unsupported shape kind '{kind}'. Use rect, ellipse, circle, polygon, or line.")

    cmds.append(shape_cmd)
    cmds.extend(_paint_cmds(None if k == "line" else fill, stroke, stroke_width))
    if name:
        cmds.append({"command": "object.setProps", "params": {"name": name}})

    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, f"draw:shape:{k}", session_path)
    results = run_commands(cmds, input_file=path, exports=[path])
    obj_id = None
    for rec in results:
        if rec.get("command", "").startswith("shape.") and isinstance(rec.get("result"), dict):
            obj_id = rec["result"].get("id")
    return {"status": "ok", "projectPath": str(path), "kind": k, "objectId": obj_id, "layer": layer}


def draw_path(
    project_path: Path | str,
    svg_d: str,
    *,
    fill: str | None = "none",
    stroke: str | None = "navy",
    stroke_width: float = 2.0,
    closed: bool = False,
    layer: str | None = "structure",
    name: str | None = None,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    cmds = _select_layer_cmds(path, layer)
    cmds.append({"command": "path.create", "params": {"d": svg_d, "closed": closed}})
    cmds.extend(_paint_cmds(fill, stroke, stroke_width))
    if name:
        cmds.append({"command": "object.setProps", "params": {"name": name}})
    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, "draw:path", session_path)
    results = run_commands(cmds, input_file=path, exports=[path])
    obj_id = None
    for rec in results:
        if rec.get("command") == "path.create" and isinstance(rec.get("result"), dict):
            obj_id = rec["result"].get("id")
    return {"status": "ok", "projectPath": str(path), "objectId": obj_id, "layer": layer}


def draw_text(
    project_path: Path | str,
    text: str,
    *,
    x: float = 64.0,
    y: float = 64.0,
    size: float = 20.0,
    font: str | None = None,
    style: str | None = None,
    color: str = "navy",
    layer: str | None = "labels",
    name: str | None = None,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    theme = load_theme()
    font_family = font or theme.get("fonts", {}).get("officeBody", "Segoe UI")
    color_hex = resolve_color(color, theme)
    cmds = _select_layer_cmds(path, layer)
    t_params: dict[str, Any] = {
        "x": x,
        "y": y,
        "text": text,
        "size": float(size),
        "font": font_family,
        "color": color_hex,
    }
    if style:
        t_params["style"] = style
    cmds.append({"command": "text.create", "params": t_params})
    if name:
        cmds.append({"command": "object.setProps", "params": {"name": name}})
    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, "draw:text", session_path)
    results = run_commands(cmds, input_file=path, exports=[path])
    created = {}
    for rec in results:
        if rec.get("command") == "text.create" and isinstance(rec.get("result"), dict):
            created = rec["result"]
    return {
        "status": "ok",
        "projectPath": str(path),
        "objectId": created.get("id"),
        "bounds": created.get("bounds"),
        "layer": layer,
    }


def draw_callout(
    project_path: Path | str,
    title: str,
    body: str = "",
    *,
    x: float = 48.0,
    y: float = 48.0,
    width: float = 280.0,
    height: float = 76.0,
    focal: bool = False,
    layer: str | None = None,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    theme = load_theme()
    target_layer = layer or ("focal" if focal else "labels")
    bar_color = resolve_color("accent" if focal else "navy", theme)
    bg_color = resolve_color("accentTint" if focal else "surface", theme)
    border_color = resolve_color("accent" if focal else "border", theme)
    ink_color = resolve_color("ink", theme)
    navy_color = resolve_color("navy", theme)
    font_head = theme.get("fonts", {}).get("officeHeading", "Segoe UI Semibold")
    font_body = theme.get("fonts", {}).get("officeBody", "Segoe UI")

    cmds = _select_layer_cmds(path, target_layer)
    cmds.extend([
        {"command": "shape.rectangle", "params": {"x": x, "y": y, "width": width, "height": height, "radius": 6}},
        {"command": "paint.setFill", "params": {"color": bg_color}},
        {"command": "paint.setStroke", "params": {"color": border_color}},
        {"command": "shape.rectangle", "params": {"x": x, "y": y, "width": 5, "height": height}},
        {"command": "paint.setFill", "params": {"color": bar_color}},
        {"command": "paint.setStroke", "params": {"none": True}},
        {
            "command": "text.create",
            "params": {"x": x + 16, "y": y + 26, "text": title, "font": font_head, "size": 13, "color": navy_color},
        },
    ])
    if body:
        cmds.append({
            "command": "text.create",
            "params": {"x": x + 16, "y": y + 50, "text": body, "font": font_body, "size": 11, "color": ink_color},
        })

    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, f"draw:callout:{title[:20]}", session_path)
    run_commands(cmds, input_file=path, exports=[path])
    return {"status": "ok", "projectPath": str(path), "layer": target_layer, "focal": focal}


def draw_boolean(
    project_path: Path | str,
    op: str,
    ids: list[int],
    *,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    op_map = {
        "unite": "object.pathfinder.unite",
        "minus": "object.pathfinder.minusFront",
        "minus-front": "object.pathfinder.minusFront",
        "intersect": "object.pathfinder.intersect",
        "exclude": "object.pathfinder.exclude",
    }
    cmd_id = op_map.get(op.lower())
    if not cmd_id:
        raise ValueError(f"Unsupported boolean op '{op}'. Use unite, minus, intersect, or exclude.")
    cmds = [
        {"command": "select.set", "params": {"ids": ids}},
        {"command": cmd_id, "params": {}},
    ]
    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, f"draw:boolean:{op}", session_path)
    results = run_commands(cmds, input_file=path, exports=[path])
    return {"status": "ok", "projectPath": str(path), "op": op, "results": results}


def draw_blend(
    project_path: Path | str,
    ids: list[int],
    *,
    steps: int = 8,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    cmds = [
        {"command": "select.set", "params": {"ids": ids}},
        {"command": "object.blend.make", "params": {}},
        {"command": "object.blend.options", "params": {"mode": "specifiedSteps", "steps": int(steps)}},
    ]
    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, f"draw:blend:{steps}", session_path)
    run_commands(cmds, input_file=path, exports=[path])
    return {"status": "ok", "projectPath": str(path), "steps": steps}
