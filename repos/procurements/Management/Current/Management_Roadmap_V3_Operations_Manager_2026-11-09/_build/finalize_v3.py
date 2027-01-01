from pathlib import Path
import json,csv,hashlib,re,xml.etree.ElementTree as ET
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent;B=ROOT/"_build";WORK=ROOT.parent
def read(p):return json.loads(p.read_text(encoding="utf-8"))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding="utf-8")
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda:f.read(1048576),b""):h.update(block)
    return h.hexdigest()
meta=read(B/"finalization_metadata.json");d=read(B/"roadmap_v3_content.json")
build=read(B/"build_checks.json");renders=read(B/"render_checks.json");vals=read(B/"validation_results.json")
assert build["roadmap_pages"]==66 and build["mindmap_pages"]==3
assert vals["passed"]==23 and all(x["pass"] for x in vals["cases"])
assert renders["roadmap_images"]==66 and renders["mindmap_images"]==3 and not renders["outside_media_box"]
for row in d["audit"]:
    if row["v2_id"]=="sources-3":row.update(decision="Recheck/Clarify",finding="Source module uses aligned to V3 M01-M10; S15 FEFO wording clarified to eligible earliest-expiry lots.")
    elif row["v2_id"]=="sources-4":row.update(decision="Recheck/Remap",finding="Power Automate source moved to M08/M09; NIST GenAI source moved to M09; source limits retained.")
save(B/"roadmap_v3_content.json",d)
with (ROOT/"V2_Audit_Register.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(d["audit"][0]));w.writeheader();w.writerows(d["audit"])
counts={"V2_Audit_Register.csv":42,"Role_Requirements_V3.csv":6,"Manager_Readiness_Matrix_V3.csv":11,"Metric_Dictionary_V3.csv":14,"Template_Fields_V3.csv":18,"Selected_Sources_V3.csv":44,"Validation_Cases_V3.csv":23,"One_Batch_V3_Raw.csv":4,"Two_Batches_V3_Raw.csv":7}
for name,n in counts.items():
    with (ROOT/name).open(encoding="utf-8-sig",newline="") as f:rs=list(csv.DictReader(f))
    assert len(rs)==n,(name,len(rs),n)
for name in ["Mindmap_V3_Core.svg","Mindmap_V3_Product_Cash.svg","Mindmap_V3_Manager_Practice.svg"]:ET.parse(ROOT/name)
road=PdfReader(ROOT/"Roadmap_Operations_Manager_V3.pdf");mind=PdfReader(ROOT/"Mindmap_Operations_Manager_V3.pdf")
assert len(road.outline)==66 and len(mind.pages)==3
all_text="\n".join(p.extract_text() for p in road.pages)
assert "537,5h" in all_text and "M01-M10" in all_text
save(B/"visual_review.json",meta["visual"])
build["visual_review"]="PASS:66roadmap pages/contact sheets;3mindmaps full images; final source pages rechecked"
renders["manual_visual_review"]="PASS: see visual_review.json"
save(B/"build_checks.json",build);save(B/"render_checks.json",renders)
notes=read(ROOT/"Source_Access_Notes_V3.json")
notes["local_learning_sources"]=["../Part_A_Learning_Library/00_course/lesson_index.md","../Part_A_Learning_Library/00_course/course_guide.md","../Part_B_Learning_Library/00_course/learner_index.md","../Part_B_Learning_Library/07_workbooks/README.md","../Procurement_Roadmap_V2_Mindmap.pdf"]
notes["source_module_mapping_checked"]="V3codes and FEFO wording checked after source inheritance."
save(ROOT/"Source_Access_Notes_V3.json",notes)
before=read(B/"protected_before.json");changed=[]
for x in before["files"]:
    p=WORK/x["file"]
    if not p.exists() or sha(p)!=x["sha256"]:changed.append(x["file"])
assert not changed,changed
integrity={"files_checked":len(before["files"]),"changed":changed,"scope":before["scope"]}
save(B/"protected_after.json",integrity)
completion={"objective_status":"DOCUMENT_DELIVERABLES_COMPLETE","date":meta["date"],"requirements":meta["requirements"],"open_required_work":[],"source_count":44,"read_job_descriptions":3,"team_pages":2,"indexed_only_listing":1,"simulation_cases_passed":23,"roadmap_pages":66,"mindmap_pages":3,"core_hours":336,"combined_procurement_core_hours":536,"combined_min_initial_hours_with_entry_diagnostic":537.5,"integrity":integrity,"initial_v2_manifest_recheck":meta["initial_v2_manifest_recheck"],"evidence_boundary":"Curriculum/research/artifact completion only; not proof user satisfies every manager role or solves every company problem."}
save(ROOT/"Completion_Audit_V3.json",completion)
qa={"status":"VERIFIED_DOCUMENT_DELIVERY","date":meta["date"],"build":build,"numerical_validation":{"passed":23,"failed":0,"details":"_build/validation_results.json"},"visual_review":meta["visual"],"csv_readback_rows":counts,"svg_xml_parse":3,"protected_inputs":integrity,"scope_limits":build["limits"]}
save(ROOT/"QA_Delivery_V3.json",qa)
readme=(ROOT/"README.md").read_text(encoding="utf-8")
assert "537,5h" in readme and "23 validation cases" in readme
for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)",readme):
    if not target.startswith("http") and target!="File_Manifest_V3.csv":assert (ROOT/target).exists(),target
manifest=[{"file":p.name,"bytes":p.stat().st_size,"sha256":sha(p)} for p in sorted(ROOT.iterdir()) if p.is_file() and p.name!="File_Manifest_V3.csv"]
with (ROOT/"File_Manifest_V3.csv").open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["file","bytes","sha256"]);w.writeheader();w.writerows(manifest)
with (ROOT/"File_Manifest_V3.csv").open(encoding="utf-8-sig",newline="") as f:actual=list(csv.DictReader(f))
assert all(sha(ROOT/x["file"])==x["sha256"] and (ROOT/x["file"]).stat().st_size==int(x["bytes"]) for x in actual)
assert len(PdfReader(ROOT/"Roadmap_Operations_Manager_V3.pdf").pages)==66 and len(PdfReader(ROOT/"Mindmap_Operations_Manager_V3.pdf").pages)==3
save(B/"final_readback.json",{"status":"PASS","manifest_files":len(actual),"all_hashes_match":True,"pdf_pages":[66,3],"source_inputs_unchanged":len(before["files"]),"limits":"Mounted-drive readback; no remote-sync/OfficeDesktop or learner outcome observed."})
print(json.dumps({"status":"VERIFIED_DOCUMENT_DELIVERY","manifest_files":len(actual),"protected_unchanged":len(before["files"]),"simulation_cases":23,"roadmap_pages":66,"mindmap_pages":3,"core_hours":336,"requirements_delivered":len(meta["requirements"]),"required_open_work":[]}))

