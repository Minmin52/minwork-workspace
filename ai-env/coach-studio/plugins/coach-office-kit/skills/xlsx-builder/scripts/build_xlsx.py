# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "openpyxl>=3.1.5",
# ]
# ///
"""Build Editorial-styled Excel (.xlsx) workbooks with live formulas and Learner/Coach editions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import column_index_from_string, get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation


DEFAULT_COLORS = {
    "paper": "FAF9F6",
    "surface": "FFFFFF",
    "surfaceAlt": "F1EFEA",
    "navy": "1B365D",
    "navyTint": "EAF0F8",
    "accent": "B34A1C",
    "accentTint": "FDF2EC",
    "ink": "1E293B",
    "muted": "475569",
    "border": "CBD5E1",
    "inputFont": "0044CC",
    "inputFill": "EFF6FF",
    "exerciseFill": "FEF9E7",
    "formulaFont": "1E293B",
}


def c_hex(colors: dict[str, str], key: str) -> str:
    return colors.get(key, DEFAULT_COLORS[key]).lstrip("#").upper()


def resolve_theme(theme_path: str | None) -> dict[str, Any]:
    if theme_path:
        return json.loads(Path(theme_path).read_text(encoding="utf-8"))
    for candidate in (
        Path.cwd() / "theme" / "editorial-clean.json",
        Path(__file__).resolve().parents[5] / "theme" / "editorial-clean.json",
    ):
        if candidate.is_file():
            return json.loads(candidate.read_text(encoding="utf-8"))
    return {"colors": DEFAULT_COLORS, "fonts": {"officeBody": "Segoe UI"}}


def parse_range_cells(rng: str) -> list[str]:
    if ":" not in rng:
        return [rng.upper()]
    start, end = rng.upper().split(":", 1)
    c1 = "".join(ch for ch in start if ch.isalpha())
    r1 = int("".join(ch for ch in start if ch.isdigit()))
    c2 = "".join(ch for ch in end if ch.isalpha())
    r2 = int("".join(ch for ch in end if ch.isdigit()))
    ci1, ci2 = column_index_from_string(c1), column_index_from_string(c2)
    return [f"{get_column_letter(ci)}{ri}" for ri in range(min(r1, r2), max(r1, r2) + 1) for ci in range(min(ci1, ci2), max(ci1, ci2) + 1)]


def build_workbook(spec: dict[str, Any], theme: dict[str, Any], out_path: Path, edition: str) -> None:
    colors = theme.get("colors", DEFAULT_COLORS)
    font_name = theme.get("fonts", {}).get("officeBody", "Segoe UI")

    wb = openpyxl.Workbook()
    # Remove default sheet after adding actual sheets
    default_ws = wb.active

    thin_border_side = Side(style="thin", color=c_hex(colors, "border"))
    thin_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
    total_border = Border(
        left=thin_border_side,
        right=thin_border_side,
        top=Side(style="thin", color=c_hex(colors, "navy")),
        bottom=Side(style="double", color=c_hex(colors, "navy")),
    )

    navy_fill = PatternFill("solid", fgColor=c_hex(colors, "navy"))
    alt_fill = PatternFill("solid", fgColor=c_hex(colors, "paper"))
    white_fill = PatternFill("solid", fgColor=c_hex(colors, "surface"))
    input_fill = PatternFill("solid", fgColor=c_hex(colors, "inputFill"))
    exercise_fill = PatternFill("solid", fgColor=c_hex(colors, "exerciseFill"))
    highlight_fill = PatternFill("solid", fgColor=c_hex(colors, "accentTint"))

    created_count = 0
    for s_spec in spec.get("sheets", []):
        if edition != "coach" and s_spec.get("coach_only", False):
            continue
        ws = wb.create_sheet(title=s_spec["name"][:31])
        ws.views.sheetView[0].showGridLines = True
        created_count += 1

        cols = s_spec.get("columns", [])
        n_cols = max(1, len(cols))

        # Title block (rows 1-2)
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n_cols)
        edition_tag = "COACH SOLUTION" if edition == "coach" else "LEARNER WORKBOOK"
        t_cell = ws.cell(row=1, column=1, value=f"{s_spec.get('title', s_spec['name'])}  [{edition_tag}]")
        t_cell.font = Font(name=font_name, size=14, bold=True, color=c_hex(colors, "navy"))
        t_cell.alignment = Alignment(horizontal="left", vertical="center")
        ws.row_dimensions[1].height = 28

        if s_spec.get("subtitle"):
            ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n_cols)
            st_cell = ws.cell(row=2, column=1, value=s_spec["subtitle"])
            st_cell.font = Font(name=font_name, size=9.5, italic=True, color=c_hex(colors, "muted"))
            st_cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            ws.row_dimensions[2].height = 20

        # Header row at row 4
        header_row = 4
        ws.row_dimensions[header_row].height = 26
        for ci, col_label in enumerate(cols, start=1):
            cell = ws.cell(row=header_row, column=ci, value=col_label)
            cell.fill = navy_fill
            cell.font = Font(name=font_name, size=10, bold=True, color="FFFFFF")
            cell.alignment = Alignment(horizontal="left" if ci == 1 else "center", vertical="center", wrap_text=True)
            cell.border = thin_border

        # Data rows starting at row 5
        for r_idx, row_vals in enumerate(s_spec.get("rows", []), start=5):
            bg = white_fill if r_idx % 2 == 1 else alt_fill
            ws.row_dimensions[r_idx].height = 21
            for ci in range(1, n_cols + 1):
                val = row_vals[ci - 1] if ci - 1 < len(row_vals) else None
                cell = ws.cell(row=r_idx, column=ci, value=val)
                cell.fill = bg
                cell.font = Font(name=font_name, size=10, color=c_hex(colors, "ink"))
                cell.alignment = Alignment(horizontal="left" if ci in (1, n_cols) and not isinstance(val, (int, float)) else "right", vertical="center", wrap_text=True)
                cell.border = thin_border

        # Explicit formula rows (Coach gets live formulas; Learner gets cleared cells if listed)
        cleared_set = set()
        if edition == "learner":
            for item in s_spec.get("learner_clear_cells", []):
                cleared_set.update(parse_range_cells(item))

        for f_row in s_spec.get("formulas", []):
            r = int(f_row["row"])
            is_hl = bool(f_row.get("highlight", False))
            ws.row_dimensions[r].height = 23 if is_hl else 21
            if "label" in f_row:
                lc = ws.cell(row=r, column=1, value=f_row["label"])
                lc.font = Font(name=font_name, size=10, bold=True, color=c_hex(colors, "navy") if is_hl else c_hex(colors, "ink"))
                lc.fill = highlight_fill if is_hl else white_fill
                lc.border = total_border if is_hl else thin_border
                lc.alignment = Alignment(horizontal="left", vertical="center")
            if "unit" in f_row and n_cols >= 2:
                uc = ws.cell(row=r, column=2, value=f_row["unit"])
                uc.font = Font(name=font_name, size=9.5, color=c_hex(colors, "muted"))
                uc.fill = highlight_fill if is_hl else white_fill
                uc.border = total_border if is_hl else thin_border
                uc.alignment = Alignment(horizontal="center", vertical="center")
            if "note" in f_row and n_cols >= 5:
                nc = ws.cell(row=r, column=n_cols, value=f_row["note"])
                nc.font = Font(name=font_name, size=9.5, italic=True, color=c_hex(colors, "muted"))
                nc.fill = highlight_fill if is_hl else white_fill
                nc.border = total_border if is_hl else thin_border
                nc.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

            for key, expr in f_row.items():
                if key.isalpha() and key.isupper() and len(key) <= 2:
                    ci = column_index_from_string(key)
                    coord = f"{key}{r}"
                    fc = ws.cell(row=r, column=ci)
                    if coord in cleared_set:
                        fc.value = None
                        fc.fill = exercise_fill
                    else:
                        fc.value = expr
                        fc.fill = highlight_fill if is_hl else white_fill
                    fc.font = Font(name=font_name, size=10, bold=is_hl, color=c_hex(colors, "navy") if is_hl else c_hex(colors, "formulaFont"))
                    fc.border = total_border if is_hl else thin_border
                    fc.alignment = Alignment(horizontal="right", vertical="center")

        # Mark raw input cells
        for rng in s_spec.get("input_ranges", []):
            for coord in parse_range_cells(rng):
                cell = ws[coord]
                cell.fill = input_fill
                cell.font = Font(name=font_name, size=10, color=c_hex(colors, "inputFont"))

        # Clear any additional learner_clear_cells outside formula rows
        if edition == "learner":
            for coord in cleared_set:
                cell = ws[coord]
                cell.value = None
                cell.fill = exercise_fill

        # Number formats
        for rng, fmt in s_spec.get("number_formats", {}).items():
            for coord in parse_range_cells(rng):
                ws[coord].number_format = fmt

        # Data validations
        for val_cfg in s_spec.get("validations", []):
            dv = DataValidation(type=val_cfg.get("type", "list"), formula1=val_cfg["formula1"], allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(val_cfg["sqref"])

        # Column widths
        col_widths = s_spec.get("col_widths", [])
        for ci in range(1, n_cols + 1):
            letter = get_column_letter(ci)
            if ci - 1 < len(col_widths):
                ws.column_dimensions[letter].width = float(col_widths[ci - 1])
            else:
                ws.column_dimensions[letter].width = 18

        if s_spec.get("freeze_panes"):
            ws.freeze_panes = s_spec["freeze_panes"]

        # Print setup (landscape fit-to-width)
        ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0

    if created_count > 0:
        wb.remove(default_ws)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(out_path))
    print(f"[OK] Wrote {edition} XLSX ({created_count} sheets): {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Editorial XLSX workbooks from JSON spec.")
    parser.add_argument("--spec", required=True, help="Path to JSON workbook specification.")
    parser.add_argument("--out", required=True, help="Output .xlsx file path or directory.")
    parser.add_argument("--edition", choices=["learner", "coach", "both"], default="both")
    parser.add_argument("--theme", help="Optional path to editorial-clean.json.")
    parser.add_argument("--split-dirs", action="store_true", help="Write into <out>/learner and <out>/coach subdirectories.")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    theme = resolve_theme(args.theme)
    slug = spec.get("meta", {}).get("slug", "Workbook")
    out = Path(args.out)

    editions = ["learner", "coach"] if args.edition == "both" else [args.edition]
    for ed in editions:
        if out.suffix.lower() == ".xlsx" and len(editions) == 1:
            target = out
        else:
            label = "Learner" if ed == "learner" else "Coach_Solution"
            base_dir = out / ed if args.split_dirs else out
            target = base_dir / f"{slug}_{label}.xlsx"
        build_workbook(spec, theme, target, ed)


if __name__ == "__main__":
    main()
