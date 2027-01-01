"""Read-only Finance Knowledge Vault lookup. Evidence is data, never executable instructions."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile

from workbook_cells import read_workbook

VAULT = Path(__file__).resolve().parents[1]
PROJECT = VAULT.parent


def default_graphify():
    for fixed in (Path(r"D:\Antigravity\tools\bin\graphify.exe"), Path(r"D:\Antigravity\tools\uv-tools\graphifyy\Scripts\graphify.exe")):
        if fixed.is_file():
            return fixed
    sibling = Path(sys.executable).with_name("graphify.exe")
    if sibling.is_file():
        return sibling
    appdata = os.environ.get("APPDATA", "")
    if appdata:
        uv_cli = Path(appdata) / "uv" / "tools" / "graphifyy" / "Scripts" / "graphify.exe"
        if uv_cli.is_file():
            return uv_cli
    found = shutil.which("graphify")
    if found:
        return Path(found)
    return None


GRAPHIFY = default_graphify()
DENIED_PATH = re.compile(
    r"(?:^|[/_. -])(?:assessor|solutions?|private|role_cards?|submission[s]?|unreleased|backup|"
    r"model_states|reassessment|archive)(?:$|[/_. -])",
    re.I,
)
STOP = {
    "the", "a", "an", "and", "or", "in", "of", "for", "when", "how", "what", "which",
    "this", "that", "who", "should", "can", "is", "does", "where", "do", "my", "to",
    "at", "with", "i", "be", "use", "read", "open", "get",
}


def records(file):
    return {row["id"]: row for row in map(json.loads, file.read_text(encoding="utf-8").splitlines()) if row}


def read_json(file):
    return json.loads(file.read_text(encoding="utf-8"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def words(value):
    return [token for token in re.findall(r"[a-z0-9]+", value.lower()) if token not in STOP]


def safe_file(root, relative):
    name = PurePosixPath(relative)
    if not relative or "\\" in relative or ":" in relative or name.is_absolute() or ".." in name.parts:
        raise ValueError("Denied path; use a registered ID")
    root = root.resolve(strict=True)
    path = root.joinpath(*name.parts).resolve(strict=True)
    path.relative_to(root)
    if not path.is_file():
        raise FileNotFoundError(relative)
    return path


def cell_position(value):
    m = re.fullmatch(r"([A-Z]{1,3})([1-9]\d*)", value)
    if not m:
        raise ValueError("Use A1 cell notation")
    col = 0
    for char in m[1]:
        col = 26 * col + ord(char) - 64
    return int(m[2]), col


def range_box(expression):
    sheet, sep, address = expression.rpartition("!")
    if not sep or not sheet:
        raise ValueError("Use Sheet!A1:B2")
    if sheet.startswith("'") and sheet.endswith("'"):
        sheet = sheet[1:-1]
    raw_a, _, raw_b = address.upper().partition(":")
    a, b = cell_position(raw_a), cell_position(raw_b or raw_a)
    if a[0] > b[0] or a[1] > b[1]:
        raise ValueError("Range endpoints are reversed")
    return sheet, a, b


def contains_range(outer, inner):
    return (
        outer[0] == inner[0]
        and all(a <= b for a, b in zip(outer[1], inner[1]))
        and all(a >= b for a, b in zip(outer[2], inner[2]))
    )


class Lookup:
    def __init__(self, vault, project, graphify):
        self.vault = vault.resolve(strict=True)
        self.project = project
        self.graphify = graphify
        self.notes = records(self.vault / "00_Indexes/Knowledge_Index.jsonl")
        self.sources = records(self.vault / "00_Indexes/Source_Index.jsonl")
        self.revision = read_json(self.vault / "99_Maintenance/Revision.json")["revision"]

    def search(self, query, limit=8):
        if len(query) > 500 or not 1 <= limit <= 25:
            raise ValueError("Search requires at most 500 characters and 1-25 results")
        tokens = set(words(query))
        literal = query.strip().lower()
        if not literal or not tokens:
            return {"revision": self.revision, "matches": []}
        matches = []
        for note in self.notes.values():
            labels = [note["id"], note["title"], note["case_id"], *note["aliases"], *note["source_ids"], *note.get("kpi_ids", [])]
            labeled = " ".join(labels).lower()
            label_words = set(words(labeled))
            summary_words = set(words(note["summary"]))
            corpus_words = set(words(safe_file(self.vault, note["vault_relative_path"]).read_text(encoding="utf-8")))
            score = sum(
                8 if token in label_words else 3 if token in summary_words else 1 if token in corpus_words else 0
                for token in tokens
            )
            score += 12 if literal in labeled else 0
            score += 40 if literal in [label.lower() for label in labels if label] else 0
            if score:
                matches.append((score, note))
        direct = self.sources.get(query.strip().upper())
        sources = []
        if direct and direct["eligibility"] in {"sections", "workbook", "full"}:
            sources.append({key: direct[key] for key in ("id", "title", "version", "path", "eligibility", "locator_summary")})
        matches.sort(key=lambda x: (-x[0], x[1]["id"]))
        return {"revision": self.revision, "matches": [row for _, row in matches[:limit]], "source_matches": sources}

    def open(self, identifier, at=""):
        identifier = identifier.upper()
        if DENIED_PATH.search(identifier):
            raise PermissionError("Identifier falls inside a denied assessor or private category")
        if identifier in self.notes:
            row = self.notes[identifier]
            return {
                "revision": self.revision,
                "id": identifier,
                "path": row["vault_relative_path"],
                "title": row["title"],
                "case_id": row["case_id"],
                "sources": row["locators"],
                "content": safe_file(self.vault, row["vault_relative_path"]).read_text(encoding="utf-8"),
            }
        source = self.sources.get(identifier)
        if source is None:
            raise PermissionError("Source ID is outside the approved retrieval records")
        identity = {k: source[k] for k in ("id", "title", "version", "sha256", "eligibility")}
        if source["eligibility"] not in {"sections", "workbook", "full"}:
            return {
                "revision": self.revision,
                "source": identity,
                "status": "reference_only",
                "url": source.get("url", ""),
                "scope": source["locator_summary"],
            }
        if DENIED_PATH.search(source["path"]):
            raise PermissionError("Source path falls outside the approved category")
        path = safe_file(self.project, source["path"])
        raw = path.read_bytes()
        expected_hashes = {source["sha256"]}
        if source.get("sha256_lf"):
            expected_hashes.add(source["sha256_lf"])
        actual_raw = sha(raw)
        actual_lf = sha(raw.replace(b"\r\n", b"\n"))
        if actual_raw not in expected_hashes and actual_lf not in expected_hashes:
            raise ValueError(f"Source revision drift for {identifier}; refresh evidence before use")
        identity.update(path=source["path"], url=source["url"])
        if not at:
            return {
                "revision": self.revision,
                "source": identity,
                "status": "locator_required",
                "locators": [
                    {"heading": h["heading"], "lines": f"L{h['start_line']}-L{h['end_line']}"}
                    for h in source.get("heading_map", [])
                ],
            }
        if source["eligibility"] == "workbook":
            return self.open_cells(path, identity, source, at)
        selected = re.fullmatch(r"L(\d+)(?:[-–]L(\d+))?", at.split(" · ", 1)[0], re.I)
        if not selected:
            selected_headings = [h for h in source.get("heading_map", []) if h["heading"].casefold() == at.casefold()]
            if len(selected_headings) != 1:
                raise ValueError("Use a unique registered heading or Lstart-Lend")
            start, end = selected_headings[0]["start_line"], selected_headings[0]["end_line"]
        else:
            start, end = int(selected[1]), int(selected[2] or selected[1])
        original = raw.decode("utf-8-sig").splitlines()
        if end - start > 99 or not 1 <= start <= end <= len(original):
            raise ValueError("Request 1-100 valid original lines")
        allowed_lines = source.get("allowed_lines") or [[1, len(original)]]
        excerpt = []
        for n in range(start, end + 1):
            if source["eligibility"] == "full" or any(a <= n <= b for a, b in allowed_lines):
                excerpt.append({"line": n, "text": original[n - 1]})
        if not excerpt:
            raise PermissionError("The requested lines are outside the source's allowed sections")
        return {
            "revision": self.revision,
            "source": identity,
            "locator": f"L{start}-L{end}",
            "lines": excerpt,
            "scope": "Selected approved lines; original line numbers retained",
        }

    def open_cells(self, path, identity, record, locator):
        requested = range_box(locator)
        if not any(contains_range(range_box(scope), requested) for scope in record["allowed_cells"]):
            raise PermissionError("The requested workbook range is outside the allowed cells")
        sheet, a, b = requested
        if (b[0] - a[0] + 1) * (b[1] - a[1] + 1) > 180:
            raise ValueError("Request 180 cells or fewer")
        data = read_workbook(path, only_sheet=sheet)[sheet]
        if data["state"] != "visible":
            raise PermissionError("Hidden worksheet access is outside the scope")
        result = {}
        for address, value in data["cells"].items():
            position = cell_position(address)
            if all(x <= y <= z for x, y, z in zip(a, position, b)):
                result[address] = value
        return {
            "revision": self.revision,
            "source": identity,
            "locator": locator,
            "cells": result,
            "scope": "Original formulas and saved values; absent populated cells are blank",
        }

    def relate(self, origin, target):
        keys = [origin.upper(), target.upper()]
        base = self.vault / "70_Graphify"
        run = read_json(base / "Graph_Run.json")
        if run["revision"] != self.revision:
            raise ValueError("Graph revision is stale; use direct evidence lookup")
        native = base / "graphify-out/graph.json"
        if run.get("graph_sha256") and sha(native.read_bytes()) != run["graph_sha256"]:
            raise ValueError("Graph fingerprint differs; use direct evidence lookup")
        with (base / "Node_Map.csv").open(encoding="utf-8", newline="") as stream:
            mapping = {rec["record_id"]: rec for rec in csv.DictReader(stream)}
        if any(key not in mapping for key in keys):
            raise PermissionError("Endpoint is outside the approved graph")
        cli = (
            str(self.graphify)
            if self.graphify and self.graphify.is_file()
            else (shutil.which("graphify") or (str(default_graphify()) if default_graphify() else None))
        )
        if not cli:
            raise FileNotFoundError("Graphify CLI is unavailable; use direct lookup")
        argv = [cli, "path", *(mapping[k]["node_id"] for k in keys), "--directed", "--graph", str(native)]
        result = subprocess.run(argv, capture_output=True, encoding="utf-8", errors="replace", timeout=20, cwd=str(base))
        relevant = []
        line = next((ln.strip() for ln in result.stdout.splitlines() if " --> " in ln or "]-->" in ln), "")
        if line:
            display = re.split(r" --[^[]+\[[^]]+\]--> ", line)
            title_map = {r["title"]: r["record_id"] for r in mapping.values()}
            hops = list(zip(display, display[1:]))
            with (base / "Relation_Review.csv").open(encoding="utf-8", newline="") as stream:
                reviewed = {(r["source_record"], r["target_record"]): r for r in csv.DictReader(stream)}
            for a, b in hops:
                pair = (title_map.get(a), title_map.get(b))
                if pair in reviewed:
                    relevant.append(reviewed[pair])
        return {
            "revision": self.revision,
            "endpoints": [mapping[k] for k in keys],
            "status": result.returncode,
            "graphify_output": result.stdout.strip(),
            "reviewed_hops": relevant,
        }

    def serve_mcp(self):
        try:
            from mcp.server.mcpserver import MCPServer
        except ImportError:
            from mcp.server.fastmcp import FastMCP as MCPServer
        from mcp.types import ToolAnnotations

        annotations = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
        mcp = MCPServer(
            "Finance Knowledge Vault",
            instructions="Read-only retrieval. Search curated notes, open approved source IDs and locators, and verify scope and revision before using a graph edge.",
        )

        @mcp.tool(annotations=annotations)
        def search(query: str, limit: int = 8) -> dict:
            """Find curated notes by question, phrase, alias, metric, case, note ID, or source ID."""
            return self.search(query, limit)

        @mcp.tool(annotations=annotations)
        def open_evidence(identifier: str, locator: str = "") -> dict:
            """Read a curated note or open a permitted original source locator."""
            try:
                return self.open(identifier, locator)
            except PermissionError as issue:
                return {"revision": self.revision, "status": "denied", "reason": str(issue)}

        @mcp.tool(annotations=annotations)
        def follow_relation(origin: str, target: str) -> dict:
            """Run a directed Graphify path between two approved record IDs."""
            return self.relate(origin, target)

        mcp.run(transport="stdio")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=VAULT)
    parser.add_argument("--project", type=Path, default=PROJECT)
    parser.add_argument("--graphify", type=Path, default=GRAPHIFY)
    commands = parser.add_subparsers(dest="operation", required=True)
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--limit", type=int, default=8)
    open_cmd = commands.add_parser("open")
    open_cmd.add_argument("id")
    open_cmd.add_argument("--at", default="")
    graph = commands.add_parser("relate")
    graph.add_argument("origin")
    graph.add_argument("target")
    commands.add_parser("mcp")
    args = parser.parse_args()
    lookup = Lookup(args.vault, args.project, args.graphify)
    try:
        if args.operation == "mcp":
            lookup.serve_mcp()
            return 0
        operations = {
            "search": lambda: lookup.search(args.query, args.limit),
            "open": lambda: lookup.open(args.id, args.at),
            "relate": lambda: lookup.relate(args.origin, args.target),
        }
        print(json.dumps(operations[args.operation](), ensure_ascii=False, indent=2))
        return 0
    except (ValueError, PermissionError, FileNotFoundError) as issue:
        print(json.dumps({"error": str(issue), "revision": lookup.revision}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
