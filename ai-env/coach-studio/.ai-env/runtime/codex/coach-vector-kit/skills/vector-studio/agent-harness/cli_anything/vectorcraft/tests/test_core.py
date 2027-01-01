"""Unit tests for cli-anything-vectorcraft core modules."""

from __future__ import annotations

from pathlib import Path
import xml.etree.ElementTree as ET

import pytest

from cli_anything.vectorcraft.core import iconify, linter, session, stencils, theme


ICONS_DIR = Path(__file__).resolve().parents[4] / "assets" / "icons"


def test_theme_tokens_and_presets():
    t = theme.load_theme()
    assert t["colors"]["paper"].upper() == "#FAF9F6"
    assert t["colors"]["navy"].upper() == "#1B365D"
    assert t["colors"]["accent"].upper() == "#B34A1C"
    assert theme.resolve_color("accent", t) == "#B34A1C"
    assert theme.resolve_color("none", t) == "none"
    assert theme.normalize_hex("#fff") == "#FFFFFF"
    preset = theme.get_canvas_preset("cover-16x9")
    assert preset["width"] == 960.0 and preset["height"] == 540.0
    with pytest.raises(ValueError):
        theme.get_canvas_preset("nonexistent-preset")


def test_all_12_stencils_generate_valid_multilayer_svg():
    assert len(stencils.STENCILS) == 12
    for name, (_desc, builder) in stencils.STENCILS.items():
        svg_text, w, h = builder({})
        assert w > 0 and h > 0
        root = ET.fromstring(svg_text)
        g_ids = {el.attrib.get("id") for el in root if el.attrib.get("id")}
        assert "background" in g_ids, f"{name} missing background layer"
        assert "structure" in g_ids, f"{name} missing structure layer"
        assert "labels" in g_ids, f"{name} missing labels layer"
        if name != "cover-hero-16x9":
            assert "coach_only" in g_ids, f"{name} missing coach_only layer"


def test_iconify_allowlist_and_recolor():
    assert iconify.validate_icon_id("lucide:shield") == ("lucide", "shield", "ISC")
    assert iconify.validate_icon_id("tabler:chart-bar") == ("tabler", "chart-bar", "MIT")
    with pytest.raises(iconify.IconifyError):
        iconify.validate_icon_id("evilpack:icon")
    with pytest.raises(iconify.IconifyError):
        iconify.validate_icon_id("badformat")
    recolored = iconify.recolor_svg('<svg stroke="currentColor"></svg>', "#1B365D")
    assert "#1B365D" in recolored and "currentColor" not in recolored


def test_vendored_icons_valid_xml():
    svgs = sorted(ICONS_DIR.glob("*.svg"))
    assert len(svgs) == 24
    for svg_path in svgs:
        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        assert root.attrib.get("viewBox") == "0 0 24 24"


def test_session_undo_redo_and_locking(tmp_path: Path):
    sess_file = tmp_path / "session.json"
    proj = tmp_path / "demo.json"
    proj.write_text('{"v": 1}', encoding="utf-8")

    st = session.empty_session()
    session.push_undo_snapshot(st, "edit-1", '{"v": 1}')
    session.save_session(st, sess_file)
    proj.write_text('{"v": 2}', encoding="utf-8")

    res_undo = session.apply_undo(proj, sess_file)
    assert res_undo["status"] == "ok"
    assert proj.read_text(encoding="utf-8") == '{"v": 1}'

    res_redo = session.apply_redo(proj, sess_file)
    assert res_redo["status"] == "ok"
    assert proj.read_text(encoding="utf-8") == '{"v": 2}'


def test_linter_overlap_helper():
    a = {"x": 10.0, "y": 10.0, "width": 100.0, "height": 20.0}
    b = {"x": 50.0, "y": 15.0, "width": 100.0, "height": 20.0}
    c = {"x": 150.0, "y": 10.0, "width": 100.0, "height": 20.0}
    assert linter._boxes_overlap(a, b) is True
    assert linter._boxes_overlap(a, c) is False
