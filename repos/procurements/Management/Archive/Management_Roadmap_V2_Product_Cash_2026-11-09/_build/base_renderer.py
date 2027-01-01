from pathlib import Path
import csv, html, json, math, re
from decimal import Decimal as D
from datetime import date
from xml.sax.saxutils import escape as xe
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4, A3, landscape
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
BUILD=ROOT/"_build"
DATA=json.loads((BUILD/"content.json").read_text(encoding="utf-8"))
SOURCES={s["id"]:s for s in DATA["sources"]}
for name,filename in [("Arial","arial.ttf"),("Arial-Bold","arialbd.ttf"),("Arial-Italic","ariali.ttf")]:
    pdfmetrics.registerFont(TTFont(name,str(Path("C:/Windows/Fonts")/filename)))
pdfmetrics.registerFontFamily("Arial",normal="Arial",bold="Arial-Bold",italic="Arial-Italic",boldItalic="Arial-Bold")
NAVY=colors.HexColor("#163A43")
TEAL=colors.HexColor("#176B63")
INK=colors.HexColor("#233C43")
MUTED=colors.HexColor("#51676D")
LINE=colors.HexColor("#D5E1DF")
SOFT=colors.HexColor("#F1F6F5")
STYLE={
"title":ParagraphStyle("title",fontName="Arial-Bold",fontSize=20,leading=25,textColor=NAVY,spaceAfter=13),
"h2":ParagraphStyle("h2",fontName="Arial-Bold",fontSize=11.6,leading=15.5,textColor=TEAL,spaceBefore=9,spaceAfter=4,keepWithNext=True),
"body":ParagraphStyle("body",fontName="Arial",fontSize=10.15,leading=14.6,textColor=INK,spaceAfter=6.5),
"bullet":ParagraphStyle("bullet",fontName="Arial",fontSize=10.15,leading=14.6,textColor=INK,leftIndent=12,bulletIndent=1,spaceAfter=4.5),
"cell":ParagraphStyle("cell",fontName="Arial",fontSize=9.3,leading=12.9,textColor=INK),
"head":ParagraphStyle("head",fontName="Arial-Bold",fontSize=9.3,leading=12.9,textColor=NAVY)}
def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r"\[([^\]]+)\]\(([^)]+)\)",lambda m:'<link href="'+html.escape(m[2],quote=True)+'" color="#176B63">'+m[1]+'</link>',s)
    return re.sub(r"\[(S\d{2})\]",lambda m:'<link href="'+SOURCES[m[1]]["url"]+'" color="#176B63">['+m[1]+']</link>',s)
def table(lines,pid,width):
    rows=[]
    for line in lines:
        row=[v.strip() for v in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?",v) for v in row):continue
        rows.append(row)
    n=len(rows[0])
    assert all(len(r)==n for r in rows),pid
    ratios=([.45,.55] if pid=="metrics" else [.37,.63]) if n==2 else [.21,.40,.39]
    if pid.startswith("weeks-"):ratios=[.18,.44,.38]
    if pid=="recheck":ratios=[.21,.44,.35]
    t=Table([[Paragraph(inline(v),STYLE["head" if i==0 else "cell"]) for v in r] for i,r in enumerate(rows)],colWidths=[width*x for x in ratios],repeatRows=1,hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),SOFT),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7),("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7),("LINEBELOW",(0,0),(-1,-1),.4,LINE)]))
    return t
def blocks(text,pid,width):
    lines=text.strip().splitlines();out=[];i=0
    while i<len(lines):
        s=lines[i].strip()
        if not s:i+=1;continue
        if s.startswith("## "):out.append(Paragraph(inline(s[3:]),STYLE["h2"]));i+=1;continue
        if s.startswith("|"):
            chunk=[]
            while i<len(lines) and lines[i].strip().startswith("|"):chunk.append(lines[i]);i+=1
            out.extend([table(chunk,pid,width),Spacer(1,7)]);continue
        if s.startswith("- "):out.append(Paragraph(inline(s[2:]),STYLE["bullet"],bulletText="•"));i+=1;continue
        if re.match(r"^\d+\.\s",s):out.append(Paragraph(inline(s),STYLE["body"]));i+=1;continue
        chunk=[s];i+=1
        while i<len(lines):
            s=lines[i].strip()
            if not s or s.startswith(("## ","|","- ")) or re.match(r"^\d+\.\s",s):break
            chunk.append(s);i+=1
        out.append(Paragraph(inline(" ".join(chunk)),STYLE["body"]))
    return out
class Doc(BaseDocTemplate):
    def __init__(self,path):
        super().__init__(str(path),pagesize=A4,leftMargin=43,rightMargin=43,topMargin=55,bottomMargin=43,title="Roadmap quản lý bằng dữ liệu - Trứng, sữa",author="Learning roadmap",pageCompression=1)
        self.section_pages={}
        f=Frame(self.leftMargin,self.bottomMargin,self.width,self.height,id="content",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="main",frames=[f],onPage=self.footer))
    def footer(self,c,doc):
        w,h=A4;c.setFillColor(MUTED);c.setFont("Arial",8)
        c.drawString(43,h-29,"QUẢN LÝ BẰNG DỮ LIỆU / TRỨNG, SỮA");c.drawRightString(w-43,h-29,"09.11.2026 | v1.0")
        c.setStrokeColor(LINE);c.setLineWidth(.5);c.line(43,h-37,w-43,h-37)
        c.setFont("Arial",7.8);c.drawString(43,24,"Đề xuất học và thực hành. Ví dụ số là mô phỏng.");c.drawRightString(w-43,24,str(doc.page))
    def afterFlowable(self,f):
        if getattr(f,"sid",None):
            self.section_pages[f.sid]=self.page;self.canv.bookmarkPage(f.sid);self.canv.addOutlineEntry(f.getPlainText(),f.sid,0,False)
