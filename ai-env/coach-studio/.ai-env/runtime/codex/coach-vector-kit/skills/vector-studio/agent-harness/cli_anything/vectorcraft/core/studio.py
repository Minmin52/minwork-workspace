"""Opt-in live VectorCraft GUI co-editing bridge over the loopback JSON control channel."""

from __future__ import annotations

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import secrets
import subprocess
import time
from typing import Any

from cli_anything.vectorcraft.core.session import atomic_write_json
from cli_anything.vectorcraft.utils.vectorcraft_backend import (
    ControlClient,
    VectorCraftError,
    find_vectorcraft_gui,
)


RUNTIME_DIR = Path(r"D:\Antigravity\tools\vectorcraft\runtime")
STUDIO_STATE_FILE = RUNTIME_DIR / "studio-session.json"


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load_state() -> dict[str, Any] | None:
    if not STUDIO_STATE_FILE.is_file():
        return None
    try:
        return json.loads(STUDIO_STATE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _connect(state: dict[str, Any], timeout: float = 5.0) -> ControlClient:
    client = ControlClient(
        host=state.get("host", "127.0.0.1"),
        port=int(state["port"]),
        token=str(state.get("token", "")),
        timeout=timeout,
    )
    client.connect()
    return client


def launch_studio(
    *,
    port: int = 7979,
    read_root: Path | str | None = None,
    write_root: Path | str | None = None,
    open_file: Path | str | None = None,
    wait_seconds: float = 15.0,
) -> dict[str, Any]:
    gui = find_vectorcraft_gui()
    RUNTIME_DIR.mkdir(parents=True, exist_ok=True)
    token = secrets.token_hex(32)  # 64-digit hexadecimal control token

    r_root = Path(read_root or r"D:\Workspace\local\coach-studio").expanduser().resolve()
    w_root = Path(write_root or r"D:\Workspace\local\coach-studio").expanduser().resolve()
    r_root.mkdir(parents=True, exist_ok=True)
    w_root.mkdir(parents=True, exist_ok=True)

    args = [
        str(gui),
        "--control",
        str(port),
        "--automation-read-root",
        str(r_root),
        "--automation-write-root",
        str(w_root),
    ]
    if open_file:
        args.append(str(Path(open_file).expanduser().resolve()))

    env = os.environ.copy()
    env["VECTORCRAFT_CONTROL_TOKEN"] = token

    proc = subprocess.Popen(
        args,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=getattr(subprocess, "DETACHED_PROCESS", 0)
        | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
    )

    state: dict[str, Any] = {
        "pid": proc.pid,
        "host": "127.0.0.1",
        "port": int(port),
        "token": token,
        "readRoot": str(r_root),
        "writeRoot": str(w_root),
        "startedAt": _now_iso(),
        "openFile": str(open_file) if open_file else None,
    }
    atomic_write_json(STUDIO_STATE_FILE, state)

    deadline = time.monotonic() + wait_seconds
    last_err = ""
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            STUDIO_STATE_FILE.unlink(missing_ok=True)
            raise VectorCraftError(f"VectorCraft GUI exited early with code {proc.returncode}.")
        try:
            with _connect(state, timeout=2.0) as client:
                ui = client.request("ui.inspect", {})
                return {
                    "status": "running",
                    "pid": proc.pid,
                    "host": "127.0.0.1",
                    "port": int(port),
                    "authenticated": True,
                    "readRoot": str(r_root),
                    "writeRoot": str(w_root),
                    "uiSummary": {"keys": sorted(ui.keys())[:10]},
                }
        except Exception as exc:
            last_err = str(exc)
            time.sleep(0.35)

    return {
        "status": "starting_or_timeout",
        "pid": proc.pid,
        "port": int(port),
        "authenticated": False,
        "error": last_err,
    }


def studio_status() -> dict[str, Any]:
    state = _load_state()
    if not state:
        return {"status": "stopped", "connected": False}
    try:
        with _connect(state, timeout=2.5) as client:
            ui = client.request("ui.inspect", {})
            return {
                "status": "running",
                "connected": True,
                "pid": state.get("pid"),
                "host": state.get("host", "127.0.0.1"),
                "port": state.get("port"),
                "readRoot": state.get("readRoot"),
                "writeRoot": state.get("writeRoot"),
                "startedAt": state.get("startedAt"),
                "uiKeys": sorted(ui.keys())[:10],
            }
    except Exception as exc:
        return {
            "status": "unreachable",
            "connected": False,
            "pid": state.get("pid"),
            "port": state.get("port"),
            "error": str(exc),
        }


def attach_studio(port: int, token: str, *, host: str = "127.0.0.1") -> dict[str, Any]:
    state = {
        "pid": None,
        "host": host,
        "port": int(port),
        "token": token,
        "startedAt": _now_iso(),
    }
    with _connect(state, timeout=5.0) as client:
        client.request("ui.inspect", {})
    atomic_write_json(STUDIO_STATE_FILE, state)
    return {"status": "attached", "host": host, "port": int(port), "authenticated": True}


def exec_studio(method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
    state = _load_state()
    if not state:
        raise VectorCraftError("No active studio session. Run `studio launch` or `studio attach` first.")
    with _connect(state, timeout=20.0) as client:
        result = client.request(method, params or {})
    return {"status": "ok", "method": method, "result": result}


def screenshot_studio(out_path: Path | str) -> dict[str, Any]:
    target = Path(out_path).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    res = exec_studio("ui.screenshot", {"path": str(target)})
    return {"status": "ok", "path": str(target), "result": res.get("result")}


def detach_studio(*, stop_process: bool = False) -> dict[str, Any]:
    state = _load_state()
    if not state:
        return {"status": "already_stopped"}
    pid = state.get("pid")
    stopped = False
    if stop_process and pid:
        try:
            subprocess.run(
                ["taskkill", "/PID", str(pid), "/T", "/F"],
                stdin=subprocess.DEVNULL,
                capture_output=True,
                timeout=10,
            )
            stopped = True
        except Exception:
            stopped = False
    STUDIO_STATE_FILE.unlink(missing_ok=True)
    return {"status": "detached", "pid": pid, "stoppedProcess": stopped}
