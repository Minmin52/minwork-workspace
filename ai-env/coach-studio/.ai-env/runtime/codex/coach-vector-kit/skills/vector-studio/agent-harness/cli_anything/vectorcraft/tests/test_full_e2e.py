"""End-to-end tests against real vectorcraft-cli.exe and installed cli-anything-vectorcraft."""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from PIL import Image, ImageChops
import pytest

from cli_anything.vectorcraft.core import studio
from cli_anything.vectorcraft.utils.vectorcraft_backend import is_available


def _resolve_cli() -> list[str]:
    exe = shutil.which("cli-anything-vectorcraft")
    if exe:
        return [exe]
    venv_exe = Path(r"D:\Antigravity\tools\venvs\coach-vector-kit\Scripts\cli-anything-vectorcraft.exe")
    if venv_exe.is_file():
        return [str(venv_exe)]
    if os.environ.get("CLI_ANYTHING_FORCE_INSTALLED") == "1":
        raise AssertionError("CLI_ANYTHING_FORCE_INSTALLED=1 but cli-anything-vectorcraft executable not found.")
    return [sys.executable, "-m", "cli_anything.vectorcraft"]


def _run_cli(args: list[str], env_extra: dict[str, str] | None = None) -> dict:
    cmd = _resolve_cli() + ["--json"] + args
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    res = subprocess.run(
        cmd,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
    )
    assert res.returncode == 0, f"{cmd} failed ({res.returncode}):\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
    return json.loads(res.stdout)


@pytest.mark.skipif(not is_available(), reason="vectorcraft-cli.exe not installed")
def test_e2e_project_draw_vietnamese_and_lint(tmp_path: Path):
    env_extra = {"VECTORCRAFT_SESSION_FILE": str(tmp_path / "sess.json")}
    proj = tmp_path / "vn_demo.vectorcraft"
    created = _run_cli(["project", "new", str(proj), "--preset", "slide-split", "--background", "paper"], env_extra)
    assert created["status"] == "ok"
    assert proj.is_file()

    _run_cli(
        ["-p", str(proj), "draw", "shape", "rect", "--x", "40", "--y", "140", "--width", "260", "--height", "90", "--fill", "surface", "--stroke", "navy"],
        env_extra,
    )
    _run_cli(
        ["-p", str(proj), "draw", "text", "Tổng chi phí sở hữu (TCO) — Đặc tả", "--x", "48", "--y", "72", "--size", "22", "--color", "navy"],
        env_extra,
    )
    _run_cli(
        ["-p", str(proj), "draw", "text", "COACH_ONLY_NOTE", "--x", "48", "--y", "320", "--size", "14", "--color", "accent", "--layer", "coach_only"],
        env_extra,
    )

    lint = _run_cli(["lint", str(proj)], env_extra)
    assert lint["status"] == "PASS", lint


@pytest.mark.skipif(not is_available(), reason="vectorcraft-cli.exe not installed")
def test_e2e_stencil_edition_export_and_preview(tmp_path: Path):
    env_extra = {"VECTORCRAFT_SESSION_FILE": str(tmp_path / "sess.json")}
    master = tmp_path / "iceberg.vectorcraft"
    placed = _run_cli(["stencil", "place", "iceberg-tco", "--out", str(master)], env_extra)
    assert placed["status"] == "ok"
    assert master.is_file()

    lint = _run_cli(["lint", str(master)], env_extra)
    assert lint["status"] == "PASS", lint

    pkg = tmp_path / "pkg"
    exp = _run_cli(["export", "edition", str(master), "--out", str(pkg), "--edition", "both", "--ppi", "150"], env_extra)
    assert exp["status"] == "ok"

    learner_svg = pkg / "learner" / "assets" / "iceberg_learner.svg"
    coach_svg = pkg / "coach" / "assets" / "iceberg_coach.svg"
    learner_png = pkg / "learner" / "assets" / "iceberg_learner.png"
    coach_png = pkg / "coach" / "assets" / "iceberg_coach.png"
    coach_master = pkg / "coach" / "assets" / "iceberg.vectorcraft"

    assert learner_svg.is_file() and coach_svg.is_file()
    assert learner_png.is_file() and coach_png.is_file()
    assert coach_master.is_file()

    l_txt = learner_svg.read_text(encoding="utf-8")
    c_txt = coach_svg.read_text(encoding="utf-8")
    assert "COACH KEY" not in l_txt and "coach_only" not in l_txt.lower()
    assert "COACH KEY" in c_txt

    with Image.open(learner_png) as li, Image.open(coach_png) as ci:
        assert li.size == ci.size and li.width >= 1000
        diff = ImageChops.difference(li.convert("RGB"), ci.convert("RGB"))
        assert diff.getbbox() is not None, "Learner and coach PNGs must differ visually!"

    prev = _run_cli(["preview", "capture", str(master), "--recipe", "editions"], env_extra)
    assert prev["status"] == "ok"
    assert Path(prev["manifest_path"]).is_file()

    latest = _run_cli(["preview", "latest", str(master), "--recipe", "editions"], env_extra)
    assert latest["status"] == "ok"
    assert latest["bundle_dir"] == prev["bundle_dir"]


@pytest.mark.skipif(not is_available(), reason="vectorcraft-cli.exe not installed")
def test_e2e_live_studio_control_smoke(tmp_path: Path):
    res = studio.launch_studio(port=17979, read_root=tmp_path, write_root=tmp_path, wait_seconds=12.0)
    try:
        assert res["status"] == "running", res
        assert res["authenticated"] is True
        st = studio.studio_status()
        assert st["connected"] is True
    finally:
        studio.detach_studio(stop_process=True)
