from pathlib import Path
import json, subprocess, shutil
from PIL import Image, ImageOps, ImageDraw, ImageFont
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/"_build"/"rendered"
OUT.mkdir(exist_ok=True)
poppler=shutil.which("pdftoppm")
if not poppler:raise RuntimeError("pdftoppm not found")
subprocess.run([poppler,"-r","100","-png",str(ROOT/"Roadmap_Quan_Ly_16_Tuan.pdf"),str(OUT/"roadmap")],check=True,capture_output=True)
subprocess.run([poppler,"-r","144","-png","-singlefile",str(ROOT/"Mindmap_Quan_Ly_Tong_Hop.pdf"),str(OUT/"mindmap")],check=True,capture_output=True)
files=sorted(OUT.glob("roadmap-*.png"),key=lambda p:int(p.stem.split("-")[-1]))
font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",19)
sheets=[]
for offset in range(0,len(files),4):
    part=files[offset:offset+4]
    w,h=part[0] and Image.open(part[0]).size
    sheet=Image.new("RGB",(2*w+30,2*(h+29)+20),"#dce3e2")
    d=ImageDraw.Draw(sheet)
    for j,p in enumerate(part):
        im=Image.open(p).convert("RGB")
        x=10+(j%2)*(w+10);y=10+(j//2)*(h+29)
        d.text((x,y),f"Trang {offset+j+1}",font=font,fill="#163a43")
        sheet.paste(im,(x,y+25))
    name=OUT/f"contact-{offset//4+1:02}.png";sheet.save(name);sheets.append(str(name))
geom=[]
try:
    import pdfplumber
    for filename in ("Roadmap_Quan_Ly_16_Tuan.pdf","Mindmap_Quan_Ly_Tong_Hop.pdf"):
        with pdfplumber.open(ROOT/filename) as pdf:
            for i,p in enumerate(pdf.pages):
                bad=[c for c in p.chars if c["x0"]<0 or c["x1"]>p.width+.5 or c["top"]<0 or c["bottom"]>p.height+.5]
                if bad:geom.append({"file":filename,"page":i+1,"out_of_page_chars":len(bad)})
except ImportError:geom=[{"check":"pdfplumber unavailable"}]
assert not geom,geom
(ROOT/"_build"/"render_checks.json").write_text(json.dumps({"roadmap_pngs":len(files),"mindmap_pngs":1,"contact_sheets":sheets,"out_of_page_text":geom},indent=2),encoding="utf-8")
print(json.dumps({"roadmap_pngs":len(files),"contacts":sheets,"mindmap":str(OUT/"mindmap.png"),"out_of_page_text":geom}))

