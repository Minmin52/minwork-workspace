from pathlib import Path
from xml.sax.saxutils import escape as xe
from collections import Counter
import json,csv,hashlib,math,re,subprocess
import pdfplumber
from pypdf import PdfReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT=Path(__file__).resolve().parent.parent;BUILD=ROOT/"_build"
P=json.loads((BUILD/"visual_plan.json").read_text(encoding="utf-8"))
SRC=Path(P["v3_root"]);REF=Path(P["reference"])
KM=json.loads((SRC/"Knowledge_Map_V3.json").read_text(encoding="utf-8"))
MODS={m["id"]:m for m in KM["modules"]}
W,H=P["page"];SVG=[];CHECKS=[]
OUT=ROOT/"Operations_Manager_Visual_Map_V3.pdf"
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1048576),b""):h.update(b)
    return h.hexdigest()
protected=[REF]+sorted(p for p in SRC.iterdir() if p.is_file())
before={str(p):sha(p) for p in protected}
for name,fn in [("Arial","arial.ttf"),("Arial-Bold","arialbd.ttf"),("Times","times.ttf"),("Times-Bold","timesbd.ttf")]:
    pdfmetrics.registerFont(TTFont(name,str(Path("C:/Windows/Fonts")/fn)))
C=canvas.Canvas(str(OUT),pagesize=(W,H),pageCompression=1)
C.setTitle("Operations Manager - Visual Map V3")
C.setAuthor("Management Learning Roadmap")
C.setSubject("A one-page visual companion to Roadmap and Mindmap V3;28weeks,336hours")
INK="#17222E";WHITE="#FFFFFF"
PALETTE=[("#BC570E","#FCE4D6"),("#548235","#E2EFDA"),("#222B35","#D6DCE4"),("#1F4E78","#DDEBF7"),("#637EAF","#E8EDF6"),("#AE7900","#FFF2CC"),("#BC570E","#FCE4D6"),("#548235","#E2EFDA"),("#1F4E78","#DDEBF7")]
def rect(x,top,w,h,color,stroke=None):
    assert 0<=x<=W and 0<=top<=H and x+w<=W+.01 and top+h<=H+.01
    C.setFillColor(color)
    if stroke:
        C.setStrokeColor(stroke);C.setLineWidth(1.2)
    C.rect(x,H-top-h,w,h,fill=1,stroke=1 if stroke else 0)
    SVG.append(f'<rect x="{x:g}" y="{top:g}" width="{w:g}" height="{h:g}" fill="{color}"'+(f' stroke="{stroke}" stroke-width="1.2"' if stroke else '')+'/>')
def metrics(font,size):
    return pdfmetrics.getAscent(font)*size/1000,pdfmetrics.getDescent(font)*size/1000
def wrap(txt,font,size,width):
    lines=[]
    for para in txt.split("\n"):
        line=""
        for word in para.split():
            assert pdfmetrics.stringWidth(word,font,size)<=width,("WORD_TOO_LONG",word)
            candidate=(line+" "+word).strip()
            if line and pdfmetrics.stringWidth(candidate,font,size)>width:lines.append(line);line=word
            else:line=candidate
        lines.append(line)
    return lines
def text(x,top,s,font,size,color=INK,maxw=None):
    if maxw is not None:assert pdfmetrics.stringWidth(s,font,size)<=maxw+.1,(s,size,maxw)
    asc,desc=metrics(font,size);baseline=H-top-asc
    C.setFillColor(color);C.setFont(font,size);C.drawString(x,baseline,s)
    family="Arial" if font.startswith("Arial") else "Times New Roman"
    weight="700" if "Bold" in font else "400"
    SVG.append(f'<text x="{x:.3f}" y="{top+asc:.3f}" font-family="{family}" font-size="{size:g}" font-weight="{weight}" fill="{color}">{xe(s)}</text>')
    CHECKS.append({"text":s,"x":round(x,3),"top":round(top,3),"font":font,"size":size,"right":round(x+pdfmetrics.stringWidth(s,font,size),3),"bottom":round(top+asc-desc,3)})
