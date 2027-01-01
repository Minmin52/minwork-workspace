"""Real VectorCraft backend wrapper: headless vectorcraft-cli + TCP control client."""

from __future__ import annotations

import json
import os
from pathlib import Path
import socket
import subprocess
import tempfile
from typing import Any


DEFAULT_INSTALL_ROOT = Path(r"D:\Antigravity\tools\vectorcraft\current")


class VectorCraftError(RuntimeError):
    """Raised when vectorcraft-cli or the live control channel fails."""


def find_vectorcraft_cli() -> Path:
    env_override = os.environ.get("VECTORCRAFT_CLI_PATH")
    if env_override:
        cand = Path(env_override)
        if cand.is_file():
            return cand
        raise VectorCraftError(f"VECTORCRAFT_CLI_PATH does not exist: {cand}")
    default_cli = DEFAULT_INSTALL_ROOT / "vectorcraft-cli.exe"
    if default_cli.is_file():
        return default_cli
    raise VectorCraftError(
        f"vectorcraft-cli.exe not found at {default_cli}. "
        "Run coach-studio/scripts/install-vectorcraft.ps1 first."
    )


def find_vectorcraft_gui() -> Path:
    env_override = os.environ.get("VECTORCRAFT_GUI_PATH")
    if env_override:
        cand = Path(env_override)
        if cand.is_file():
            return cand
        raise VectorCraftError(f"VECTORCRAFT_GUI_PATH does not exist: {cand}")
    default_gui = DEFAULT_INSTALL_ROOT / "vectorcraft.exe"
    if default_gui.is_file():
        return default_gui
    raise VectorCraftError(
        f"vectorcraft.exe not found at {default_gui}. "
        "Run coach-studio/scripts/install-vectorcraft.ps1 first."
    )


def is_available() -> bool:
    try:
        find_vectorcraft_cli()
        return True
    except VectorCraftError:
        return False


def parse_json_lines(stdout: str) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for raw in stdout.splitlines():
        line = raw.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if isinstance(obj, dict):
                records.append(obj)
        except json.JSONDecodeError:
            continue
    return records


