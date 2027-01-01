"""Click CLI + REPL entry point for cli-anything-vectorcraft."""

from __future__ import annotations

import json
from pathlib import Path
import shlex
import sys
from typing import Any

sys.dont_write_bytecode = True

import click

from cli_anything.vectorcraft import __version__
from cli_anything.vectorcraft.core import draw as draw_mod
from cli_anything.vectorcraft.core import export as export_mod
from cli_anything.vectorcraft.core import iconify as iconify_mod
from cli_anything.vectorcraft.core import layers as layers_mod
from cli_anything.vectorcraft.core import linter as linter_mod
from cli_anything.vectorcraft.core import preview as preview_mod
from cli_anything.vectorcraft.core import project as project_mod
from cli_anything.vectorcraft.core import session as session_mod
from cli_anything.vectorcraft.core import stencils as stencils_mod
from cli_anything.vectorcraft.core import studio as studio_mod
from cli_anything.vectorcraft.core.theme import CANVAS_PRESETS
from cli_anything.vectorcraft.utils.repl_skin import ReplSkin
from cli_anything.vectorcraft.utils.vectorcraft_backend import is_available


def _emit(ctx: click.Context, payload: Any, human: str | None = None) -> None:
    if ctx.obj and ctx.obj.get("json"):
        click.echo(json.dumps(payload, ensure_ascii=False, indent=2))
    elif human is not None:
        click.echo(human)
    else:
        click.echo(json.dumps(payload, ensure_ascii=False, indent=2))