def block(x,top,w,h,txt,font,size,leading,pad=0,center=False,label=""):
    lines=wrap(txt,font,size,w-2*pad);asc,desc=metrics(font,size)
    total=asc-desc+(len(lines)-1)*leading
    assert total<=h-2*pad+.15,("BLOCK_OVERFLOW",label,len(lines),total,h-2*pad,lines)
    y=top+pad+(h-2*pad-total)/2 if center else top+pad
    for line in lines:text(x+pad,y,line,font,size,maxw=w-2*pad);y+=leading
    return {"lines":len(lines),"height":round(total,3)}
def numbered_cell(x,top,w,h,n,fill,body,font,size,leading,pad,center=False,label=""):
    rect(x,top,34,h,fill,WHITE);rect(x+34,top,w-34,h,fill,WHITE)
    text(x+12,top+10,str(n),"Times-Bold",17)
    return block(x+34,top,w-34,h,body,font,size,leading,pad,center,label)
def card(n,i):
    m=MODS[n["id"]];x=45+(i%3)*445;top=151+(i//3)*225;w=420;h=204
    dark,light=PALETTE[i]
    rect(x,top,w,h,light)
    rect(x,top,w,31,dark)
    a,b=m["weeks"];wk=str(a) if a==b else f"{a}-{b}"
    label=f"MODULE {m['id']}  |  "+("WEEK " if a==b else "WEEKS ")+wk+f"  |  {m['hours']}H"
    text(x+12,top+7,label,"Arial-Bold",16,WHITE,w-24)
    title_size=21
    while pdfmetrics.stringWidth(n["title"],"Times-Bold",title_size)>396:title_size-=.25
    assert title_size>=19
    block(x+12,top+31,w-24,43,n["title"],"Times-Bold",title_size,23,center=True,label=n["id"]+" title")
    focus_top=top+74
    if n["id"]=="M06":
        numbered_cell(x,focus_top,w,56,1,light,n["focus"],"Times",14.8,16.8,2.5,True,n["id"]+" focus")
    else:
        numbered_cell(x,focus_top,w,56,1,light,n["focus"],"Times",16.7,18.6,5,True,n["id"]+" focus")
    out_top=top+130
    rect(x,out_top,34,62,light,WHITE);rect(x+34,out_top,w-34,62,WHITE,WHITE)
    text(x+12,out_top+9,"2","Times-Bold",17)
    lines=wrap(n["can_do"],"Times",16,w-34-14)
    assert len(lines)<=2,(n["id"],lines)
    asc,desc=metrics("Times",16);cando_height=asc-desc+(len(lines)-1)*18.6
    out_font=15.2;oa,od=metrics("Times-Bold",out_font)
    total=cando_height+2+(oa-od)
    assert total<=56,(n["id"],total)
    yy=out_top+(62-total)/2
    for line in lines:text(x+41,yy,line,"Times",16,maxw=w-48);yy+=18.6
    yy=out_top+(62-total)/2+cando_height+2
    text(x+41,yy,m["out"],"Times-Bold",out_font,maxw=w-48)
    # White horizontal line below the title, matching the reference spreadsheet style.
    C.setStrokeColor(WHITE);C.setLineWidth(1.3);C.line(x,H-(top+74),x+w,H-(top+74))
    SVG.append(f'<path d="M{x},{top+74} H{x+w}" stroke="white" stroke-width="1.3"/>')
text(45,24,"OPERATIONS MANAGER  |  VISUAL MAP V3","Arial-Bold",31,maxw=1310)
text(45,74,"10 Modules  |  28 Weeks  |  336 Hours  |  12 Hours/Week  |  Vietnam - Agriculture & Food/FMCG","Times",19,maxw=1310)
text(45,108,"Đọc trái sang phải, trên xuống dưới. Ưu tiên 30 ngày đầu: AR baseline. Product 72h đã nằm trong tổng 336h.","Times",16.7,maxw=1310)
for i,n in enumerate(P["cards"]):card(n,i)
# Module10 spans the entire width like the cumulative lesson in the supplied model.
m=MODS["M10"];n=P["final_card"];x,top,w,h=45,827,1310,140
rect(x,top,w,h,"#DDEBF7");rect(x,top,w,31,INK)
text(x+12,top+7,"MODULE M10  |  WEEKS 27-28  |  24H","Arial-Bold",16,WHITE,w-24)
text(x+12,top+44,n["title"],"Times-Bold",23,maxw=w-24)
text(x+12,top+79,n["focus"],"Times-Bold",18,maxw=w-24)
text(x+12,top+108,n["can_do"],"Times",18,maxw=w-24)
text(45,987,"1 = Focus  |  2 = Can do + Output. Excel/Power Query dùng từ M01-M02; M09 củng cố và tự động hóa.","Times",15,maxw=1310)
text(45,1010,"Links: Data -> Cash -> Economics -> Inventory/Product | People -> SOP/Controls -> AI | Procurement: Spec, MOQ, TCO, Terms/AP, Supplier Review.","Times",14.5,maxw=1310)
text(45,1031,"Dùng cùng Roadmap/Mindmap V3 đầy đủ. Can do là mục tiêu thực hành, chưa phải năng lực đã xác nhận. 10 Nov 2026 | Visual 1.0","Times",13.3,maxw=1310)
C.showPage();C.save()
(ROOT/"Operations_Manager_Visual_Map_V3.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">Operations Manager Visual Map V3</title><desc id="desc">Ten learning modules,28weeks,336hours. Nine colored spreadsheet-style cards and a final full-width Manager Portfolio card. English technical terms and Vietnamese practical outcomes.</desc><rect width="100%" height="100%" fill="white"/>'+"\n".join(SVG)+"</svg>",encoding="utf-8")
r=PdfReader(OUT);assert len(r.pages)==1
txt=r.pages[0].extract_text();assert "\ufffd" not in txt
for i in range(1,11):assert f"M{i:02}" in txt and f"E{i:02}" in txt
for i in range(1,7):assert f"SP{i:02}" in txt
assert sum(m["hours"] for m in MODS.values())==336
assert [w for m in MODS.values() for w in range(m["weeks"][0],m["weeks"][1]+1)]==list(range(1,29))
assert MODS["M06"]["hours"]==72
with pdfplumber.open(OUT) as pdf:
    p=pdf.pages[0]
    out_of_bounds=[{"text":c["text"],"x0":c["x0"],"x1":c["x1"],"top":c["top"],"bottom":c["bottom"]} for c in p.chars if c["text"].strip() and (c["x0"]<-.1 or c["x1"]>W+.1 or c["top"]<-.1 or c["bottom"]>H+.1)]
    assert not out_of_bounds,out_of_bounds
after={str(p):sha(p) for p in protected};assert before==after
modules=[{"id":m["id"],"weeks":m["weeks"],"hours":m["hours"],"output":m["out"]} for m in MODS.values()]
(BUILD/"content_mapping.json").write_text(json.dumps(modules,ensure_ascii=False,indent=2),encoding="utf-8")
qa={"status":"CONTENT_AND_GEOMETRY_PASS","output_pages":1,"page_points":[W,H],"modules":10,"weeks":28,"core_hours":336,"product_hours_included":72,"outputs":10,"product_steps":6,"text_blocks_fit":True,"outside_page_characters":0,"protected_inputs":len(protected),"protected_unchanged":True,"source_before":before,"source_after":after,"visual_review":"PENDING_RENDER_AND_INSPECTION","scope":"Visual summary of existingV3; no new curriculum or learner outcome; exact reference page size, grid, palette and font families adapted."}
(BUILD/"build_qa.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding="utf-8")
(BUILD/"drawn_text.json").write_text(json.dumps(CHECKS,ensure_ascii=False,indent=2),encoding="utf-8")
subprocess.run(["pdftoppm","-f","1","-singlefile","-scale-to","2240","-png",str(OUT),str(ROOT/"Operations_Manager_Visual_Map_V3")],check=True,capture_output=True)
print(json.dumps({"pdf":str(OUT),"pages":1,"modules":10,"hours":336,"protected_files_unchanged":len(protected),"visual_review":"PENDING"},ensure_ascii=False))

