"""Edition-aware export pipeline separating learner/ (no coach_only) and coach/ assets."""

from __future__ import annotations

from pathlib import Path
import shutil
from typing import Any

from cli_anything.vectorcraft.utils.vectorcraft_backend import (
    VectorCraftError,
    inspect_document,
    run_commands,
)


COACH_LAYER_NAMES = {"coach_only", "coach-only", "coach"}


def _is_coach_layer(name: str) -> bool:
    norm = (name or "").strip().lower()
    return norm in COACH_LAYER_NAMES or norm.startswith("coach_only")


def _export_single_edition(
    master_path: Path,
    out_dir: Path,
    stem: str,
    edition: str,
    *,
    ppi: int = 300,
    formats: tuple[str, ...] = ("png", "svg"),
    include_master: bool = False,
) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    info = inspect_document(master_path)
    layers = info.get("layers", [])
    coach_layer_ids = [int(ly["id"]) for ly in layers if _is_coach_layer(str(ly.get("name", "")))]

    cmds: list[dict[str, Any]] = []
    if edition == "learner":
        # Hide AND delete coach_only layers in memory (never saving back over master_path)
        for cid in coach_layer_ids:
            cmds.append({"command": "layer.setProps", "params": {"id": cid, "visible": False}})
            if len(layers) > len(coach_layer_ids):
                cmds.append({"command": "layer.delete", "params": {"id": cid}})
    else:
        for cid in coach_layer_ids:
            cmds.append({"command": "layer.setProps", "params": {"id": cid, "visible": True}})

    if not cmds:
        # vectorcraft-cli run requires at least one step or export
        cmds.append({"command": "document.inspect", "params": {}})

    suffix = "" if not formats else f"_{edition}"
    written: list[str] = []
    export_paths: list[Path] = []
    for fmt in formats:
        ext = fmt.lower().lstrip(".")
        target = out_dir / f"{stem}{suffix}.{ext}"
        export_paths.append(target)

    run_commands(cmds, input_file=master_path, exports=export_paths, ppi=ppi)
    for ep in export_paths:
        if not ep.is_file() or ep.stat().st_size == 0:
            raise VectorCraftError(f"Expected export missing or empty: {ep}")
        written.append(str(ep))

    if include_master:
        master_copy = out_dir / f"{stem}.vectorcraft"
        if master_copy.resolve() != master_path.resolve():
            shutil.copy2(master_path, master_copy)
        written.append(str(master_copy))

    # Leakage safety check for learner SVG
    if edition == "learner":
        learner_svg = out_dir / f"{stem}_learner.svg"
        if learner_svg.is_file():
            svg_txt = learner_svg.read_text(encoding="utf-8", errors="replace")
            if "coach_only" in svg_txt.lower() or "COACH ONLY" in svg_txt:
                raise VectorCraftError(
                    f"Leakage detected: learner SVG '{learner_svg}' still references coach_only content."
                )

    return {
        "edition": edition,
        "outputDir": str(out_dir),
        "coachLayersStripped": len(coach_layer_ids) if edition == "learner" else 0,
        "coachLayersShown": len(coach_layer_ids) if edition == "coach" else 0,
        "files": written,
    }


def export_edition(
    master_path: Path | str,
    out_root: Path | str,
    *,
    edition: str = "both",
    stem: str | None = None,
    ppi: int = 300,
    formats: tuple[str, ...] = ("png", "svg"),
    split_dirs: bool = True,
    copy_master_to_coach: bool = True,
) -> dict[str, Any]:
    src = Path(master_path).expanduser().resolve()
    if not src.is_file():
        raise FileNotFoundError(f"Master .vectorcraft file not found: {src}")
    root = Path(out_root).expanduser().resolve()
    base_stem = stem or src.stem

    editions = ("learner", "coach") if edition == "both" else (edition,)
    results: dict[str, Any] = {"status": "ok", "masterPath": str(src), "ppi": ppi, "editions": {}}
    for ed in editions:
        target_dir = (root / ed / "assets") if split_dirs else root
        res = _export_single_edition(
            src,
            target_dir,
            base_stem,
            ed,
            ppi=ppi,
            formats=formats,
            include_master=(ed == "coach" and copy_master_to_coach),
        )
        results["editions"][ed] = res
    return results
