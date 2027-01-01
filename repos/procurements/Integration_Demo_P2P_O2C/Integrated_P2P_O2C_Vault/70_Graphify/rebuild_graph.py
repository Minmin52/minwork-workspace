"""Deterministically rebuild Graphify JSON, HTML, and audit report from Graph_Input.json."""
import hashlib
import json
import sys
from pathlib import Path

import types
sys.path.insert(0, r"D:\saigo\Projectless Data\tools\graphify\Lib\site-packages")
sys.modules.setdefault("tree_sitter", types.SimpleNamespace(Node=object, Language=object, Parser=object))

import networkx as nx
from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.cluster import cluster, score_all
from graphify.export import to_html, to_json
from graphify.report import generate

folder = Path(__file__).resolve().parent
out_dir = folder / "graphify-out"
out_dir.mkdir(parents=True, exist_ok=True)
extraction = json.loads((folder / "Graph_Input.json").read_text(encoding="utf-8"))
graph = nx.DiGraph()
for node in extraction["nodes"]:
    graph.add_node(node["id"], **{k: v for k, v in node.items() if k != "id"})
for edge in extraction["edges"]:
    graph.add_edge(edge["source"], edge["target"], **{k: v for k, v in edge.items() if k not in ("source", "target")})
communities = cluster(graph)
cohesion = score_all(graph, communities)
labels = {cid: f"P2P-O2C Cluster {cid}" for cid in communities}
report = generate(
    graph,
    communities,
    cohesion,
    labels,
    god_nodes(graph),
    surprising_connections(graph, communities),
    {"total_files": graph.number_of_nodes(), "total_words": 4500, "files": {"code": [], "document": [], "paper": []}},
    {"input": 0, "output": 0},
    "Integrated_P2P_O2C_Vault",
    suggested_questions=suggest_questions(graph, communities, labels),
)
(out_dir / "GRAPH_REPORT.md").write_text(report, encoding="utf-8")
to_json(graph, communities, str(out_dir / "graph.json"))
to_html(graph, communities, str(out_dir / "graph.html"), community_labels=labels)
print(f"Rebuilt Graphify: {graph.number_of_nodes()} nodes, {graph.number_of_edges()} edges, {len(communities)} communities")
print("SHA-256:", hashlib.sha256((out_dir / "graph.json").read_bytes()).hexdigest())
