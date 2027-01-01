"""Locked JSON session state with undo/redo history for cli-anything-vectorcraft."""

from __future__ import annotations

import base64
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import time
from typing import Any, Iterator


DEFAULT_SESSION_DIR = Path(r"D:\Antigravity\tools\vectorcraft\runtime")
MAX_HISTORY = 50


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@contextmanager
def file_lock(target_path: Path, timeout: float = 5.0) -> Iterator[None]:
    """Cross-platform advisory lock file guarding concurrent JSON writes."""
    lock_path = target_path.with_suffix(target_path.suffix + ".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + timeout
    fd: int | None = None
    while True:
        try:
            fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode("ascii"))
            break
        except FileExistsError:
            if time.monotonic() >= deadline:
                raise TimeoutError(f"Timed out acquiring lock: {lock_path}")
            time.sleep(0.05)
    try:
        yield
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except OSError:
                pass
        try:
            lock_path.unlink(missing_ok=True)
        except OSError:
            pass


def atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + f".{os.getpid()}.tmp")
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    tmp_path.write_text(text, encoding="utf-8")
    os.replace(str(tmp_path), str(path))


def default_session_path(override: str | Path | None = None) -> Path:
    if override:
        return Path(override).expanduser().resolve()
    env = os.environ.get("VECTORCRAFT_SESSION_FILE")
    if env:
        return Path(env).expanduser().resolve()
    return DEFAULT_SESSION_DIR / "cli-session.json"


def empty_session() -> dict[str, Any]:
    return {
        "schemaVersion": 1,
        "projectPath": None,
        "preset": None,
        "modified": False,
        "updatedAt": _now_iso(),
        "undoStack": [],
        "redoStack": [],
        "lastAction": None,
    }


def load_session(session_path: Path | None = None) -> dict[str, Any]:
    path = default_session_path(session_path)
    if not path.is_file():
        return empty_session()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return empty_session()
        base = empty_session()
        base.update(data)
        return base
    except (OSError, json.JSONDecodeError):
        return empty_session()


def save_session(state: dict[str, Any], session_path: Path | None = None) -> Path:
    path = default_session_path(session_path)
    state["updatedAt"] = _now_iso()
    with file_lock(path):
        atomic_write_json(path, state)
    return path


def push_undo_snapshot(
    state: dict[str, Any],
    snapshot_label: str,
    project_snapshot: str | bytes,
    *,
    clear_redo: bool = True,
) -> dict[str, Any]:
    undo = list(state.get("undoStack", []))
    entry: dict[str, Any] = {
        "label": snapshot_label,
        "timestamp": _now_iso(),
    }
    if isinstance(project_snapshot, (bytes, bytearray)):
        entry["projectB64"] = base64.b64encode(bytes(project_snapshot)).decode("ascii")
    else:
        entry["projectJson"] = project_snapshot
    undo.append(entry)
    if len(undo) > MAX_HISTORY:
        undo = undo[-MAX_HISTORY:]
    state["undoStack"] = undo
    if clear_redo:
        state["redoStack"] = []
    state["lastAction"] = snapshot_label
    state["modified"] = True
    return state


def _snapshot_entry_from_file(label: str, project_path: Path) -> dict[str, Any]:
    entry: dict[str, Any] = {"label": label, "timestamp": _now_iso()}
    if project_path.is_file():
        raw = project_path.read_bytes()
        entry["projectB64"] = base64.b64encode(raw).decode("ascii")
    else:
        entry["projectB64"] = ""
    return entry


def _restore_entry_to_file(entry: dict[str, Any], project_path: Path) -> None:
    if "projectB64" in entry:
        project_path.write_bytes(base64.b64decode(entry["projectB64"].encode("ascii")))
    else:
        project_path.write_text(str(entry.get("projectJson", "")), encoding="utf-8")


def apply_undo(project_path: Path, session_path: Path | None = None) -> dict[str, Any]:
    state = load_session(session_path)
    undo = list(state.get("undoStack", []))
    if not undo:
        return {"status": "empty", "message": "Undo stack is empty."}
    redo = list(state.get("redoStack", []))
    entry = undo.pop()
    redo.append(_snapshot_entry_from_file(entry["label"], project_path))
    _restore_entry_to_file(entry, project_path)
    state["undoStack"] = undo
    state["redoStack"] = redo[-MAX_HISTORY:]
    state["lastAction"] = f"undo:{entry['label']}"
    save_session(state, session_path)
    return {"status": "ok", "undone": entry["label"], "remainingUndo": len(undo)}


def apply_redo(project_path: Path, session_path: Path | None = None) -> dict[str, Any]:
    state = load_session(session_path)
    redo = list(state.get("redoStack", []))
    if not redo:
        return {"status": "empty", "message": "Redo stack is empty."}
    undo = list(state.get("undoStack", []))
    entry = redo.pop()
    undo.append(_snapshot_entry_from_file(entry["label"], project_path))
    _restore_entry_to_file(entry, project_path)
    state["undoStack"] = undo[-MAX_HISTORY:]
    state["redoStack"] = redo
    state["lastAction"] = f"redo:{entry['label']}"
    save_session(state, session_path)
    return {"status": "ok", "redone": entry["label"], "remainingRedo": len(redo)}
