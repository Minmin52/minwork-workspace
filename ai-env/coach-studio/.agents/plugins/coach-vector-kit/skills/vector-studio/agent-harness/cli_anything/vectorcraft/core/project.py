"""Project lifecycle operations for .vectorcraft documents."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from cli_anything.vectorcraft.core.session import (
    load_session,
    push_undo_snapshot,
    save_session,
)
from cli_anything.vectorcraft.core.theme import (
    STANDARD_LAYERS,
    get_canvas_preset,
    load_theme,
    resolve_color,
)
from cli_anything.vectorcraft.utils.vectorcraft_backend import (
    inspect_document,
    run_commands,
)


def create_project(
    output_path: Path | str,
    *,
    preset: str = "slide-split",
    title: str | None = None,
    width: float | None = None,
    height: float | None = None,
    background: str | None = None,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    cfg = get_canvas_preset(preset)
    theme = load_theme()
    w = float(width if width is not None else cfg["width"])
    h = float(height if height is not None else cfg["height"])
    bg_token = background if background is not None else cfg["default_bg"]
    bg_hex = resolve_color(bg_token, theme)
    out = Path(output_path).expanduser().resolve()
    doc_title = title or out.stem

    commands: list[dict[str, Any]] = [
        {"command": "file.new", "params": {"name": doc_title, "width": w, "height": h}},
        {"command": "layer.setProps", "params": {"name": "background"}},
    ]
    if bg_hex != "none":
        commands.extend([
            {"command": "appearance.setNewArt", "params": {"fill": {"color": bg_hex}, "stroke": {"none": True}}},
            {"command": "shape.rectangle", "params": {"x": 0, "y": 0, "width": w, "height": h}},
        ])
    for layer_name in STANDARD_LAYERS[1:]:
        commands.append({"command": "layer.new", "params": {"name": layer_name, "top": True}})
    # Leave `structure` or `labels` ready; keep coach_only separate
    commands.append({"command": "document.inspect", "params": {}})

    if dry_run:
        return {
            "status": "dry_run",
            "projectPath": str(out),
            "preset": preset,
            "width": w,
            "height": h,
            "background": bg_hex,
            "commandCount": len(commands),
        }

    out.parent.mkdir(parents=True, exist_ok=True)
    run_commands(commands, exports=[out])

    state = load_session(session_path)
    state["projectPath"] = str(out)
    state["preset"] = preset
    state["modified"] = False
    state["lastAction"] = f"project:new:{out.name}"
    state["undoStack"] = []
    state["redoStack"] = []
    save_session(state, session_path)

    info = inspect_document(out)
    return {
        "status": "ok",
        "projectPath": str(out),
        "preset": preset,
        "title": doc_title,
        "width": w,
        "height": h,
        "background": bg_hex,
        "layers": [ly.get("name") for ly in info.get("layers", [])],
        "objects": info.get("objects", 0),
    }


def open_project(project_path: Path | str, *, session_path: Path | None = None) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Project file not found: {path}")
    info = inspect_document(path)
    state = load_session(session_path)
    state["projectPath"] = str(path)
    state["modified"] = False
    state["lastAction"] = f"project:open:{path.name}"
    save_session(state, session_path)
    return {
        "status": "ok",
        "projectPath": str(path),
        "title": info.get("fileInfoTitle") or path.stem,
        "artboards": info.get("artboards", []),
        "layers": [
            {
                "id": ly.get("id"),
                "name": ly.get("name"),
                "visible": ly.get("visible"),
                "locked": ly.get("locked"),
                "children": len(ly.get("children", [])),
            }
            for ly in info.get("layers", [])
        ],
        "objects": info.get("objects", 0),
    }


def project_info(project_path: Path | str) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Project file not found: {path}")
    info = inspect_document(path)
    return {
        "projectPath": str(path),
        "fileSizeBytes": path.stat().st_size,
        "title": info.get("fileInfoTitle") or path.stem,
        "units": info.get("units"),
        "colorMode": info.get("colorMode"),
        "artboards": info.get("artboards", []),
        "objects": info.get("objects", 0),
        "layers": [
            {
                "id": ly.get("id"),
                "name": ly.get("name"),
                "visible": ly.get("visible"),
                "locked": ly.get("locked"),
                "children": len(ly.get("children", [])),
                "bounds": ly.get("bounds"),
            }
            for ly in info.get("layers", [])
        ],
    }


def record_mutation_snapshot(project_path: Path, label: str, session_path: Path | None = None) -> None:
    if not project_path.is_file():
        return
    state = load_session(session_path)
    state["projectPath"] = str(project_path.resolve())
    push_undo_snapshot(state, label, project_path.read_bytes())
    save_session(state, session_path)


def save_project_copy(
    project_path: Path | str,
    dest_path: Path | str | None = None,
    *,
    session_path: Path | None = None,
) -> dict[str, Any]:
    src = Path(project_path).expanduser().resolve()
    if not src.is_file():
        raise FileNotFoundError(f"Project file not found: {src}")
    dst = Path(dest_path).expanduser().resolve() if dest_path else src
    if dst != src:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes())
    state = load_session(session_path)
    state["projectPath"] = str(dst)
    state["modified"] = False
    state["lastAction"] = f"project:save:{dst.name}"
    save_session(state, session_path)
    return {"status": "ok", "projectPath": str(dst), "bytes": dst.stat().st_size}
