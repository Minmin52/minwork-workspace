# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "openpyxl>=3.1.5",
# ]
# ///
"""Verify generated XLSX workbooks for live formulas, error literals, and Learner/Coach parity."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import openpyxl


ERROR_LITERALS = {"#REF!", "#NAME?", "#DIV/0!", "#VALUE!", "#N/A", "#NUM!", "#NULL!"}


def split_ref(ref: str, default_sheet: str) -> tuple[str, str]:
    if "!" in ref:
        s, cell = ref.split("!", 1)
        return s.strip("'"), cell.upper()
    return default_sheet, ref.upper()


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify generated XLSX workbook.")
    parser.add_argument("xlsx", help="Path to primary (coach or single) .xlsx file.")
    parser.add_argument("--require-formulas", default="", help="Comma-separated Sheet!Cell refs that must start with '='.")
    parser.add_argument("--compare-learner", help="Optional path to learner .xlsx file for parity check.")
    parser.add_argument("--cleared-cells", default="", help="Comma-separated Sheet!Cell refs that must be empty in learner file.")
    parser.add_argument("--forbid-sheet-in-learner", action="append", default=[], help="Sheet names absent from learner file.")
    args = parser.parse_args()

    path = Path(args.xlsx)
    if not path.is_file():
        raise SystemExit(f"[FAIL] File not found: {path}")

    wb = openpyxl.load_workbook(str(path), data_only=False)
    errors: list[str] = []
    formula_count = 0

    for name in wb.sheetnames:
        ws = wb[name]
        for row in ws.iter_rows():
            for cell in row:
                v = cell.value
                if isinstance(v, str):
                    if v.startswith("="):
                        formula_count += 1
                    if v.strip() in ERROR_LITERALS:
                        errors.append(f"Error literal {v} in {name}!{cell.coordinate}.")

    default_sheet = wb.sheetnames[0]
    for raw_ref in [x.strip() for x in args.require_formulas.split(",") if x.strip()]:
        sname, coord = split_ref(raw_ref, default_sheet)
        if sname not in wb.sheetnames:
            errors.append(f"Missing required sheet: {sname}.")
            continue
        val = wb[sname][coord].value
        if not (isinstance(val, str) and val.startswith("=")):
            errors.append(f"Expected live formula at {sname}!{coord}, got {val!r}.")

    learner_report = None
    if args.compare_learner:
        lp = Path(args.compare_learner)
        if not lp.is_file():
            errors.append(f"Learner file not found: {lp}.")
        else:
            lwb = openpyxl.load_workbook(str(lp), data_only=False)
            for forbidden in args.forbid_sheet_in_learner:
                if forbidden in lwb.sheetnames:
                    errors.append(f"Coach-only sheet leaked into learner workbook: {forbidden}.")
            for raw_ref in [x.strip() for x in args.cleared_cells.split(",") if x.strip()]:
                sname, coord = split_ref(raw_ref, lwb.sheetnames[0])
                if sname not in lwb.sheetnames:
                    errors.append(f"Missing sheet in learner workbook: {sname}.")
                    continue
                lval = lwb[sname][coord].value
                if lval is not None and str(lval).strip() != "":
                    errors.append(f"Expected cleared cell in learner workbook at {sname}!{coord}, found {lval!r}.")
            learner_report = {"file": str(lp), "sheets": lwb.sheetnames}

    report = {
        "file": str(path),
        "sheets": wb.sheetnames,
        "formulaCount": formula_count,
        "learner": learner_report,
        "errors": errors,
        "status": "PASS" if not errors else "FAIL",
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
