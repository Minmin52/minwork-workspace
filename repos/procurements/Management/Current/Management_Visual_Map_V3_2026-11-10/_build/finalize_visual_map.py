from pathlib import Path
import json,hashlib,csv,xml.etree.ElementTree as ET
from pypdf import PdfReader
from PIL import Image
ROOT=Path(__file__).resolve().parent.parent;B=ROOT/"_build"
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda:f.read(1048576),b""):h.update(block)
    return h.hexdigest()
qa=json.loads((B/"build_qa.json").read_text(encoding="utf-8"))
assert qa["core_hours"]==336 and qa["modules"]==10 and qa["weeks"]==28
assert all(sha(Path(p))==v for p,v in qa["source_before"].items())
assert len(PdfReader(ROOT/"Operations_Manager_Visual_Map_V3.pdf").pages)==1
im=Image.open(ROOT/"Operations_Manager_Visual_Map_V3.png");assert im.size==(2240,1680)
tree=ET.parse(ROOT/"Operations_Manager_Visual_Map_V3.svg")
svgtext=" ".join(tree.getroot().itertext());assert "SP06" in svgtext and "Procurement" in svgtext
qa["status"]="VERIFIED_VISUAL_MAP_DELIVERY"
qa["visual_review"]={"status":"PASS","pages_inspected":[1],"method":"Compared rendered reference with final full-page PNG. Checked title,9cards+M10banner,palette,serif body,white grid,wrapping,footer and Vietnamese glyphs.","reviewer":"Authoring agent; no independent external reviewer","open_findings":[]}
qa["png_dimensions"]=[2240,1680]
qa["delivery_scope"]="New visual companion only; original reference and V3 files untouched. Mounted-drive readback; remote GoogleDrive sync not observed."
(ROOT/"QA_Visual_Map_V3.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding="utf-8")
records=[{"file":p.name,"bytes":p.stat().st_size,"sha256":sha(p)} for p in sorted(ROOT.iterdir()) if p.is_file() and p.name!="File_Manifest.csv"]
with (ROOT/"File_Manifest.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["file","bytes","sha256"]);w.writeheader();w.writerows(records)
with (ROOT/"File_Manifest.csv").open(encoding="utf-8-sig",newline="") as f:rows=list(csv.DictReader(f))
assert all(sha(ROOT/r["file"])==r["sha256"] for r in rows)
(B/"delivery_readback.json").write_text(json.dumps({"status":"PASS","files":len(rows),"all_hashes_match":True,"pdf_pages":1,"modules":10,"hours":336,"source_inputs_unchanged":26},indent=2),encoding="utf-8")
print(json.dumps({"status":"VERIFIED_VISUAL_MAP_DELIVERY","pages":1,"modules":10,"hours":336,"png":[2240,1680],"svg_xml":"PASS","source_files_unchanged":26,"delivery_files_checked":len(rows)}))