def build_roadmap():
    doc=Doc(ROOT/"Roadmap_Quan_Ly_16_Tuan.pdf");story=[]
    for i,p in enumerate(DATA["pages"]):
        if i:story.append(PageBreak())
        title=Paragraph(inline(p["title"]),STYLE["title"]);title.sid=p["id"];story.append(title)
        story.extend(blocks(p["body"],p["id"],doc.width))
    doc.build(story)
    return doc.section_pages

NODES=[
{"id":"M01","title":"Hiểu ngôn ngữ số","weeks":"Tuần 1 • 12h","hours":12,"pre":[],"topics":["Ba báo cáo; số dư và số phát sinh","Lợi nhuận khác tiền; phải thu/phải trả","Tỷ lệ, đơn vị, thuế và thời điểm","Đọc chênh lệch; hỏi đúng câu hỏi","Nguồn số và giới hạn báo cáo"],"out":"Bản đọc số + phạm vi thử","src":["S01"],"proc":"Part A L01-L03"},
{"id":"M02","title":"Dữ liệu và công nợ","weeks":"Tuần 2-4 • 36h","hours":36,"pre":["M01"],"topics":["Khóa, một dòng là gì; chất lượng dữ liệu","Hóa đơn - thu - phân bổ - giảm trừ","Tuổi nợ, ngày chốt và thu chưa phân bổ","Đối chiếu; snapshot; so cùng cơ sở","Excel, Pivot, Power Query; kiểm tổng"],"out":"Sổ AR + aging + cầu nối","src":["S06","S07","S08","S09","S10","S11","S12"],"proc":"Part A L04; Part B B01-B03"},
{"id":"M03","title":"Quản trị dòng tiền","weeks":"Tuần 5-6 • 24h","hours":24,"pre":["M01","M02"],"topics":["Thu/chi theo ngày tiền thực vào/ra","Ngân hàng, AR, AP và nghĩa vụ khác","Dự báo 13 tuần; thực tế; cuốn chiếu","Kịch bản và mức tiền tối thiểu","Vốn lưu động; DSO, DIO, DPO có điều kiện"],"out":"Dự báo tiền + hành động","src":["S02","S03"],"proc":"Part A L03; Part B B07"},
{"id":"M04","title":"Lợi nhuận SKU và kênh","weeks":"Tuần 7-8 • 24h","hours":24,"pre":["M01","M02","M03"],"topics":["Doanh thu thuần, giá vốn, đóng góp","Biến phí, định phí; hòa vốn có giả định","Chiết khấu, trả hàng và hao hụt","Giá - lượng - cơ cấu; tìm nguyên nhân","TCO; chi phí thay đổi; baseline lợi ích"],"out":"Bảng hiệu quả + phép thử","src":["S04","S05","S14","S18"],"proc":"Part B B04-B06, B08"},
{"id":"M05","title":"Hàng tươi và nguồn lực","weeks":"Tuần 9-10 • 24h","hours":24,"pre":["M02","M03","M04"],"topics":["SKU, lô, hạn dùng, FEFO và chất lượng","Nhập - giao - trả - hủy; tồn khả dụng","Nhu cầu; lead time; MOQ; phần đệm","Tải kho, xe, người và điểm nghẽn","Kế hoạch mua - tồn - giao - tiền"],"out":"Kế hoạch 14 ngày theo lô","src":["S02","S13","S14","S15","S16"],"proc":"L14-L15; B10/B12/B15; chuẩn bị R9-R10"},
{"id":"M06","title":"Sản phẩm và định hướng","weeks":"Tuần 11-12 • 24h","hours":24,"pre":["M03","M04","M05"],"topics":["Nhóm khách; jobs, pains và gains","Nhu cầu, đối thủ và hành vi mua lại","SKU/quy cách/kênh/điều khoản bán","Ưu tiên theo tiền, năng lực, chứng cứ","Thử nhỏ PDCA; kế hoạch 90 ngày"],"out":"Một phép thử + ba ưu tiên","src":["S05","S17","S19","S20"],"proc":"L11-L13; B09-B16; chuẩn bị R11"},
{"id":"M07","title":"Workflow và tự động hóa","weeks":"Tuần 13-14 • 24h","hours":24,"pre":["M02","M05","M06"],"topics":["Luồng thực tế; vai trò và thẩm quyền","SOP: điều kiện, quy tắc và ngoại lệ","Log hành động; review; kiểm và sao lưu","Refresh; trigger - condition - action","Chạy lại không trùng; lỗi chuyển người"],"out":"SOP + luồng thử + bàn giao","src":["S08","S10","S17","S21"],"proc":"Part A L05-L10; chuẩn bị R8/R11"},
{"id":"M08","title":"AI và vận dụng tổng hợp","weeks":"Tuần 15-16 • 24h","hours":24,"pre":["M02","M03","M04","M05","M06","M07"],"topics":["Dữ liệu - nhiệm vụ - quy tắc - đầu ra","Tóm tắt, trích trường, nêu câu hỏi","Kiểm 20 tình huống; số và nguồn","Bảo mật; quyền; người kiểm tra","Tình huống mới; portfolio; đo lại"],"out":"Trợ lý có kiểm tra + portfolio","src":["S22"],"proc":"Procurement V2 R11-R12 (kế hoạch)"}
]
MW,MH=landscape(A3);SVG=[]
def svgcolor(c):return c.hexval().replace("0x","#")
def tx(c,x,y,s,size=10,font="Arial",color=INK,anchor="start"):
    c.setFont(font,size);c.setFillColor(color)
    if anchor=="middle":c.drawCentredString(x,y,s)
    elif anchor=="end":c.drawRightString(x,y,s)
    else:c.drawString(x,y,s)
    SVG.append(f'<text x="{x:.2f}" y="{MH-y:.2f}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{700 if font=="Arial-Bold" else 400}" fill="{svgcolor(color)}" text-anchor="{anchor}">{xe(s)}</text>')
