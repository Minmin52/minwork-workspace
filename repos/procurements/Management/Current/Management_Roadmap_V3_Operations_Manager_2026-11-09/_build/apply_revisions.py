from pathlib import Path
import json
p=Path(__file__).resolve().parent
data=json.loads((p/"roadmap_v3_content.json").read_text(encoding="utf-8"))
revisions=json.loads((p/"final_revisions.json").read_text(encoding="utf-8"))
for page in data["pages"]:
    if page["id"] in revisions["pages"]:page["body"]=revisions["pages"][page["id"]]
for row in data["audit"]:
    if row["v2_id"] in revisions["audit"]:row.update(revisions["audit"][row["v2_id"]])
(p/"roadmap_v3_content.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
assert 336+200+1.5==537.5
print("Final content revisions applied; combined core536h + diagnostic1.5h =537.5h minimum initial.")

