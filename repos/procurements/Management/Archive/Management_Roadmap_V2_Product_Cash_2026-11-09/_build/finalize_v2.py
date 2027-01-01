from pathlib import Path
from decimal import Decimal as D
from datetime import datetime, timezone
import csv, hashlib, json, re, xml.etree.ElementTree as ET
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
B=ROOT/"_build";V1=ROOT.parent/"Management_Roadmap_2026-11-09"
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for part in iter(lambda:f.read(1024*1024),b""):h.update(part)
    return h.hexdigest()
qa=json.loads((B/"build_checks.json").read_text(encoding="utf-8"))
render=json.loads((B/"render_checks.json").read_text(encoding="utf-8"))
content=json.loads((B/"content.json").read_text(encoding="utf-8"))
nodes=json.loads((B/"nodes.json").read_text(encoding="utf-8"))
baseline=json.loads((V1/"_build"/"original_files_baseline.json").read_text(encoding="utf-8-sig"))
changed=[]
for row in baseline:
    p=ROOT.parent/row["Path"]
    if not p.exists() or sha(p).lower()!=row["SHA256"].lower():changed.append(row["Path"])
assert not changed,changed
v1_checked=0
with (V1/"File_Manifest.csv").open(encoding="utf-8-sig",newline="") as f:
    for row in csv.DictReader(f):
        assert sha(V1/row["file"])==row["sha256"],row["file"];v1_checked+=1
assert sha(B/"base_renderer.py")==sha(V1/"_build"/"build.py")
r=PdfReader(ROOT/"Roadmap_Quan_Ly_V2_20_Tuan.pdf");m=PdfReader(ROOT/"Mindmap_Quan_Ly_V2.pdf")
assert len(r.outline)==len(content["pages"])==42
assert len(r.pages)==42 and len(m.pages)==2
assert not qa["spills"] and render["roadmap_pngs"]==42 and render["mindmap_pngs"]==2
assert not render["out_of_page_chars"]
expected={s["url"] for s in content["sources"]};uris=[]
for page in r.pages:
    for ref in page.get("/Annots",[]):
        a=ref.get_object().get("/A")
        if a and a.get("/URI"):uris.append(str(a.get("/URI")))
assert expected<=set(uris),expected-set(uris)
for f in ["Mindmap_V2_Tong_Quan.svg","Mindmap_V2_San_Pham_Dong_Tien.svg"]:ET.parse(ROOT/f)
modules=nodes["modules"];products=nodes["product_modules"]
assert sum(n["hours"] for n in modules)==240
known={n["id"] for n in modules[:5]}
for q in products:assert set(q["pre"])<=known,(q["id"],q["pre"]);known.add(q["id"])
for i,n in enumerate(modules):assert set(n["pre"])<={p["id"] for p in modules[:i]}
assert [q["week"] for q in products]==list(range(11,17))
assert {q["id"] for q in products}==set(content["product_ids"])
for filename,key,expected_end,expected_peak in [("Vi_Du_1_Lo.csv","single_events",D("5.55"),D("22.95")),("Vi_Du_2_Lo.csv","growth_events",D("13.10"),D("43.90"))]:
    total=D(0);low=D(0)
    with (ROOT/filename).open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    for row,src in zip(rows,content[key]):
        assert row["simulation"]=="SIMULATED"
        total+=D(row["incremental_cash_million_vnd"]);low=min(low,total)
        assert total==D(row["cumulative_cash_million_vnd"])
        assert int(row["relative_day"])==src["day"]
    assert len(rows)==len(content[key]) and total==expected_end and -low==expected_peak
links=[]
for path in [ROOT/"README.md",ROOT/"Roadmap_Quan_Ly_V2.md",ROOT/"Mindmap_Quan_Ly_V2.md"]:
    txt=path.read_text(encoding="utf-8")
    anchors=set(re.findall(r'<a id="([^"]+)"></a>',txt))
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',txt):
        if target.startswith(("https://","http://")):continue
        if target.startswith("#"):assert target[1:] in anchors;continue
        if target=="QA_Delivery_V2.json":continue
        resolved=(path.parent/target).resolve();assert resolved.exists(),(path.name,target)
        links.append({"from":path.name,"target":target})
qa.update(status="UPDATED_ROADMAP_AND_MINDMAP_VERIFIED",completed_at_utc=datetime.now(timezone.utc).isoformat(),
 visual_review={"method":"Poppler PNGs, author visual review of all pages; changed final PNGs re-inspected and unchanged renders matched by SHA-256","roadmap_pages":42,"mindmap_pages":2,"known_layout_defects":0,"changed_final_renders_reinspected":render.get("changed_renderings",[])},
 source_review={"source_count":28,"new_sources":["S25","S26","S27","S28"],"basis":"Primary issuer/publisher pages, selected sections",
                "curriculum_and_hours":"Proposed learning design; no learner timing pilot or actual product trial claimed"},
 source_integrity={"original_procurement_files_checked":len(baseline),"changed_original_files":changed,"v1_manifest_payloads_verified":v1_checked,"v1_renderer_copy_hash_match":True},
 portable_links=links,pdf_bookmarks=len(r.outline),source_urls_embedded=len(expected),
 review_scope=["Existing assortment and new SKU/pack/channel definitions","Per-unit, whole-batch and company economics distinctions","Cash peak deficit and overlapping cycles","Stock remaining versus spoilage, receivables versus cash",
               "Direct and allocated SKU cash, no multi-line double-counting","Procurement, quality, authority and exit obligations","Learning weeks versus observation windows","Hours, dependencies, formulas, PDF/CSV agreement"],
 limitations=["All worked financial data simulated.","No company financial statements audited and no real customer/supplier contacted.",
              "Source, calculation and layout checks are author review; no independent reviewer claimed.",
              "Mounted drive file bytes verified; remote Google Drive synchronization not independently observed.",
              "No Excel Desktop workbook or live workflow created."])
(ROOT/"QA_Delivery_V2.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding="utf-8")
files=sorted(p for p in ROOT.iterdir() if p.is_file() and p.name!="File_Manifest_V2.csv")
manifest=[{"file":p.name,"bytes":p.stat().st_size,"sha256":sha(p)} for p in files]
with (ROOT/"File_Manifest_V2.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["file","bytes","sha256"]);w.writeheader();w.writerows(manifest)
with (ROOT/"File_Manifest_V2.csv").open(encoding="utf-8-sig",newline="") as f:
    for row in csv.DictReader(f):assert sha(ROOT/row["file"])==row["sha256"]
print(json.dumps({"status":qa["status"],"roadmap_pages":len(r.pages),"mindmap_pages":len(m.pages),"hours":240,"sources":28,
 "original_files_preserved":len(baseline),"v1_payload_files_preserved":v1_checked,"manifest_entries":len(manifest),
 "product_section_pages":{k:qa["section_pages"][k] for k in ["m06","sp01","sp02","sp03-cash","product-cash-example","product-growth-example","sp04","sp05","sp06","product-data","product-templates"]}},ensure_ascii=False))

