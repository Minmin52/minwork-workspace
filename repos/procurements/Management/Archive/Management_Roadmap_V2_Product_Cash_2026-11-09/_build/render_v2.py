from pathlib import Path
import json, subprocess, shutil, hashlib
from PIL import Image, ImageDraw, ImageFont
import pdfplumber
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/"_build"/"rendered";OUT.mkdir(exist_ok=True)
before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for pattern in ["roadmap-*.png","mindmap-*.png"] for p in OUT.glob(pattern)}
exe=shutil.which("pdftoppm")
assert exe,"pdftoppm unavailable"
subprocess.run([exe,"-r","100","-png",str(ROOT/"Roadmap_Quan_Ly_V2_20_Tuan.pdf"),str(OUT/"roadmap")],check=True,capture_output=True)
subprocess.run([exe,"-r","144","-png",str(ROOT/"Mindmap_Quan_Ly_V2.pdf"),str(OUT/"mindmap")],check=True,capture_output=True)
files=sorted(OUT.glob("roadmap-*.png"),key=lambda p:int(p.stem.split("-")[-1]))
font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",19)
contacts=[]
for offset in range(0,len(files),4):
    part=files[offset:offset+4]
    with Image.open(part[0]) as im:w,h=im.size
    sheet=Image.new("RGB",(2*w+30,2*(h+29)+20),"#dce3e2");d=ImageDraw.Draw(sheet)
    for j,p in enumerate(part):
        with Image.open(p) as im:
            x=10+(j%2)*(w+10);y=10+(j//2)*(h+29)
            d.text((x,y),f"Trang {offset+j+1}",font=font,fill="#163a43");sheet.paste(im.convert("RGB"),(x,y+25))
    target=OUT/f"contact-{offset//4+1:02}.png";sheet.save(target);contacts.append(str(target))
bad=[]
for name in ["Roadmap_Quan_Ly_V2_20_Tuan.pdf","Mindmap_Quan_Ly_V2.pdf"]:
    with pdfplumber.open(ROOT/name) as pdf:
        for i,p in enumerate(pdf.pages):
            out=[c for c in p.chars if c["x0"]<0 or c["x1"]>p.width+.5 or c["top"]<0 or c["bottom"]>p.height+.5]
            if out:bad.append({"file":name,"page":i+1,"out_of_page_chars":len(out)})
assert not bad,bad
result={"roadmap_pngs":len(files),"mindmap_pngs":len(list(OUT.glob("mindmap-*.png"))),"contacts":contacts,"out_of_page_chars":bad}
result["changed_renderings"]=[p.name for pattern in ["roadmap-*.png","mindmap-*.png"] for p in OUT.glob(pattern) if before.get(p.name)!=hashlib.sha256(p.read_bytes()).hexdigest()]
(ROOT/"_build"/"render_checks.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result))