def _resolve_project(ctx: click.Context, explicit: str | None = None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    ctx_proj = ctx.obj.get("project") if ctx.obj else None
    if ctx_proj:
        return Path(ctx_proj).expanduser().resolve()
    state = session_mod.load_session()
    if state.get("projectPath"):
        return Path(state["projectPath"]).expanduser().resolve()
    raise click.ClickException("No active project. Pass --project FILE or run `project new` / `project open`.")


@click.group(invoke_without_command=True)
@click.option("--project", "-p", type=click.Path(), help="Path to active .vectorcraft document.")
@click.option("--json", "as_json", is_flag=True, help="Output machine-readable JSON.")
@click.option("--dry-run", is_flag=True, help="Preview mutations without writing files.")
@click.version_option(version=__version__, prog_name="cli-anything-vectorcraft")
@click.pass_context
def cli(ctx: click.Context, project: str | None, as_json: bool, dry_run: bool) -> None:
    """High-level editorial CLI-Anything harness for VectorCraft in coach-studio."""
    ctx.ensure_object(dict)
    ctx.obj["project"] = project
    ctx.obj["json"] = as_json
    ctx.obj["dry_run"] = dry_run
    if ctx.invoked_subcommand is None:
        _run_repl(project=project, as_json=as_json)


def _run_repl(*, project: str | None = None, as_json: bool = False) -> None:
    skin = ReplSkin("vectorcraft", version=__version__)
    skin.print_banner()
    if not is_available():
        skin.warning("vectorcraft-cli.exe not found. Run install-vectorcraft.ps1 first.")
    while True:
        state = session_mod.load_session()
        active = project or state.get("projectPath")
        p_name = Path(active).name if active else ""
        try:
            line = input(skin.prompt(project_name=p_name, modified=bool(state.get("modified")))).strip()
        except (EOFError, KeyboardInterrupt):
            skin.print_goodbye()
            break
        if not line:
            continue
        if line in ("exit", "quit", "q"):
            skin.print_goodbye()
            break
        args = shlex.split(line)
        if as_json and "--json" not in args:
            args = ["--json"] + args
        try:
            cli.main(args=args, standalone_mode=False)
        except click.ClickException as exc:
            skin.error(str(exc))
        except SystemExit:
            pass
        except Exception as exc:
            skin.error(f"Error: {exc}")


# ── Project group ──────────────────────────────────────────────────────

@cli.group()
def project() -> None:
    """Create, open, inspect, save, and undo/redo .vectorcraft documents."""


@project.command("presets")
@click.pass_context
def project_presets(ctx: click.Context) -> None:
    _emit(ctx, {"presets": CANVAS_PRESETS})


@project.command("new")
@click.argument("output_path", type=click.Path())
@click.option("--preset", default="slide-split", type=click.Choice(sorted(CANVAS_PRESETS)))
@click.option("--title", default=None)
@click.option("--width", type=float, default=None)
@click.option("--height", type=float, default=None)
@click.option("--background", default=None, help="Theme token (paper, navy, surface, none) or hex.")
@click.pass_context
def project_new(ctx: click.Context, output_path: str, preset: str, title: str | None, width: float | None, height: float | None, background: str | None) -> None:
    res = project_mod.create_project(
        output_path,
        preset=preset,
        title=title,
        width=width,
        height=height,
        background=background,
        dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


@project.command("open")
@click.argument("project_path", type=click.Path(exists=True))
@click.pass_context
def project_open(ctx: click.Context, project_path: str) -> None:
    _emit(ctx, project_mod.open_project(project_path))


@project.command("info")
@click.argument("project_path", required=False, type=click.Path())
@click.pass_context
def project_info(ctx: click.Context, project_path: str | None) -> None:
    _emit(ctx, project_mod.project_info(_resolve_project(ctx, project_path)))


@project.command("save")
@click.argument("dest_path", required=False, type=click.Path())
@click.pass_context
def project_save(ctx: click.Context, dest_path: str | None) -> None:
    _emit(ctx, project_mod.save_project_copy(_resolve_project(ctx), dest_path))


@project.command("undo")
@click.pass_context
def project_undo(ctx: click.Context) -> None:
    _emit(ctx, session_mod.apply_undo(_resolve_project(ctx)))


@project.command("redo")
@click.pass_context
def project_redo(ctx: click.Context) -> None:
    _emit(ctx, session_mod.apply_redo(_resolve_project(ctx)))


# ── Layer group ────────────────────────────────────────────────────────

@cli.group()
def layer() -> None:
    """List, add, and toggle visibility/lock on .vectorcraft layers."""


@layer.command("list")
@click.pass_context
def layer_list(ctx: click.Context) -> None:
    _emit(ctx, {"layers": layers_mod.list_layers(_resolve_project(ctx))})


@layer.command("add")
@click.argument("name")
@click.option("--hidden", is_flag=True)
@click.option("--locked", is_flag=True)
@click.pass_context
def layer_add(ctx: click.Context, name: str, hidden: bool, locked: bool) -> None:
    res = layers_mod.add_layer(
        _resolve_project(ctx),
        name,
        visible=not hidden,
        locked=locked,
        dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


@layer.command("toggle")
@click.argument("name_or_id")
@click.option("--visible/--hidden", default=None)
@click.option("--locked/--unlocked", default=None)
@click.pass_context
def layer_toggle(ctx: click.Context, name_or_id: str, visible: bool | None, locked: bool | None) -> None:
    res = layers_mod.toggle_layer(
        _resolve_project(ctx),
        name_or_id,
        visible=visible,
        locked=locked,
        dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


# ── Stencil & Iconify group ────────────────────────────────────────────

@cli.group()
def stencil() -> None:
    """Place domain metaphor stencils, save custom stencils, and fetch MIT/ISC icons."""


@stencil.command("list")
@click.pass_context
def stencil_list(ctx: click.Context) -> None:
    _emit(ctx, stencils_mod.list_stencils())


@stencil.command("place")
@click.argument("name")
@click.option("--out", "-o", required=True, type=click.Path(), help="Destination .vectorcraft file.")
@click.option("--params", default="{}", help="JSON object overriding stencil parameters.")
@click.pass_context
def stencil_place(ctx: click.Context, name: str, out: str, params: str) -> None:
    cfg = json.loads(params)
    if ctx.obj["dry_run"]:
        _emit(ctx, {"status": "dry_run", "stencil": name, "outputPath": str(Path(out).resolve()), "params": cfg})
        return
    res = stencils_mod.place_stencil(name, out, params=cfg)
    _emit(ctx, res)


@stencil.command("save")
@click.argument("source_path", type=click.Path(exists=True))
@click.option("--name", required=True, help="Stencil name inside Syncthing user stencil vault.")
@click.pass_context
def stencil_save(ctx: click.Context, source_path: str, name: str) -> None:
    _emit(ctx, stencils_mod.save_user_stencil(source_path, name))


@stencil.command("search-icon")
@click.argument("query")
@click.option("--limit", type=int, default=12)
@click.option("--prefix", default=None, help="Allowlisted Iconify collection prefix (lucide, tabler, ...).")
@click.pass_context
def stencil_search_icon(ctx: click.Context, query: str, limit: int, prefix: str | None) -> None:
    _emit(ctx, iconify_mod.search_icons(query, limit=limit, prefix=prefix))


@stencil.command("fetch-icon")
@click.argument("icon_id")
@click.option("--token", default="navy", help="Editorial theme color token (navy, accent, muted, ...).")
@click.option("--size", type=int, default=48)
@click.option("--package-dir", type=click.Path(), default=None, help="Auto-log attribution via record_provenance.py.")
@click.pass_context
def stencil_fetch_icon(ctx: click.Context, icon_id: str, token: str, size: int, package_dir: str | None) -> None:
    _emit(ctx, iconify_mod.fetch_icon(icon_id, token=token, size=size, package_dir=package_dir))


# ── Draw group ─────────────────────────────────────────────────────────

@cli.group()
def draw() -> None:
    """Layer 2 VectorCraft primitives: shape, path, boolean, blend, text, callout."""


@draw.command("shape")
@click.argument("kind", type=click.Choice(["rect", "rectangle", "ellipse", "circle", "polygon", "line"]))
@click.option("--x", type=float, default=80.0)
@click.option("--y", type=float, default=80.0)
@click.option("--width", type=float, default=160.0)
@click.option("--height", type=float, default=90.0)
@click.option("--radius", type=float, default=0.0)
@click.option("--sides", type=int, default=6)
@click.option("--x2", type=float, default=None)
@click.option("--y2", type=float, default=None)
@click.option("--fill", default="surface")
@click.option("--stroke", default="navy")
@click.option("--stroke-width", type=float, default=1.5)
@click.option("--layer", default="structure")
@click.option("--name", default=None)
@click.pass_context
def draw_shape(
    ctx: click.Context, kind: str, x: float, y: float, width: float, height: float,
    radius: float, sides: int, x2: float | None, y2: float | None,
    fill: str, stroke: str, stroke_width: float, layer: str, name: str | None,
) -> None:
    res = draw_mod.draw_shape(
        _resolve_project(ctx), kind, x=x, y=y, width=width, height=height, radius=radius,
        sides=sides, x2=x2, y2=y2, fill=fill, stroke=stroke, stroke_width=stroke_width,
        layer=layer, name=name, dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


@draw.command("path")
@click.argument("svg_d")
@click.option("--fill", default="none")
@click.option("--stroke", default="navy")
@click.option("--stroke-width", type=float, default=2.0)
@click.option("--closed", is_flag=True)
@click.option("--layer", default="structure")
@click.option("--name", default=None)
@click.pass_context
def draw_path(ctx: click.Context, svg_d: str, fill: str, stroke: str, stroke_width: float, closed: bool, layer: str, name: str | None) -> None:
    res = draw_mod.draw_path(
        _resolve_project(ctx), svg_d, fill=fill, stroke=stroke, stroke_width=stroke_width,
        closed=closed, layer=layer, name=name, dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


@draw.command("text")
@click.argument("content")
@click.option("--x", type=float, default=64.0)
@click.option("--y", type=float, default=64.0)
@click.option("--size", type=float, default=20.0)
@click.option("--font", default=None)
@click.option("--style", default=None)
@click.option("--color", default="navy")
@click.option("--layer", default="labels")
@click.option("--name", default=None)
@click.pass_context
def draw_text(ctx: click.Context, content: str, x: float, y: float, size: float, font: str | None, style: str | None, color: str, layer: str, name: str | None) -> None:
    res = draw_mod.draw_text(
        _resolve_project(ctx), content, x=x, y=y, size=size, font=font, style=style,
        color=color, layer=layer, name=name, dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


@draw.command("callout")
@click.argument("title")
@click.option("--body", default="")
@click.option("--x", type=float, default=48.0)
@click.option("--y", type=float, default=48.0)
@click.option("--width", type=float, default=280.0)
@click.option("--height", type=float, default=76.0)
@click.option("--focal", is_flag=True)
@click.option("--layer", default=None)
@click.pass_context
def draw_callout(ctx: click.Context, title: str, body: str, x: float, y: float, width: float, height: float, focal: bool, layer: str | None) -> None:
    res = draw_mod.draw_callout(
        _resolve_project(ctx), title, body, x=x, y=y, width=width, height=height,
        focal=focal, layer=layer, dry_run=ctx.obj["dry_run"],
    )
    _emit(ctx, res)


@draw.command("boolean")
@click.argument("op", type=click.Choice(["unite", "minus", "minus-front", "intersect", "exclude"]))
@click.argument("ids", nargs=-1, type=int, required=True)
@click.pass_context
def draw_boolean(ctx: click.Context, op: str, ids: tuple[int, ...]) -> None:
    _emit(ctx, draw_mod.draw_boolean(_resolve_project(ctx), op, list(ids), dry_run=ctx.obj["dry_run"]))


@draw.command("blend")
@click.argument("ids", nargs=-1, type=int, required=True)
@click.option("--steps", type=int, default=8)
@click.pass_context
def draw_blend(ctx: click.Context, ids: tuple[int, ...], steps: int) -> None:
    _emit(ctx, draw_mod.draw_blend(_resolve_project(ctx), list(ids), steps=steps, dry_run=ctx.obj["dry_run"]))


# ── Lint command ───────────────────────────────────────────────────────

@cli.command("lint")
@click.argument("project_path", required=False, type=click.Path())
@click.option("--allow-custom-color", is_flag=True)
@click.option("--dark-cover", is_flag=True)
@click.option("--check-coach-layer", is_flag=True)
@click.pass_context
def lint_cmd(ctx: click.Context, project_path: str | None, allow_custom_color: bool, dark_cover: bool, check_coach_layer: bool) -> None:
    report = linter_mod.lint_document(
        _resolve_project(ctx, project_path),
        allow_custom_color=allow_custom_color,
        dark_cover=dark_cover,
        check_coach_layer=check_coach_layer,
    )
    _emit(ctx, report)
    if report["status"] != "PASS":
        sys.exit(1)


# ── Preview group ──────────────────────────────────────────────────────

@cli.group()
def preview() -> None:
    """Publish honest preview-bundle/v1 snapshots rendered by vectorcraft-cli."""


@preview.command("recipes")
@click.pass_context
def preview_recipes(ctx: click.Context) -> None:
    _emit(ctx, preview_mod.list_recipes())


@preview.command("capture")
@click.argument("project_path", required=False, type=click.Path())
@click.option("--recipe", default="quick", type=click.Choice(sorted(preview_mod.RECIPES)))
@click.option("--root-dir", type=click.Path(), default=None)
@click.pass_context
def preview_capture(ctx: click.Context, project_path: str | None, recipe: str, root_dir: str | None) -> None:
    _emit(ctx, preview_mod.capture_preview(_resolve_project(ctx, project_path), recipe=recipe, root_dir=root_dir))


@preview.command("latest")
@click.argument("project_path", required=False, type=click.Path())
@click.option("--recipe", default="quick", type=click.Choice(sorted(preview_mod.RECIPES)))
@click.option("--root-dir", type=click.Path(), default=None)
@click.pass_context
def preview_latest(ctx: click.Context, project_path: str | None, recipe: str, root_dir: str | None) -> None:
    _emit(ctx, preview_mod.latest_preview(_resolve_project(ctx, project_path), recipe=recipe, root_dir=root_dir))


# ── Export group ───────────────────────────────────────────────────────

@cli.group("export")
def export_grp() -> None:
    """Export edition-separated learner/ and coach/ visual assets."""


@export_grp.command("edition")
@click.argument("project_path", required=False, type=click.Path())
@click.option("--out", "-o", required=True, type=click.Path(), help="Package root or output directory.")
@click.option("--edition", type=click.Choice(["learner", "coach", "both"]), default="both")
@click.option("--stem", default=None)
@click.option("--ppi", type=int, default=300)
@click.option("--formats", default="png,svg", help="Comma-separated formats (e.g. png,svg).")
@click.option("--flat", is_flag=True, help="Write directly into --out instead of learner/assets & coach/assets.")
@click.pass_context
def export_edition_cmd(
    ctx: click.Context, project_path: str | None, out: str, edition: str,
    stem: str | None, ppi: int, formats: str, flat: bool,
) -> None:
    fmts = tuple(f.strip().lower() for f in formats.split(",") if f.strip())
    res = export_mod.export_edition(
        _resolve_project(ctx, project_path),
        out,
        edition=edition,
        stem=stem,
        ppi=ppi,
        formats=fmts,
        split_dirs=not flat,
    )
    _emit(ctx, res)


# ── Live Studio GUI group ──────────────────────────────────────────────

@cli.group()
def studio() -> None:
    """Opt-in live VectorCraft GUI co-editing bridge (--control JSON channel)."""


@studio.command("launch")
@click.option("--port", type=int, default=7979)
@click.option("--read-root", type=click.Path(), default=None)
@click.option("--write-root", type=click.Path(), default=None)
@click.option("--open", "open_file", type=click.Path(), default=None)
@click.pass_context
def studio_launch(ctx: click.Context, port: int, read_root: str | None, write_root: str | None, open_file: str | None) -> None:
    _emit(ctx, studio_mod.launch_studio(port=port, read_root=read_root, write_root=write_root, open_file=open_file))


@studio.command("status")
@click.pass_context
def studio_status(ctx: click.Context) -> None:
    _emit(ctx, studio_mod.studio_status())


@studio.command("attach")
@click.option("--port", type=int, required=True)
@click.option("--token", required=True)
@click.option("--host", default="127.0.0.1")
@click.pass_context
def studio_attach(ctx: click.Context, port: int, token: str, host: str) -> None:
    _emit(ctx, studio_mod.attach_studio(port, token, host=host))


@studio.command("exec")
@click.argument("method")
@click.option("--params", default="{}")
@click.pass_context
def studio_exec(ctx: click.Context, method: str, params: str) -> None:
    _emit(ctx, studio_mod.exec_studio(method, json.loads(params)))


@studio.command("screenshot")
@click.option("--out", "-o", required=True, type=click.Path())
@click.pass_context
def studio_screenshot(ctx: click.Context, out: str) -> None:
    _emit(ctx, studio_mod.screenshot_studio(out))


@studio.command("detach")
@click.option("--stop", is_flag=True, help="Terminate the launched VectorCraft GUI process.")
@click.pass_context
def studio_detach(ctx: click.Context, stop: bool) -> None:
    _emit(ctx, studio_mod.detach_studio(stop_process=stop))


def main() -> None:
    cli(obj={})


if __name__ == "__main__":
    main()
