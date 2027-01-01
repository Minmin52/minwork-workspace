from pathlib import Path
import csv, hashlib, json, re, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
B=ROOT/"_build"
qa=json.loads((B/"build_checks.json").read_text(encoding="utf-8"))
render=json.loads((B/"render_checks.json").read_text(encoding="utf-8"))
content=json.loads((B/"content.json").read_text(encoding="utf-8"))
nodes=json.loads((B/"nodes.json").read_text(encoding="utf-8"))
baseline_path=Path("C:/Users/saigo/AppData/Local/Temp/management-learning-2026-11-09/original-files.json")
baseline=json.loads(baseline_path.read_text(encoding="utf-8-sig"))
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
changed=[]
for entry in baseline:
    p=ROOT.parent/entry["Path"]
    if not p.exists() or sha(p).lower()!=entry["SHA256"].lower():changed.append(entry["Path"])
assert not changed,changed
(B/"original_files_baseline.json").write_bytes(baseline_path.read_bytes())
expected_urls={s["url"] for s in content["sources"]}
pdf=PdfReader(ROOT/"Roadmap_Quan_Ly_16_Tuan.pdf")
uris=[]
for page in pdf.pages:
    for ref in page.get("/Annots",[]):
        action=ref.get_object().get("/A")
        if action and action.get("/URI"):uris.append(str(action.get("/URI")))
assert expected_urls<=set(uris),expected_urls-set(uris)
assert len(pdf.outline)==len(content["pages"])==28
assert qa["unicode_replacement_characters"]==0
assert not qa["sections_spilling"] and not render["out_of_page_text"]
assert render["roadmap_pngs"]==28
assert len(nodes)==8 and sum(n["hours"] for n in nodes)==192
assert sum(len(n["topics"]) for n in nodes)==40
ET.parse(ROOT/"Mindmap_Quan_Ly.svg")
with (ROOT/"Nguon_Hoc.csv").open(encoding="utf-8-sig",newline="") as f: source_rows=list(csv.DictReader(f))
assert len(source_rows)==24
assert {s["url"] for s in source_rows}==expected_urls
md=(ROOT/"Roadmap_Quan_Ly.md").read_text(encoding="utf-8")
ids=set(re.findall(r'<a id="([^"]+)"></a>',md))
toc=set(re.findall(r'\]\(#([^)]+)\)',md))
assert toc<=ids
local_checked=0
for path in [ROOT/"README.md",ROOT/"Roadmap_Quan_Ly.md",ROOT/"Mindmap_Quan_Ly.md"]:
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',path.read_text(encoding="utf-8")):
        if target.startswith(("http://","https://","#")):continue
        if target=="QA_Delivery.json":continue
        assert (path.parent/target).resolve().exists(),(str(path),target)
        local_checked+=1
qa.update({
 "status":"DELIVERED_FILES_REOPENED_AND_VERIFIED",
 "completed_at_utc":datetime.now(timezone.utc).isoformat(),
 "visual_review":{"method":"Poppler PNGs; author inspected all page contact sheets and A3 mindmap; revised pages 10, 11 and 25-28 re-inspected at final render",
                  "roadmap_pages_inspected":28,"mindmap_pages_inspected":1,"known_layout_defects":0},
 "source_review":{"count":24,"basis":"Web research on primary publisher, regulator, professional body and official product documentation; selected sections only",
                  "curriculum_schedule_and_thresholds":"Author proposal; not issuer accreditation or validated learner timings"},
 "pdf_bookmarks":len(pdf.outline),
 "source_urls_embedded_in_pdf":len(expected_urls),
 "portable_local_links_checked":local_checked,
 "mindmap_topics":40,
 "source_material_preservation":{"snapshot_files_checked":len(baseline),"changed_files":changed,"hash_algorithm":"SHA-256",
        "scope_extensions":[".md",".csv",".xlsx",".pdf",".docx",".json"],"remote_drive_sync_observed":False},
 "recheck_scope":["Need to module and prerequisite traceability","Module to practical output and procurement bridge","16-week time budget and separate Part A/B hours","AR partial/multiple payments, unapplied receipts, due date and historical cutoff",
                 "Financial, AR and spoilage arithmetic","Data grain, joins and period comparability","Formula/AI/authority boundaries","Readable Vietnamese glyphs, tables and diagram"],
})
(ROOT/"QA_Delivery.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding="utf-8")
files=sorted(p for p in ROOT.iterdir() if p.is_file() and p.name!="File_Manifest.csv")
rows=[{"file":p.name,"bytes":p.stat().st_size,"sha256":sha(p)} for p in files]
with (ROOT/"File_Manifest.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["file","bytes","sha256"]);w.writeheader();w.writerows(rows)
with (ROOT/"File_Manifest.csv").open(encoding="utf-8-sig",newline="") as f:
    for row in csv.DictReader(f):assert sha(ROOT/row["file"])==row["sha256"]
print(json.dumps({"status":qa["status"],"original_files_unchanged":len(baseline),"roadmap_pages":len(pdf.pages),"mindmap_pages":1,"core_hours":192,"sources":24,"manifest_files":len(rows),"local_links":local_checked,"source_url_links":len(expected_urls),"main_files":[str(ROOT/"Roadmap_Quan_Ly_16_Tuan.pdf"),str(ROOT/"Mindmap_Quan_Ly_Tong_Hop.pdf")]},ensure_ascii=False))

