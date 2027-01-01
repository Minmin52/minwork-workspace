
"""Rebuild the local Graphify export from the vault's written wikilinks."""

from collections import Counter
from pathlib import Path
import json
import re
import sys

import networkx as nx
from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.export import to_html, to_json
from graphify.report import generate

LINK = re.compile(r"\[\[([^\]\r\n]+)\]\]")

def markdown_files(root):
    return sorted(p for p in root.rglob("*.md")
                  if all(not part.startswith(".") for part in p.relative_to(root).parts)
                  and p.relative_to(root).parts[0] != "graphify-out")

def find_wikilinks(root, path, known_notes):
    for line, content in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        for match in LINK.finditer(content):
            target = match.group(1).split("|",1)[0].rstrip("\\").split("#",1)[0]
            if not target:
                continue
            if target in known_notes:
                yield known_notes[target], line
                continue
            if target.endswith(".md") and target[:-3] in known_notes:
                yield known_notes[target[:-3]], line
                continue
            if (root/target).is_file():
                continue
            raise ValueError(f"Unresolved link {target} in {path.relative_to(root)}:{line}")

def build(root, display_name=None):
    docs = markdown_files(root)
    note_by_link = {}
    for p in docs:
        full = p.relative_to(root).with_suffix("").as_posix()
        for target in set([p.stem,full]):
            if target in note_by_link:
                raise ValueError(f"Ambiguous Markdown name: {target}")
            note_by_link[target] = p
    nodes = [{
        "id": p.relative_to(root).with_suffix("").as_posix(),
        "label": p.stem,
        "file_type": "document",
        "source_file": p.relative_to(root).as_posix(),
        "source_location": "L1",
    } for p in docs]
    edges = []
    used = set()
    for p, source in zip(docs,nodes):
        for target,line in find_wikilinks(root,p,note_by_link):
            key=(source["id"],target.relative_to(root).with_suffix("").as_posix())
            if key[0]==key[1] or key in used:
                continue
            used.add(key)
            edges.append({
                "source":key[0],"target":key[1],"relation":"links_to",
                "source_file":source["source_file"],"source_location":f"L{line}",
                "confidence":"EXTRACTED","confidence_score":1.0,
            })
    extraction = {"nodes":nodes,"edges":edges,"hyperedges":[],"input_tokens":0,"output_tokens":0}
    graph = build_from_json(extraction,root=str(root),directed=True)
    if graph.number_of_nodes()!=len(nodes) or graph.number_of_edges()!=len(edges):
        raise RuntimeError("Graphify output differs from the explicit link input.")
    if len(nodes)==0 or not nx.is_weakly_connected(graph):
        raise RuntimeError("The vault note graph must be connected to the learning map.")
    out = root / "graphify-out"
    out.mkdir(exist_ok=True)
    groups=cluster(graph)
    def role(identifier):
        return identifier.split("/")[0].split(" ",1)[-1] if "/" in identifier else identifier
    captions = {}
    for group, members in groups.items():
        roles=Counter(role(m) for m in members)
        lead = roles.most_common(1)[0][0]
        main = sorted(m.rsplit("/",1)[-1] for m in members if role(m)==lead)
        captions[group] = f"{lead} · {main[0]}" if len(members)>1 else main[0]
    cohesion = score_all(graph,groups)
    detection = {"total_files": len(docs), "total_words": sum(len(p.read_text(encoding="utf-8").split()) for p in docs)}
    central = god_nodes(graph)
    surprises = surprising_connections(graph,groups)
    questions = suggest_questions(graph,groups,captions)
    if not to_json(graph,groups,str(out/"graph.json"),force=True,community_labels=captions,original_links=edges):
        raise RuntimeError("Graphify could not write the graph.")
    report = generate(graph,groups,cohesion,captions,central,surprises,detection,{"input":0,"output":0},display_name or str(root),suggested_questions=questions)
    summary = ("# Graphify · English Knowledge Vault\n\n"
               "This graph extracts the explicit links between vault notes. "
               "The 1.0 edge confidence means that a wikilink was found at the cited line. "
               "It does not rate the accuracy of a grammar rule. "
               "Language sources and their verification methods live in the vault. "
               "Graph construction used deterministic extraction with 0 model tokens at the extraction step.\n\n")
    if report.startswith("# "):
        report = report.split("\n",1)[1].lstrip()
    (out/"GRAPH_REPORT.md").write_text(summary + report,encoding="utf-8")
    rendered = to_html(graph,groups,str(out/"graph.html"),community_labels=captions)
    if not rendered or not (out/"graph.html").is_file():
        raise RuntimeError("Graphify HTML export failed.")
    return {"nodes":graph.number_of_nodes(),"edges":graph.number_of_edges(),"communities":len(groups),
            "provenance":"exact Obsidian wikilinks with source line", "inferred_edges":0}

if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
    print(json.dumps(build(root),ensure_ascii=False))