def box(c,x,y,w,h,fill,stroke=LINE,r=7):
    c.setFillColor(fill);c.setStrokeColor(stroke);c.setLineWidth(.6);c.roundRect(x,y,w,h,r,fill=1,stroke=1)
    SVG.append(f'<rect x="{x:.2f}" y="{MH-y-h:.2f}" width="{w}" height="{h}" rx="{r}" fill="{svgcolor(fill)}" stroke="{svgcolor(stroke)}" stroke-width=".6"/>')
def curve(c,x1,y1,x2,y2):
    mid=(x1+x2)/2;c.setStrokeColor(colors.HexColor("#9CB5B0"));c.setLineWidth(.8)
    p=c.beginPath();p.moveTo(x1,y1);p.curveTo(mid,y1,mid,y2,x2,y2);c.drawPath(p)
    SVG.append(f'<path d="M{x1},{MH-y1} C{mid},{MH-y1} {mid},{MH-y2} {x2},{MH-y2}" fill="none" stroke="#9cb5b0" stroke-width=".8"/>')
def build_map():
    c=canvas.Canvas(str(ROOT/"Mindmap_Quan_Ly_Tong_Hop.pdf"),pagesize=(MW,MH),pageCompression=1)
    c.setTitle("Mindmap kiến thức quản lý - Trứng, sữa");c.setAuthor("Learning roadmap")
    tx(c,38,MH-42,"BẢN ĐỒ KIẾN THỨC QUẢN LÝ",22,"Arial-Bold",NAVY)
    tx(c,38,MH-64,"Trứng, sữa • 16 tuần x 12 giờ = 192 giờ • Công nợ là bài thực hành ưu tiên",11.5,color=MUTED)
    tx(c,38,MH-83,"Mã M01-M08 khớp roadmap. Nền dữ liệu, kiểm tra và giao tiếp được dùng xuyên suốt.",10,color=MUTED)
    cw,ch=350,140;cx,cy=MW/2,445;rw,rh=268,154;positions=[]
    for i,n in enumerate(NODES):
        x=38 if i<4 else MW-38-cw;top=724-155*(i%4);y=top-ch
        curve(c,cx-rw/2 if i<4 else cx+rw/2,cy,x+cw if i<4 else x,y+ch/2)
        positions.append((n,x,y,top))
    box(c,cx-rw/2,cy-rh/2,rw,rh,NAVY,NAVY,12)
    for dy,s,sz,b in [(43,"QUẢN LÝ BẰNG DỮ LIỆU",14.5,True),(19,"TIỀN • HÀNG • NGƯỜI • GIÁ TRỊ",10.8,False),(-6,"Quyết định → Số → Nguồn",11.5,False),(-27,"Hành động → Đo lại → Chuẩn hóa",10.9,False),(-54,"Đầu tiên: công nợ đối chiếu được",10.4,False)]:
        tx(c,cx,cy+dy,s,sz,"Arial-Bold" if b else "Arial",colors.white,"middle")
    for n,x,y,top in positions:
        box(c,x,y,cw,ch,SOFT);tx(c,x+13,top-20,n["id"]+"  "+n["title"],12.3,"Arial-Bold",TEAL);tx(c,x+13,top-36,n["weeks"],9.6,color=MUTED)
        for j,t in enumerate(n["topics"]):
            assert pdfmetrics.stringWidth("• "+t,"Arial",9.9)<cw-25,(n["id"],t)
            tx(c,x+13,top-53-j*12.2,"• "+t,9.9)
        tx(c,x+13,y+17,"Đầu ra: "+n["out"],9.7,"Arial-Bold")
        tx(c,x+13,y+5,"Nguồn: "+", ".join(n["src"]),7.9,color=MUTED)
    tx(c,38,90,"TRÌNH TỰ CHÍNH:  M01 → M02 → M03 → M04 → M05 → M06 → M07 → M08",11.6,"Arial-Bold",NAVY)
    tx(c,38,70,"Công nợ → lịch thu → tiền mua hàng  |  MOQ/hạn dùng → hao hụt → lợi nhuận  |  Nhu cầu khách → yêu cầu nhà cung cấp",10.1)
    tx(c,38,52,"SOP và dữ liệu đã đối chiếu → AI hỗ trợ → lỗi quay lại sửa nguồn/quy trình. Power BI/SQL chỉ học khi có nhu cầu.",9.8)
    tx(c,38,30,"09.11.2026 • Đề xuất học, không phải chuẩn chứng chỉ. Nguồn, logic và tiêu chí chuyển bước nằm trong roadmap.",9,color=MUTED)
    c.showPage();c.save()
    (ROOT/"Mindmap_Quan_Ly.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW:.2f}pt" height="{MH:.2f}pt" viewBox="0 0 {MW:.2f} {MH:.2f}" role="img" aria-labelledby="title desc"><title id="title">Mindmap quản lý công ty trứng, sữa</title><desc id="desc">Tám nhánh từ hiểu số đến công nợ, tiền, lợi nhuận, nguồn lực, sản phẩm, workflow và AI; mỗi nhánh có nội dung và đầu ra.</desc><rect width="100%" height="100%" fill="white"/>'+"\n".join(SVG)+"</svg>",encoding="utf-8")
def export_text():
    md=["# Roadmap quản lý bằng dữ liệu - Trứng, sữa\n\nBản 1.0 | 09/11/2026 | 16 tuần, 192 giờ.\n\n## Mục lục\n"]
    md += [f'- [{p["title"]}](#{p["id"]})' for p in DATA["pages"]]
    md += [f'\n\n<a id="{p["id"]}"></a>\n\n# {p["title"]}\n\n{p["body"].strip()}\n' for p in DATA["pages"]]
    md += ["\n## Liên kết nguồn nhanh\n"]+[f'[{s["id"]}]: {s["url"]}' for s in DATA["sources"]]
    (ROOT/"Roadmap_Quan_Ly.md").write_text("\n".join(md),encoding="utf-8")
    mm=["mindmap","  root((Quản lý công ty trứng, sữa))"]
    for n in NODES:
        mm += [f'    {n["id"]}["{n["id"]} - {n["title"]} | {n["weeks"]}"]']
        mm += [f'      {n["id"]}_{j}["{t}"]' for j,t in enumerate(n["topics"])]
    mm="\n".join(mm)+"\n"
    (ROOT/"Mindmap_Quan_Ly.mmd").write_text(mm,encoding="utf-8")
    out=["# Mindmap kiến thức quản lý\n\n09/11/2026 | [PDF A3](Mindmap_Quan_Ly_Tong_Hop.pdf) | [Vector SVG](Mindmap_Quan_Ly.svg)\n",chr(96)*3+"mermaid\n"+mm+chr(96)*3+"\n","## Nền trước và điểm nối\n"]
    for n in NODES:
        out += [f'### {n["id"]} - {n["title"]}\n\n{n["weeks"]}. Nền trước: {", ".join(n["pre"]) or "tỷ lệ, đơn vị; khảo sát tuần 1"}. Đầu ra: {n["out"]}. Nối procurement: {n["proc"]}.\n',"Nguồn: "+", ".join(f'[{s}]({SOURCES[s]["url"]})' for s in n["src"])+".\n"]
    out += ["## Liên hệ chéo\n\n- M02 → M03: công nợ và hẹn trả thành lịch thu có nguồn.\n- M03 → M05/M06: tiền ràng buộc mua và tăng trưởng.\n- M05 → M04: hủy, trả và phục vụ giải thích hiệu quả.\n- M06 → procurement: nhu cầu khách thành yêu cầu chất lượng, quy cách và giao hàng.\n- M07 → M08: quy tắc và quyền rõ giúp kiểm trợ lý.\n- M08 → M02/M07: lỗi quay về sửa nguồn hoặc quy trình.\n\nPower BI/SQL (S23-S24) là nhánh có điều kiện ngoài tuyến lõi. Xem roadmap để biết giới hạn. Đây là đề xuất học, không phải chứng chỉ hay kết quả học được xác nhận.\n"]
    (ROOT/"Mindmap_Quan_Ly.md").write_text("\n".join(out),encoding="utf-8")
    with (ROOT/"Nguon_Hoc.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["id","title","by","read","use","limit","url","checked_date"]);w.writeheader()
        for s in DATA["sources"]:w.writerow({**s,"checked_date":DATA["date"]})
def verify(sp):
    r=PdfReader(ROOT/"Roadmap_Quan_Ly_16_Tuan.pdf");m=PdfReader(ROOT/"Mindmap_Quan_Ly_Tong_Hop.pdf")
    expected=[p["id"] for p in DATA["pages"]];assert set(sp)==set(expected)
    spills=[]
    for i,p in enumerate(DATA["pages"]):
        end=sp[DATA["pages"][i+1]["id"]]-1 if i+1<len(DATA["pages"]) else len(r.pages)
        if end>sp[p["id"]]:spills.append({"section":p["id"],"start":sp[p["id"]],"end":end})
    text="\n".join(p.extract_text() for p in r.pages);mt=m.pages[0].extract_text()
    assert "phân bổ" in text.lower() and "quản lý" in text.lower() and "192" in text
    assert len(m.pages)==1 and all(n["id"] in mt for n in NODES)
    refs=set(re.findall(r"\[(S\d{2})\]","\n".join(p["body"] for p in DATA["pages"])))
    assert refs<=set(SOURCES)
    assert sum(n["hours"] for n in NODES)==192
    for i,n in enumerate(NODES):assert set(n["pre"])<={z["id"] for z in NODES[:i]}
    checks={"finance_cash":100-80==20,"finance_profit":60-40==20,"finance_balance":20+60+40==120,"ar_t0_invoice":D(25)-D(8)-D(".5")==D("16.5"),"ar_t0_ledger":D("16.5")-D("1.5")==D(15),"ar_t1_ledger":D(15)+D(6)-D(2)==D(19),"ar_t1_invoice":D("16.5")+D(6)-D(2)==D("20.5"),"ar_allocation_no_double_count":D("20.5")-D("1.5")-(D("1.5")-D("1.5"))==D(19),"overdue_days":(date(2026,11,30)-date(2026,11,20)).days==10,"overdue_t1":D(5)+D("4.5")==D("9.5"),"eggs_contribution":90*32000-100*25000-90*1000==290000,"eggs_spoilage":540000-290000==10*25000,"core_hours":12+36+6*24==16*12==192,"combined_hours":192+200==392 and math.ceil(392/12)==33}
    assert all(checks.values()),checks
    links=[]
    for label,target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)",(ROOT/"Roadmap_Quan_Ly.md").read_text(encoding="utf-8")):
        if target.startswith("../"):links.append({"target":target,"exists":(ROOT/target).resolve().exists()})
    assert all(x["exists"] for x in links)
    qa={"date":DATA["date"],"status":"CONTENT_AND_PDF_BUILD_CHECKED","roadmap_pages":len(r.pages),"mindmap_pages":len(m.pages),"expected_sections":len(DATA["pages"]),"section_pages":sp,"sections_spilling":spills,"modules":8,"core_hours":192,"source_count":len(SOURCES),"missing_source_ids":sorted(refs-set(SOURCES)),"local_links":links,"arithmetic_checks":checks,"unicode_replacement_characters":text.count("\ufffd"),"visual_review":"PENDING_RENDER_AND_INSPECTION","limits":["No company financial data audited.","No learner outcome or time pilot observed.","Author review only; no independent reviewer claimed.","No Excel Desktop workbook or live automation created.","Check originals unchanged at delivery."]}
    (BUILD/"build_checks.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding="utf-8")
    (BUILD/"roadmap-extracted.txt").write_text(text,encoding="utf-8")
    (BUILD/"nodes.json").write_text(json.dumps(NODES,ensure_ascii=False,indent=2),encoding="utf-8")
    return qa
def readme(qa):
    content=f"""# Roadmap học quản lý cho công ty trứng, sữa

Ngày nghiên cứu: 09/11/2026. Trọng tâm 30 ngày đầu: công nợ có nguồn đối chiếu và lịch sử so sánh. Tuyến lõi: 16 tuần, 192 giờ, 12 giờ/tuần; một buổi 2 giờ dự phòng mỗi tuần.

- [Roadmap đầy đủ - {qa['roadmap_pages']} trang PDF](Roadmap_Quan_Ly_16_Tuan.pdf)
- [Mindmap tổng hợp - 1 trang A3 ngang](Mindmap_Quan_Ly_Tong_Hop.pdf)
- [Roadmap có thể sửa](Roadmap_Quan_Ly.md)
- [Mindmap có thể sửa và quan hệ nền trước](Mindmap_Quan_Ly.md)
- [Mindmap vector SVG](Mindmap_Quan_Ly.svg)
- [Nguồn Mermaid để nhập công cụ vẽ](Mindmap_Quan_Ly.mmd)
- [24 nguồn học và phần nên đọc](Nguon_Hoc.csv)

Đọc “30 ngày đầu” để bắt đầu. Roadmap có bookmark từng phần và liên kết nguồn. Mindmap nên in A3 hoặc phóng to trên màn hình. Liên kết sang thư viện procurement dùng vị trí cùng thư mục cha hiện tại.

192 giờ không chứa học trọn Part A/B (200 giờ). Dùng lại năng lực đã chứng minh bằng bài chuyển giao; không tự trừ giờ trùng. Ví dụ số mới là mô phỏng. Kiểm tra file không xác nhận năng lực, công nợ hoặc lợi ích đã đạt.

[Biên bản kiểm tra](QA_Delivery.json). Thư mục _build giữ nội dung và mã tạo PDF để có thể cập nhật; không chứa lời giải đánh giá G1/G2.
"""
    (ROOT/"README.md").write_text(content,encoding="utf-8")
if __name__=="__main__":
    sp=build_roadmap();build_map();export_text();qa=verify(sp);readme(qa)
    print(json.dumps({"roadmap_pages":qa["roadmap_pages"],"mindmap_pages":qa["mindmap_pages"],"spills":qa["sections_spilling"],"sections":sp},ensure_ascii=False))

