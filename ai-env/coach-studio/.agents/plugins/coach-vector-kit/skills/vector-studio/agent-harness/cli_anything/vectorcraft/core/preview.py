"""Honest preview-bundle/v1 producer backed by real vectorcraft-cli renders."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from cli_anything.vectorcraft import __version__
from cli_anything.vectorcraft.core.export import export_edition
from cli_anything.vectorcraft.utils import preview_bundle
from cli_anything.vectorcraft.utils.vectorcraft_backend import convert_file


RECIPES: dict[str, dict[str, Any]] = {
    "quick": {
        "description": "Fast 150 PPI PNG preview of the master .vectorcraft document.",
        "ppi": 150,
        "edition": "coach",
    },
    "editions": {
        "description": "Side-by-side learner and coach 150 PPI PNG renders for edition QA.",
        "ppi": 150,
        "edition": "both",
    },
    "print": {
        "description": "High-resolution 300 PPI PNG preview suitable for PPTX/DOCX embedding QA.",
        "ppi": 300,
        "edition": "coach",
    },
}


def list_recipes() -> dict[str, Any]:
    return {"recipes": RECIPES}


def capture_preview(
    project_path: Path | str,
    *,
    recipe: str = "quick",
    root_dir: Path | str | None = None,
    force: bool = False,
) -> dict[str, Any]:
    if recipe not in RECIPES:
        valid = ", ".join(sorted(RECIPES))
        raise ValueError(f"Unknown preview recipe '{recipe}'. Valid: {valid}")
    src = Path(project_path).expanduser().resolve()
    if not src.is_file():
        raise FileNotFoundError(f"Project file not found: {src}")

    cfg = RECIPES[recipe]
    fingerprint = preview_bundle.fingerprint_file(str(src))
    prep = preview_bundle.prepare_bundle(
        software="vectorcraft",
        recipe=recipe,
        bundle_kind="static",
        source_fingerprint=fingerprint,
        options={"ppi": cfg["ppi"], "edition": cfg["edition"]},
        harness_version=__version__,
        project_path=str(src),
        root_dir=str(root_dir) if root_dir else None,
        force=force,
    )
    if prep.get("cached"):
        manifest = prep["manifest"]
        return {
            "status": "ok",
            "cached": True,
            "bundle_id": prep["bundle_id"],
            "bundle_dir": prep["bundle_dir"],
            "manifest_path": prep["manifest_path"],
            "summary_path": prep["summary_path"],
            "artifacts": manifest.get("artifacts", []),
        }

    bundle_dir = prep["bundle_dir"]
    artifacts_dir = Path(prep["artifacts_dir"])
    artifact_records: list[dict[str, Any]] = []

    if cfg["edition"] == "both":
        export_edition(
            src,
            artifacts_dir,
            edition="both",
            stem="preview",
            ppi=int(cfg["ppi"]),
            formats=("png",),
            split_dirs=False,
            copy_master_to_coach=False,
        )
        for role, fname in (("learner", "preview_learner.png"), ("coach", "preview_coach.png")):
            fpath = artifacts_dir / fname
            artifact_records.append(
                preview_bundle.artifact_record(
                    bundle_dir=bundle_dir,
                    path=str(fpath),
                    artifact_id=f"{role}-png",
                    role=role,
                    kind="image",
                    label=f"{role.title()} edition ({cfg['ppi']} PPI)",
                    media_type="image/png",
                )
            )
    else:
        out_png = artifacts_dir / "preview.png"
        convert_file(src, out_png, ppi=int(cfg["ppi"]))
        artifact_records.append(
            preview_bundle.artifact_record(
                bundle_dir=bundle_dir,
                path=str(out_png),
                artifact_id="hero-png",
                role="hero",
                kind="image",
                label=f"Master render ({cfg['ppi']} PPI)",
                media_type="image/png",
            )
        )

    manifest = preview_bundle.finalize_bundle(
        bundle_dir=bundle_dir,
        bundle_id=prep["bundle_id"],
        bundle_kind="static",
        software="vectorcraft",
        recipe=recipe,
        source={"path": str(src), "fingerprint": fingerprint},
        artifacts=artifact_records,
        summary={
            "status": "ok",
            "headline": f"Rendered {src.name} with recipe '{recipe}' ({cfg['ppi']} PPI).",
            "project_path": str(src),
            "recipe": recipe,
        },
        cache_key=prep["cache_key"],
        generator={"name": "cli-anything-vectorcraft", "version": __version__, "backend": "vectorcraft-cli"},
        status="ok",
    )
    return {
        "status": "ok",
        "cached": False,
        "bundle_id": manifest["bundle_id"],
        "bundle_dir": manifest["_bundle_dir"],
        "manifest_path": manifest["_manifest_path"],
        "summary_path": manifest["_summary_path"],
        "artifacts": manifest["artifacts"],
    }


def latest_preview(
    project_path: Path | str,
    *,
    recipe: str = "quick",
    root_dir: Path | str | None = None,
) -> dict[str, Any]:
    src = Path(project_path).expanduser().resolve()
    manifest = preview_bundle.find_latest_manifest(
        software="vectorcraft",
        recipe=recipe,
        project_path=str(src),
        root_dir=str(root_dir) if root_dir else None,
    )
    if not manifest:
        return {"status": "missing", "message": f"No preview bundles found for {src.name} ({recipe})."}
    return {
        "status": "ok",
        "bundle_id": manifest.get("bundle_id"),
        "bundle_dir": manifest["_bundle_dir"],
        "manifest_path": manifest["_manifest_path"],
        "artifacts": manifest.get("artifacts", []),
    }
