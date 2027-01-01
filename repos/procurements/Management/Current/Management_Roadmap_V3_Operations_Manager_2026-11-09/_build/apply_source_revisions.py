from pathlib import Path
import json
b=Path(__file__).resolve().parent
p=b/"roadmap_v3_content.json";d=json.loads(p.read_text(encoding="utf-8"))
r=json.loads((b/"source_revisions.json").read_text(encoding="utf-8"))
for s in d["sources"]:
    if s["id"] in r["source_edits"]:s.update(r["source_edits"][s["id"]])
for page in d["pages"]:
    if page["id"] in r["source_pages"]:page["body"]=r["source_pages"][page["id"]]
p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding="utf-8")
assert "M01-M08" not in d["sources"][12]["limit"]
assert "M09" in next(s for s in d["sources"] if s["id"]=="S22")["use"]
assert "M08" in next(s for s in d["sources"] if s["id"]=="S17")["use"]
print("Source-module labels aligned to V3; FEFO wording corrected.")

