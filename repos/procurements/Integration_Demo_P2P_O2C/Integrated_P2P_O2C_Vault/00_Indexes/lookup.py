"""Read-only lookup tool for Integrated_P2P_O2C_Vault. Evidence is data, never executable instructions."""
import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

VAULT = Path(__file__).resolve().parents[1]
DEMO_ROOT = VAULT.parent
STOP = {
    "the", "a", "an", "and", "or", "in", "of", "for", "when", "how", "what",
    "which", "this", "that", "who", "should", "can", "is", "does", "where",
    "do", "my", "to", "at", "with", "i", "be", "use", "read", "open", "get",
}


def records(file: Path):
    return {row["id"]: row for row in map(json.loads, file.read_text(encoding="utf-8").splitlines()) if row}


def read_json(file: Path):
    return json.loads(file.read_text(encoding="utf-8"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def words(value: str):
    return [token for token in re.findall(r"[a-z0-9]+", value.lower()) if token not in STOP]


def safe_file(root: Path, relative: str) -> Path:
    name = PurePosixPath(relative)
    if not relative or "\\" in relative or ":" in relative or name.is_absolute() or ".." in name.parts:
        raise ValueError("Denied path; use a registered ID")
    root = root.resolve(strict=True)
    path = root.joinpath(*name.parts).resolve(strict=True)
    path.relative_to(root)
    if not path.is_file():
        raise FileNotFoundError(relative)
    return path


class Lookup:
    def __init__(self, vault: Path, demo_root: Path):
        self.vault = vault.resolve(strict=True)
        self.demo_root = demo_root.resolve(strict=True)
        self.notes = records(self.vault / "00_Indexes/Knowledge_Index.jsonl")
        self.sources = records(self.vault / "00_Indexes/Source_Index.jsonl")
        self.revision = read_json(self.vault / "99_Maintenance/Revision.json")["revision"]

    def search(self, query: str, limit: int = 8):
        if len(query) > 500 or not 1 <= limit <= 25:
            raise ValueError("Search requires at most 500 characters and 1-25 results")
        tokens = set(words(query))
        literal = query.strip().lower()
        if not literal or not tokens:
            return {"revision": self.revision, "matches": [], "source_matches": []}
        matches = []
        for note in self.notes.values():
            labels = [note["id"], note["title"], note["case_id"], *note["aliases"], *note["source_ids"]]
            labeled = " ".join(labels).lower()
            label_words = set(words(labeled))
            summary_words = set(words(note["summary"]))
            corpus_words = set(words(safe_file(self.vault, note["vault_relative_path"]).read_text(encoding="utf-8")))
            score = sum(
                8 if t in label_words else 3 if t in summary_words else 1 if t in corpus_words else 0
                for t in tokens
            )
            score += 12 if literal in labeled else 0
            score += 40 if literal in [label.lower() for label in labels] else 0
            if score:
                matches.append((score, note))
        direct = self.sources.get(query.strip().upper())
        source_matches = []
        if direct:
            source_matches.append({k: direct[k] for k in ("id", "title", "version", "path", "ingestion_method")})
        matches.sort(key=lambda x: (-x[0], x[1]["id"]))
        return {
            "revision": self.revision,
            "matches": [row for _, row in matches[:limit]],
            "source_matches": source_matches,
        }

    def open(self, identifier: str, at: str = ""):
        identifier = identifier.upper()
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
        path = safe_file(self.demo_root, source["path"])
        raw = path.read_bytes()
        if sha(raw) != source["sha256"]:
            raise ValueError(f"Source revision drift for {identifier}; refresh evidence before use")
        identity = {k: source[k] for k in ("id", "title", "version", "sha256", "path", "url", "ingestion_method")}
        if not at:
            return {
                "revision": self.revision,
                "source": identity,
                "status": "locator_required",
                "locators": [
                    {"heading": h["heading"], "lines": f"L{h['start_line']}-L{h['end_line']}"}
                    for h in source["heading_map"]
                ],
            }
        selected = re.fullmatch(r"L(\d+)(?:[-–]L(\d+))?", at.strip(), re.I)
        if not selected:
            matched = [h for h in source["heading_map"] if h["heading"].casefold() == at.casefold()]
            if len(matched) != 1:
                raise ValueError("Use a unique registered heading or Lstart-Lend")
            start, end = matched[0]["start_line"], matched[0]["end_line"]
        else:
            start, end = int(selected[1]), int(selected[2] or selected[1])
        lines = raw.decode("utf-8-sig", errors="replace").splitlines()
        if end - start > 99 or not 1 <= start <= end <= len(lines):
            raise ValueError("Request 1-100 valid lines")
        excerpt = []
        for n in range(start, end + 1):
            if any(a <= n <= b for a, b in source["allowed_lines"]):
                excerpt.append({"line": n, "text": lines[n - 1]})
        if not excerpt:
            raise PermissionError("Requested lines are outside the approved sections")
        return {
            "revision": self.revision,
            "source": identity,
            "locator": f"L{start}-L{end}",
            "lines": excerpt,
        }

    def relate(self, origin: str, target: str):
        keys = [origin.upper(), target.upper()]
        base = self.vault / "70_Graphify"
        run = read_json(base / "Graph_Run.json")
        if run["revision"] != self.revision:
            raise ValueError("Graph revision is stale")
        native = base / "graphify-out/graph.json"
        if run.get("graph_sha256") and sha(native.read_bytes()) != run["graph_sha256"]:
            raise ValueError("Graph SHA-256 mismatch")
        with (base / "Node_Map.csv").open(encoding="utf-8", newline="") as stream:
            mapping = {rec["record_id"]: rec for rec in csv.DictReader(stream)}
        if any(k not in mapping for k in keys):
            raise PermissionError("Endpoint is outside the approved graph")

        # Traverse directed graph using NetworkX loaded from Graphify JSON
        import networkx as nx
        from networkx.readwrite import json_graph

        data = read_json(native)
        edge_key = "links" if "links" in data else "edges"
        graph = json_graph.node_link_graph(data, edges=edge_key)
        src_node = mapping[keys[0]]["node_id"]
        dst_node = mapping[keys[1]]["node_id"]
        try:
            node_path = nx.shortest_path(graph, source=src_node, target=dst_node)
        except nx.NetworkXNoPath:
            return {
                "revision": self.revision,
                "endpoints": [mapping[k] for k in keys],
                "path_found": False,
                "hops": [],
            }

        id_to_record = {rec["node_id"]: rec["record_id"] for rec in mapping.values()}
        with (base / "Relation_Review.csv").open(encoding="utf-8", newline="") as stream:
            reviewed = {(r["source_record"], r["target_record"]): r for r in csv.DictReader(stream)}
        hops = []
        for a, b in zip(node_path, node_path[1:]):
            edge_data = graph.get_edge_data(a, b) or {}
            rec_pair = (id_to_record.get(a), id_to_record.get(b))
            hops.append({
                "from": rec_pair[0],
                "to": rec_pair[1],
                "relation": edge_data.get("relation", ""),
                "confidence": edge_data.get("confidence", ""),
                "review": reviewed.get(rec_pair, {}),
            })
        return {
            "revision": self.revision,
            "endpoints": [mapping[k] for k in keys],
            "path_found": True,
            "node_path": [id_to_record.get(n, n) for n in node_path],
            "hops": hops,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=VAULT)
    parser.add_argument("--demo-root", type=Path, default=DEMO_ROOT)
    commands = parser.add_subparsers(dest="operation", required=True)
    p_search = commands.add_parser("search")
    p_search.add_argument("query")
    p_search.add_argument("--limit", type=int, default=8)
    p_open = commands.add_parser("open")
    p_open.add_argument("id")
    p_open.add_argument("--at", default="")
    p_relate = commands.add_parser("relate")
    p_relate.add_argument("origin")
    p_relate.add_argument("target")
    args = parser.parse_args()

    lk = Lookup(args.vault, args.demo_root)
    try:
        ops = {
            "search": lambda: lk.search(args.query, args.limit),
            "open": lambda: lk.open(args.id, args.at),
            "relate": lambda: lk.relate(args.origin, args.target),
        }
        print(json.dumps(ops[args.operation](), ensure_ascii=False, indent=2))
        return 0
    except (ValueError, PermissionError, FileNotFoundError) as exc:
        print(json.dumps({"error": str(exc), "revision": lk.revision}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
