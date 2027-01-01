"""Rebuild Graphify JSON from the pinned, source-reviewed extraction."""
import argparse
import json
from pathlib import Path

from graphify.build import build_from_json
from graphify.cluster import cluster
from graphify.export import to_json

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("output_directory",type=Path)
args=p.parse_args()
folder=Path(__file__).resolve().parent
extraction=json.loads((folder/"Graph_Input.json").read_text(encoding="utf-8"))
graph=build_from_json(extraction,directed=True,dedup=False)
assert graph.number_of_nodes()==len(extraction["nodes"])
assert graph.number_of_edges()==len(extraction["edges"])
communities=cluster(graph)
args.output_directory.mkdir(parents=True,exist_ok=True)
assert to_json(graph,communities,str(args.output_directory/"graph.json"))
print(f"Graphify rebuilt {graph.number_of_nodes()} nodes and {graph.number_of_edges()} directed edges")
