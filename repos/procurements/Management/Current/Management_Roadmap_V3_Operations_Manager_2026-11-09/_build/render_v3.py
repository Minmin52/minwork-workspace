from pathlib import Path
import json,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageOps,ImageDraw,ImageFont
import pdfplumber
ROOT=Path(__file__).resolve().parent.parent
BUILD=ROOT/"_build";OUT=BUILD/"rendered";OUT.mkdir(exist_ok=True)
poppler=shutil.which("pdftoppm")
assert poppler,"pdftoppm required"
jobs=[("Roadmap_Operations_Manager_V3.pdf","roadmap",105),("Mindmap_Operations_Manager_V3.pdf","mindmap",115)]
def render(job):
    name,prefix,dpi=job
    subprocess.run([poppler,"-png","-r",str(dpi),str(ROOT/name),str(OUT/prefix)],check=True,capture_output=True)
with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(render,jobs))
font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",19)
roads=sorted(OUT.glob("roadmap-*.png"))
for batch in range(0,len(roads),4):
    group=roads[batch:batch+4];cw,ch=630,920
    sheet=Image.new("RGB",(2*cw,2*ch),(222,230,234));draw=ImageDraw.Draw(sheet)
    for j,p in enumerate(group):
        im=Image.open(p).convert("RGB");im.thumbnail((cw-20,ch-40))
        x=(j%2)*cw+(cw-im.width)//2;y=(j//2)*ch+30
        sheet.paste(im,(x,y));draw.text(((j%2)*cw+12,(j//2)*ch+5),p.stem,fill="#183b4b",font=font)
    sheet.save(OUT/f"contact-{batch//4+1:02}.png")
geometry=[];bad=[]
for name,_,_ in jobs:
    with pdfplumber.open(ROOT/name) as pdf:
        for i,p in enumerate(pdf.pages):
            chars=[c for c in p.chars if c.get("text","").strip()]
            outside=[c for c in chars if c["x0"]<-.4 or c["x1"]>p.width+.4 or c["top"]<-.4 or c["bottom"]>p.height+.4]
            if outside:bad.append({"file":name,"page":i+1,"outside_count":len(outside),"sample":outside[:3]})
            geometry.append({"file":name,"page":i+1,"characters":len(chars),"outside":len(outside),"min_x":round(min(c["x0"] for c in chars),2),"max_x":round(max(c["x1"] for c in chars),2)})
assert not bad,bad
report={"status":"RENDERED_GEOMETRY_PASS","roadmap_images":len(roads),"mindmap_images":len(list(OUT.glob("mindmap-*.png"))),"contact_sheets":len(list(OUT.glob("contact-*.png"))),"outside_media_box":[],"pages":geometry,"manual_visual_review":"PENDING"}
(BUILD/"render_checks.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({k:report[k] for k in ["status","roadmap_images","mindmap_images","contact_sheets"]}))