def run_commands(
    commands: list[dict[str, Any]],
    *,
    input_file: Path | str | None = None,
    exports: list[Path | str] | None = None,
    ppi: int | None = None,
    scale: float | None = None,
    width: int | None = None,
    height: int | None = None,
    background: str | None = None,
    timeout: int = 120,
) -> list[dict[str, Any]]:
    """Run a batch of commands via `vectorcraft-cli run` using a temp UTF-8 JSON file."""
    cli = find_vectorcraft_cli()
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".vc-cmds.json",
            encoding="utf-8",
            delete=False,
        ) as fh:
            json.dump(commands, fh, ensure_ascii=False, indent=2)
            tmp_path = Path(fh.name)

        args = [str(cli), "run"]
        if input_file is not None:
            args.extend(["--in", str(input_file)])
        args.extend(["--commands", str(tmp_path)])
        for exp in exports or []:
            exp_path = Path(exp)
            exp_path.parent.mkdir(parents=True, exist_ok=True)
            args.extend(["--export", str(exp_path)])
        if ppi is not None:
            args.extend(["--ppi", str(ppi)])
        if scale is not None:
            args.extend(["--scale", str(scale)])
        if width is not None:
            args.extend(["--width", str(width)])
        if height is not None:
            args.extend(["--height", str(height)])
        if background is not None:
            args.extend(["--background", background])

        proc = subprocess.run(
            args,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        if proc.returncode != 0:
            raise VectorCraftError(
                f"vectorcraft-cli run failed (exit {proc.returncode}): "
                f"{proc.stderr.strip() or proc.stdout.strip()}"
            )
        return parse_json_lines(proc.stdout)
    finally:
        if tmp_path and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass


def convert_file(
    src: Path | str,
    dst: Path | str,
    *,
    ppi: int | None = None,
    scale: float | None = None,
    width: int | None = None,
    height: int | None = None,
    background: str | None = None,
    outline_text: bool = False,
    decimals: int | None = None,
    timeout: int = 120,
) -> dict[str, Any]:
    cli = find_vectorcraft_cli()
    dst_path = Path(dst)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    args = [str(cli), "convert", str(src), str(dst_path)]
    if ppi is not None:
        args.extend(["--ppi", str(ppi)])
    if scale is not None:
        args.extend(["--scale", str(scale)])
    if width is not None:
        args.extend(["--width", str(width)])
    if height is not None:
        args.extend(["--height", str(height)])
    if background is not None:
        args.extend(["--background", background])
    if outline_text:
        args.append("--outline-text")
    if decimals is not None:
        args.extend(["--decimals", str(decimals)])

    proc = subprocess.run(
        args,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    if proc.returncode != 0:
        raise VectorCraftError(
            f"vectorcraft-cli convert failed (exit {proc.returncode}): "
            f"{proc.stderr.strip() or proc.stdout.strip()}"
        )
    records = parse_json_lines(proc.stdout)
    return records[-1] if records else {"path": str(dst_path)}


def inspect_document(project_path: Path | str) -> dict[str, Any]:
    results = run_commands(
        [{"command": "document.inspect", "params": {}}],
        input_file=project_path,
    )
    for rec in reversed(results):
        if rec.get("command") == "document.inspect" and isinstance(rec.get("result"), dict):
            return rec["result"]
    raise VectorCraftError(f"document.inspect returned no result for {project_path}")


def list_commands() -> list[dict[str, Any]]:
    cli = find_vectorcraft_cli()
    proc = subprocess.run(
        [str(cli), "commands"],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    if proc.returncode != 0:
        raise VectorCraftError(f"vectorcraft-cli commands failed: {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def get_file_info(path: Path | str) -> dict[str, Any]:
    cli = find_vectorcraft_cli()
    proc = subprocess.run(
        [str(cli), "info", str(path)],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    if proc.returncode != 0:
        raise VectorCraftError(f"vectorcraft-cli info failed: {proc.stderr.strip()}")
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"raw": proc.stdout.strip()}


class ControlClient:
    """Loopback TCP JSON-lines client for `vectorcraft.exe --control <port>`."""

    def __init__(self, host: str = "127.0.0.1", port: int = 7979, token: str = "", timeout: float = 15.0):
        self.host = host
        self.port = port
        self.token = token
        self.timeout = timeout
        self._sock: socket.socket | None = None
        self._file: Any = None
        self._seq = 0

    def connect(self) -> dict[str, Any]:
        self._sock = socket.create_connection((self.host, self.port), timeout=self.timeout)
        self._sock.settimeout(self.timeout)
        self._file = self._sock.makefile("r", encoding="utf-8")
        if self.token:
            return self.request("auth", {"token": self.token})
        return {"authenticated": False}

    def request(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        if self._sock is None or self._file is None:
            raise VectorCraftError("ControlClient is not connected.")
        self._seq += 1
        payload = {"id": self._seq, "method": method, "params": params or {}}
        line = json.dumps(payload, ensure_ascii=False) + "\n"
        self._sock.sendall(line.encode("utf-8"))
        raw = self._file.readline()
        if not raw:
            raise VectorCraftError(f"Control connection closed while awaiting '{method}'.")
        resp = json.loads(raw)
        if not resp.get("ok"):
            raise VectorCraftError(f"Control error on '{method}': {resp.get('error', resp)}")
        return resp.get("result", {})

    def close(self) -> None:
        if self._file is not None:
            try:
                self._file.close()
            except OSError:
                pass
            self._file = None
        if self._sock is not None:
            try:
                self._sock.close()
            except OSError:
                pass
            self._sock = None

    def __enter__(self) -> "ControlClient":
        self.connect()
        return self

    def __exit__(self, *_args: Any) -> None:
        self.close()
