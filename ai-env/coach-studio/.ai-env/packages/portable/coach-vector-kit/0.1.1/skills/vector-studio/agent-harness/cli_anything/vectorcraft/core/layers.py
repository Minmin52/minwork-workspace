"""Layer management commands for .vectorcraft documents."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from cli_anything.vectorcraft.core.project import record_mutation_snapshot
from cli_anything.vectorcraft.utils.vectorcraft_backend import (
    VectorCraftError,
    inspect_document,
    run_commands,
)


def list_layers(project_path: Path | str) -> list[dict[str, Any]]:
    info = inspect_document(project_path)
    return [
        {
            "id": ly.get("id"),
            "name": ly.get("name"),
            "visible": bool(ly.get("visible", True)),
            "locked": bool(ly.get("locked", False)),
            "children": len(ly.get("children", [])),
            "bounds": ly.get("bounds"),
        }
        for ly in info.get("layers", [])
    ]


def find_layer_id(project_path: Path | str, name_or_id: str | int) -> int:
    layers = list_layers(project_path)
    target = str(name_or_id)
    for ly in layers:
        if str(ly["id"]) == target or ly["name"] == target:
            return int(ly["id"])
    raise VectorCraftError(f"Layer '{name_or_id}' not found in {project_path}.")


def add_layer(
    project_path: Path | str,
    name: str,
    *,
    visible: bool = True,
    locked: bool = False,
    top: bool = True,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    cmds = [{"command": "layer.new", "params": {"name": name, "visible": visible, "locked": locked, "top": top}}]
    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, f"layer:add:{name}", session_path)
    results = run_commands(cmds, input_file=path, exports=[path])
    new_id = None
    for rec in results:
        if rec.get("command") == "layer.new" and isinstance(rec.get("result"), dict):
            new_id = rec["result"].get("id")
    return {"status": "ok", "projectPath": str(path), "layer": {"id": new_id, "name": name, "visible": visible, "locked": locked}}


def toggle_layer(
    project_path: Path | str,
    name_or_id: str | int,
    *,
    visible: bool | None = None,
    locked: bool | None = None,
    dry_run: bool = False,
    session_path: Path | None = None,
) -> dict[str, Any]:
    path = Path(project_path).expanduser().resolve()
    layers = list_layers(path)
    target = str(name_or_id)
    matched = next((ly for ly in layers if str(ly["id"]) == target or ly["name"] == target), None)
    if matched is None:
        raise VectorCraftError(f"Layer '{name_or_id}' not found in {path}.")
    new_visible = (not matched["visible"]) if visible is None else visible
    params: dict[str, Any] = {"id": matched["id"], "visible": new_visible}
    if locked is not None:
        params["locked"] = locked
    cmds = [{"command": "layer.setProps", "params": params}]
    if dry_run:
        return {"status": "dry_run", "projectPath": str(path), "commands": cmds}
    record_mutation_snapshot(path, f"layer:toggle:{matched['name']}", session_path)
    run_commands(cmds, input_file=path, exports=[path])
    return {
        "status": "ok",
        "projectPath": str(path),
        "layer": {
            "id": matched["id"],
            "name": matched["name"],
            "visible": new_visible,
            "locked": locked if locked is not None else matched["locked"],
        },
    }
