from pathlib import Path
import csv, hashlib, importlib.util, json, math, re, shutil
from decimal import Decimal as D
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, PageBreak
from reportlab.lib import colors
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
BUILD=ROOT/"_build"
V1=ROOT.parent/"Management_Roadmap_2026-11-09"
base_path=BUILD/"base_renderer.py"
if not base_path.exists():shutil.copyfile(V1/"_build"/"build.py",base_path)
spec=importlib.util.spec_from_file_location("base_renderer",base_path)
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
DATA=json.loads((BUILD/"content.json").read_text(encoding="utf-8"))
b.ROOT=ROOT;b.BUILD=BUILD;b.DATA=DATA;b.SOURCES={s["id"]:s for s in DATA["sources"]}
NODES=b.NODES
NODES[5].update(title="Sản phẩm, danh mục và tiền",weeks="Tuần 11-16 • 72h",hours=72,
 topics=["SP01 danh mục; SP02 nhu cầu/mã mới","SP03 lời, vốn ứng và lịch thu tiền","SP04 nguồn cung; SP05 thử có đo","SP06 mở rộng, sửa, chờ hoặc dừng","Chi tiết sản phẩm và tiền: trang 2"],
 out="Hồ sơ sản phẩm + lời và tiền",src=["S02","S03","S05","S19","S25","S26","S27","S28"],
 proc="L11-L15; B04-B23; SP01-SP06")
NODES[6]["weeks"]="Tuần 17-18 • 24h"
NODES[7]["weeks"]="Tuần 19-20 • 24h"
PRODUCT=[
 {"id":"SP01","title":"Danh mục hiện tại","week":11,"pre":["M02","M04","M05"],"topics":["SKU x kênh; vai trò trong danh mục","Đóng góp, tồn, công nợ và tải nguồn lực","Giữ/sửa/chờ/dừng bằng phần thay đổi"],"out":"Bảng danh mục + một quyết định","src":["S28"]},
 {"id":"SP02","title":"Nhu cầu và mã mới","week":12,"pre":["SP01"],"topics":["Khách nào; tình huống mua nào?","Hàng/quy cách/kênh/giá/điều khoản","Mua lại và ảnh hưởng SKU hiện có"],"out":"Phiếu sản phẩm một trang","src":["S19","S20","S26"]},
 {"id":"SP03","title":"Lời, vốn và thời điểm tiền","week":13,"pre":["SP02","M03","M04"],"topics":["Từng đơn vị, cả lô và cả danh mục","Chi phí mở thử; tồn khác hủy","Lịch tiền và mức âm sâu nhất; lô kế"],"out":"Bảng kinh tế + vốn ứng đỉnh","src":["S02","S03","S04","S05"]},
 {"id":"SP04","title":"Nguồn cung và phép thử","week":14,"pre":["SP03","M05"],"topics":["MOQ, lead time, hạn nhận, chất lượng","Giả thuyết, phép thử, chỉ số và ngưỡng","Trần chi/tiền ứng; phạm vi và quyền"],"out":"Kế hoạch thử và cung ứng","src":["S13","S14","S15","S16","S27"]},
 {"id":"SP05","title":"Đo nhóm thử và học lại","week":15,"pre":["SP04","M02"],"topics":["Bán ra, mua lại, trả/hủy và đóng góp","Thu đã đến hạn; nhóm đủ thời gian","Không bỏ kết quả kém hay dữ liệu thiếu"],"out":"Báo cáo kết quả và điều chưa biết","src":["S17","S27"]},
 {"id":"SP06","title":"Mở rộng, sửa, chờ hoặc dừng","week":16,"pre":["SP01","SP02","SP03","SP04","SP05"],"topics":["Kiểm cả danh mục và các lô chồng nhau","Mở rộng theo tiền và năng lực thật","Dừng vẫn còn tồn, AR, AP và cam kết"],"out":"Quyết định + kế hoạch 90 ngày","src":["S25","S28"]}
]
class V2Doc(b.Doc):
    def __init__(self,path):
        super().__init__(path);self.title="Roadmap V2 - Quản lý, sản phẩm và dòng tiền";self.author="Learning roadmap"
    def footer(self,c,doc):
        w,h=b.A4;c.setFillColor(b.MUTED);c.setFont("Arial",8)
        c.drawString(43,h-29,"QUẢN LÝ, SẢN PHẨM VÀ DÒNG TIỀN / TRỨNG, SỮA");c.drawRightString(w-43,h-29,"09.11.2026 | v2.0")
        c.setStrokeColor(b.LINE);c.setLineWidth(.5);c.line(43,h-37,w-43,h-37)
        c.setFont("Arial",7.8);c.drawString(43,24,"Đề xuất học và thực hành. Ví dụ số là mô phỏng.");c.drawRightString(w-43,24,str(doc.page))
def roadmap():
    doc=V2Doc(ROOT/"Roadmap_Quan_Ly_V2_20_Tuan.pdf");story=[]
    for i,p in enumerate(DATA["pages"]):
        if i:story.append(PageBreak())
        title=Paragraph(b.inline(p["title"]),b.STYLE["title"]);title.sid=p["id"];story.append(title)
        story.extend(b.blocks(p["body"],p["id"],doc.width))
    doc.build(story);return doc.section_pages
def svg_save(name,title):
    from xml.sax.saxutils import escape
    (ROOT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{b.MW:.2f}pt" height="{b.MH:.2f}pt" viewBox="0 0 {b.MW:.2f} {b.MH:.2f}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><rect width="100%" height="100%" fill="white"/>'+"\n".join(b.SVG)+"</svg>",encoding="utf-8")
def arrow(c,x1,y1,x2,y2,color=None):
    color=color or b.MUTED;c.setStrokeColor(color);c.setLineWidth(.75);c.line(x1,y1,x2,y2)
    b.SVG.append(f'<line x1="{x1}" y1="{b.MH-y1}" x2="{x2}" y2="{b.MH-y2}" stroke="{b.svgcolor(color)}" stroke-width=".75"/>')
    a=math.atan2(y2-y1,x2-x1);r=4
    pts=[(x2,y2),(x2-r*math.cos(a-.55),y2-r*math.sin(a-.55)),(x2-r*math.cos(a+.55),y2-r*math.sin(a+.55))]
    path=c.beginPath();path.moveTo(*pts[0]);path.lineTo(*pts[1]);path.lineTo(*pts[2]);path.close();c.setFillColor(color);c.drawPath(path,fill=1,stroke=0)
    b.SVG.append('<polygon points="'+" ".join(f"{x},{b.MH-y}" for x,y in pts)+f'" fill="{b.svgcolor(color)}"/>')
def overview(c):
    b.SVG=[]
    b.tx(c,38,b.MH-42,"BẢN ĐỒ KIẾN THỨC QUẢN LÝ V2",22,"Arial-Bold",b.NAVY)
    b.tx(c,38,b.MH-64,"Trứng, sữa • 20 tuần x 12 giờ = 240 giờ • Danh mục hiện tại và sản phẩm/quy cách mới",11.3,color=b.MUTED)
    b.tx(c,38,b.MH-83,"Trang 1/2: nền tảng → quyết định sản phẩm → quy trình và AI. Trang 2: sáu bài sản phẩm và vòng tiền.",10,color=b.MUTED)
    cw,ch=350,140;cx,cy=b.MW/2,445;rw,rh=268,154;positions=[]
    for i,n in enumerate(NODES):
        x=38 if i<4 else b.MW-38-cw;top=724-155*(i%4);y=top-ch
        b.curve(c,cx-rw/2 if i<4 else cx+rw/2,cy,x+cw if i<4 else x,y+ch/2);positions.append((n,x,y,top))
    b.box(c,cx-rw/2,cy-rh/2,rw,rh,b.NAVY,b.NAVY,12)
    lines=[(43,"QUẢN LÝ BẰNG DỮ LIỆU",14.5,True),(19,"TIỀN • HÀNG • NGƯỜI • GIÁ TRỊ",10.8,False),(-6,"Quyết định → Số → Nguồn",11.5,False),(-27,"Hành động → Đo lại → Chuẩn hóa",10.9,False),(-54,"Sản phẩm gắn với vòng tiền",10.7,False)]
    for dy,s,z,bold in lines:b.tx(c,cx,cy+dy,s,z,"Arial-Bold" if bold else "Arial",colors.white,"middle")
    for n,x,y,top in positions:
        b.box(c,x,y,cw,ch,b.SOFT);b.tx(c,x+13,top-20,n["id"]+"  "+n["title"],12.3,"Arial-Bold",b.TEAL);b.tx(c,x+13,top-36,n["weeks"],9.6,color=b.MUTED)
        for j,t in enumerate(n["topics"]):
            assert b.pdfmetrics.stringWidth("• "+t,"Arial",9.9)<cw-25,(n["id"],t)
            b.tx(c,x+13,top-53-j*12.2,"• "+t,9.9)
        b.tx(c,x+13,y+17,"Đầu ra: "+n["out"],9.7,"Arial-Bold");b.tx(c,x+13,y+5,"Nguồn: "+", ".join(n["src"]),7.9,color=b.MUTED)
    b.tx(c,38,90,"TRÌNH TỰ CHÍNH: M01 → M02 → M03 → M04 → M05 → M06 (SP01-SP06) → M07 → M08",11.3,"Arial-Bold",b.NAVY)
    b.tx(c,38,70,"Công nợ → tiền mua hàng  |  MOQ/hạn dùng → hao hụt → đóng góp  |  Nhu cầu khách → yêu cầu nhà cung cấp",10.1)
    b.tx(c,38,52,"M06 tăng từ 24h lên 72h, thêm 48h. Quy trình và AI dùng lại cùng dữ liệu; không cộng trùng giờ học nền.",9.8)
    b.tx(c,38,30,"09.11.2026 • v2.0 • Đề xuất học; ví dụ mô phỏng. Bằng chứng thị trường và thu tiền thật phải được quan sát riêng.",9,color=b.MUTED)
    svg_save("Mindmap_V2_Tong_Quan.svg","Mindmap V2 tổng quan")
def cumulative(events):
    total=D(0);out=[]
    for e in events:
        total+=D(e["cash"]);out.append((e["day"],total))
    return out
def product_page(c):
    b.SVG=[]
    b.tx(c,38,b.MH-42,"M06: SẢN PHẨM VÀ VÒNG TIỀN",22,"Arial-Bold",b.NAVY)
    b.tx(c,38,b.MH-64,"Trang 2/2 • SP01-SP06, mỗi bài 12h • Bán được, có lời và có đủ tiền là ba câu hỏi cần kiểm riêng.",11.1,color=b.MUTED)
    b.tx(c,38,b.MH-83,"Nền: dữ liệu/công nợ M02, tiền M03, kinh tế M04, tồn và nguồn lực M05. Đầu ra đưa vào workflow M07.",10,color=b.MUTED)
    cardw=(b.MW-76-40)/3;cardh=130;xs=[38,38+cardw+20,38+2*(cardw+20)];tops=[724,550]
    for row in range(2):
        for col in range(2):
            arrow(c,xs[col]+cardw+2,tops[row]-65,xs[col+1]-3,tops[row]-65)
    x1=xs[2]+cardw/2;x2=xs[0]+cardw/2
    c.setStrokeColor(b.LINE);c.setLineWidth(.8)
    c.line(x1,594,x1,573);c.line(x1,573,x2,573);arrow(c,x2,573,x2,554)
    b.SVG.append(f'<path d="M{x1},{b.MH-594} V{b.MH-573} H{x2}" fill="none" stroke="{b.svgcolor(b.LINE)}" stroke-width=".8"/>')
    for i,p in enumerate(PRODUCT):
        x=xs[i%3];top=tops[i//3];y=top-cardh
        b.box(c,x,y,cardw,cardh,b.SOFT)
        b.tx(c,x+12,top-20,p["id"]+"  "+p["title"],11.8,"Arial-Bold",b.TEAL)
        b.tx(c,x+12,top-35,"Tuần "+str(p["week"])+" • 12h",9.6,color=b.MUTED)
        for j,t in enumerate(p["topics"]):
            assert b.pdfmetrics.stringWidth("• "+t,"Arial",9.7)<cardw-24,(p["id"],t)
            b.tx(c,x+12,top-53-j*13,"• "+t,9.7)
        b.tx(c,x+12,y+20,"Đầu ra: "+p["out"],9.6,"Arial-Bold")
        b.tx(c,x+12,y+6,"Nguồn: "+", ".join(p["src"]),8,color=b.MUTED)
    b.tx(c,38,387,"VÒNG TIỀN CỦA PHƯƠNG ÁN SẢN PHẨM",12,"Arial-Bold",b.NAVY)
    labels=[("Chuẩn bị","Mẫu, thử, phí mở mới"),("Mua / nhận","Cọc, MOQ, lịch trả"),("Tồn / giao bán","Hạn dùng, hủy, phục vụ"),("Phải thu / thu tiền","Hạn trả, giảm trừ, chậm thu"),("Tái nhập / kết thúc","Vòng sau hoặc thu hồi vốn")]
    bw=(b.MW-76-4*15)/5
    for i,(title,sub) in enumerate(labels):
        x=38+i*(bw+15);y=299;b.box(c,x,y,bw,63,b.SOFT)
        b.tx(c,x+10,y+40,title,10.6,"Arial-Bold",b.TEAL);b.tx(c,x+10,y+20,sub,9.2)
        if i<4:arrow(c,x+bw+1,y+32,x+bw+14,y+32)
    b.tx(c,38,280,"Nhập vòng kế có thể xảy ra trước khi khách trả tiền vòng trước; cần thử lịch nhiều lô và nghĩa vụ chung.",10,color=b.MUTED)
    chart(c)
    b.tx(c,38,24,"Ví dụ mô phỏng, triệu VND; chưa gồm thuế, lãi vay và định phí chung. Xem giả định và bảng tính từng ngày trong roadmap.",8.9,color=b.MUTED)
    svg_save("Mindmap_V2_San_Pham_Dong_Tien.svg","M06 sản phẩm và dòng tiền")
def chart(c):
    left,bottom,w,h=75,65,580,165
    low,high=-46,16
    def xx(day):return left+day/58*w
    def yy(v):return bottom+(float(v)-low)/(high-low)*h
    b.tx(c,38,250,"Tiền tích lũy từ 0 (triệu VND)",10.7,"Arial-Bold",b.NAVY)
    for value in [-40,-20,0,15]:
        y=yy(value);c.setStrokeColor(b.LINE);c.setLineWidth(.4);c.line(left,y,left+w,y)
        b.SVG.append(f'<line x1="{left}" y1="{b.MH-y}" x2="{left+w}" y2="{b.MH-y}" stroke="{b.svgcolor(b.LINE)}" stroke-width=".4"/>')
        b.tx(c,left-9,y-3,str(value),8.6,color=b.MUTED,anchor="end")
    for day in [0,7,21,28,37,58]:b.tx(c,xx(day),bottom-16,"D"+str(day),8.5,color=b.MUTED,anchor="middle")
    for events,color,dashed in [(DATA["single_events"],b.TEAL,True),(DATA["growth_events"],b.NAVY,False)]:
        vals=cumulative(events)
        if vals[-1][0]<58:vals.append((58,vals[-1][1]))
        pts=[(xx(0),yy(0))];lastday=0;lastval=D(0)
        for day,val in vals:pts.extend([(xx(day),yy(lastval)),(xx(day),yy(val))]);lastday,lastval=day,val
        c.setStrokeColor(color);c.setLineWidth(1.7)
        if dashed:c.setDash(4,2)
        else:c.setDash()
        path=c.beginPath();path.moveTo(*pts[0])
        for x,y in pts[1:]:path.lineTo(x,y)
        c.drawPath(path);c.setDash()
        b.SVG.append('<polyline points="'+" ".join(f"{x:.2f},{b.MH-y:.2f}" for x,y in pts)+f'" fill="none" stroke="{b.svgcolor(color)}" stroke-width="1.7"'+(' stroke-dasharray="4 2"' if dashed else '')+'/>')
    b.tx(c,xx(28)+7,yy(D("-43.9"))+9,"-43,90",9.2,"Arial-Bold",b.NAVY)
    x=720
    rows=[(238,"Một lô (nét đứt)",11.5,True,b.TEAL),(219,"Kết quả sau phí thử: +5,55",10.8,False,b.INK),(201,"Vốn ứng đỉnh: 22,95",10.8,False,b.INK),(169,"Hai lô chồng chu kỳ (nét liền)",11.5,True,b.NAVY),(150,"Kết quả sau phí thử: +13,10",10.8,False,b.INK),(132,"Vốn ứng đỉnh: 43,90",10.8,False,b.INK),(100,"Có lãi vẫn cần tài trợ khoảng âm trước khi thu.",10.2,False,b.INK),(80,"Ngân quỹ 30 → thiếu 13,90 ở điểm thấp nhất.",10.2,False,b.INK),(60,"Mức dự trữ và nghĩa vụ chung được tính thêm.",9.8,False,b.MUTED)]
    for y,s,size,bold,color in rows:b.tx(c,x,y,s,size,"Arial-Bold" if bold else "Arial",color)
def mindmap():
    c=canvas.Canvas(str(ROOT/"Mindmap_Quan_Ly_V2.pdf"),pagesize=(b.MW,b.MH),pageCompression=1)
    c.setTitle("Mindmap V2 - Quản lý, sản phẩm và dòng tiền");c.setAuthor("Learning roadmap")
    overview(c);c.showPage();product_page(c);c.showPage();c.save()
def export_text(section_pages):
    md=["# Roadmap V2 - Quản lý, sản phẩm và dòng tiền\n\n09/11/2026 | 20 tuần, 240 giờ | M06: sáu bài SP01-SP06.\n\n## Mục lục\n"]
    md += [f'- [{p["title"]}](#{p["id"]})' for p in DATA["pages"]]
    md += [f'\n\n<a id="{p["id"]}"></a>\n\n# {p["title"]}\n\n{p["body"].strip()}\n' for p in DATA["pages"]]
    md += ["\n## Liên kết nguồn nhanh\n"]+[f'[{s["id"]}]: {s["url"]}' for s in DATA["sources"]]
    (ROOT/"Roadmap_Quan_Ly_V2.md").write_text("\n".join(md),encoding="utf-8")
    mm=["mindmap","  root((Quản lý, sản phẩm và dòng tiền))"]
    for n in NODES:
        mm.append(f'    {n["id"]}["{n["id"]} - {n["title"]} | {n["weeks"]}"]')
        if n["id"]=="M06":
            for q in PRODUCT:
                mm.append(f'      {q["id"]}["{q["id"]} - {q["title"]} | Tuần {q["week"]}"]')
                mm += [f'        {q["id"]}_{j}["{t}"]' for j,t in enumerate(q["topics"])]
        else:mm += [f'      {n["id"]}_{j}["{t}"]' for j,t in enumerate(n["topics"])]
    mm="\n".join(mm)+"\n";(ROOT/"Mindmap_Quan_Ly_V2.mmd").write_text(mm,encoding="utf-8")
    out=["# Mindmap V2 - Quản lý, sản phẩm và dòng tiền\n\n[PDF hai trang](Mindmap_Quan_Ly_V2.pdf) | [SVG tổng quan](Mindmap_V2_Tong_Quan.svg) | [SVG sản phẩm và tiền](Mindmap_V2_San_Pham_Dong_Tien.svg)\n",chr(96)*3+"mermaid\n"+mm+chr(96)*3+"\n","## Quan hệ nền trước\n"]
    for n in NODES:
        out.append(f'### {n["id"]} - {n["title"]}\n\n{n["weeks"]}. Nền: {", ".join(n["pre"]) or "đơn vị, tỷ lệ"}. Đầu ra: {n["out"]}. Nối procurement: {n["proc"]}.\n')
    for q in PRODUCT:out.append(f'### {q["id"]}\n\n12h, tuần {q["week"]}. Nền: {", ".join(q["pre"])}. Đầu ra: {q["out"]}. Nguồn: '+", ".join(f'[{s}]({b.SOURCES[s]["url"]})' for s in q["src"])+".\n")
    out.append("## Vòng tiền\n\nPhí chuẩn bị → mua/nhận → tồn/giao/bán → phải thu/thu tiền → tái nhập hoặc kết thúc. Lô kế có thể cần tiền trước khi lô cũ thu được. Mô hình sản phẩm phải ghép vào dự báo tiền toàn công ty, tránh tính trùng.\n\nM06 mở rộng 48h so với V1; lịch mới là 240h. Quan sát mua lại và thu tiền thật có thể kéo dài sau khung học.\n")
    (ROOT/"Mindmap_Quan_Ly_V2.md").write_text("\n".join(out),encoding="utf-8")
    with (ROOT/"Nguon_Hoc_V2.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["id","title","by","read","use","limit","url","checked_date"]);w.writeheader()
        for s in DATA["sources"]:w.writerow({**s,"checked_date":DATA["date"]})
    for name,key in [("Vi_Du_1_Lo.csv","single_events"),("Vi_Du_2_Lo.csv","growth_events")]:
        total=D(0)
        with (ROOT/name).open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.writer(f);w.writerow(["relative_day","event","incremental_cash_million_vnd","cumulative_cash_million_vnd","simulation"])
            for e in DATA[key]:
                total+=D(e["cash"]);w.writerow([e["day"],e["label"],e["cash"],str(total),"SIMULATED"])
    (BUILD/"nodes.json").write_text(json.dumps({"modules":NODES,"product_modules":PRODUCT},ensure_ascii=False,indent=2),encoding="utf-8")
    (BUILD/"section_pages.json").write_text(json.dumps(section_pages,ensure_ascii=False,indent=2),encoding="utf-8")
def verify(sp):
    r=PdfReader(ROOT/"Roadmap_Quan_Ly_V2_20_Tuan.pdf");m=PdfReader(ROOT/"Mindmap_Quan_Ly_V2.pdf")
    spills=[]
    for i,p in enumerate(DATA["pages"]):
        end=sp[DATA["pages"][i+1]["id"]]-1 if i+1<len(DATA["pages"]) else len(r.pages)
        if end>sp[p["id"]]:spills.append({"section":p["id"],"start":sp[p["id"]],"end":end})
    assert len(m.pages)==2
    assert sum(n["hours"] for n in NODES)==240 and sum(n["hours"] for n in NODES)-192==48
    assert len(PRODUCT)==6 and 6*12==NODES[5]["hours"]
    known={n["id"] for n in NODES}
    for q in PRODUCT:assert set(q["pre"])<=known;known.add(q["id"])
    text="\n".join(p.extract_text() for p in r.pages)
    assert text.count("\ufffd")==0
    for token in ["240","SP01","SP06","22,95","43,90","13,10","440"]:assert token in text,token
    for token in ["192 giờ","16 tuần x","Tuần 13-14 | 24 giờ","Tuần 15-16 | 24 giờ"]:
        assert token not in text,token
    checks={
      "single_trial_result":D("28.50")-D("20.00")-D(".95")-D("2.00")==D("5.55"),
      "single_trial_peak":-min(v for _,v in cumulative(DATA["single_events"]))==D("22.95"),
      "two_trial_result":cumulative(DATA["growth_events"])[-1][1]==D("13.10"),
      "two_trial_peak":-min(v for _,v in cumulative(DATA["growth_events"]))==D("43.90"),
      "funding_gap_from_30":D("30.00")-D("43.90")==D("-13.90"),
      "inventory_quantity":1000-950-50==0,
      "receivable_term_1":37-7==30,
      "receivable_term_2":58-28==30,
      "no_repeat_setup_charge":2*(D("28.50")-D("20")-D(".95"))-D(2)==D("13.10"),
      "hours_20_weeks":240==20*12,
      "combined_procurement_hours":240+200==440 and math.ceil(440/12)==37}
    assert all(checks.values()),checks
    refs=set(re.findall(r"\[(S\d{2})\]","\n".join(p["body"] for p in DATA["pages"])))
    assert refs<=set(b.SOURCES)
    qa={"status":"BUILT_PENDING_VISUAL_REVIEW","version":"2.0","roadmap_pages":len(r.pages),"mindmap_pages":2,"sections":len(DATA["pages"]),"section_pages":sp,"spills":spills,"modules":8,"product_modules":6,"hours":240,"hours_added":48,"sources":28,"arithmetic_checks":checks,"replacement_characters":text.count("\ufffd")}
    (BUILD/"build_checks.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding="utf-8")
    (BUILD/"roadmap-extracted.txt").write_text(text,encoding="utf-8")
    return qa
def readme(qa):
    sp=qa["section_pages"]
    txt=f"""# Roadmap V2 - Quản lý, sản phẩm và dòng tiền
09/11/2026 | Công ty trứng, sữa | 20 tuần x 12 giờ = 240 giờ.

- [Roadmap cập nhật - {qa['roadmap_pages']} trang](Roadmap_Quan_Ly_V2_20_Tuan.pdf)
- [Mindmap cập nhật - 2 trang A3 ngang](Mindmap_Quan_Ly_V2.pdf)
- [Roadmap có thể sửa](Roadmap_Quan_Ly_V2.md)
- [Mindmap có thể sửa](Mindmap_Quan_Ly_V2.md)
- [28 nguồn học chọn lọc](Nguon_Hoc_V2.csv)
- [Ví dụ một lô - CSV dữ liệu thô](Vi_Du_1_Lo.csv)
- [Ví dụ hai lô - CSV dữ liệu thô](Vi_Du_2_Lo.csv)

Phần sản phẩm bắt đầu trang {sp['m06']}; ví dụ một/hai lô ở trang {sp['product-cash-example']}/{sp['product-growth-example']}. Kế hoạch 30 ngày công nợ ở trang {sp['first30']}. Nối procurement ở trang {sp['procurement']}.

M06 tăng từ 24h lên 72h, thêm 48h; workflow chuyển sang tuần 17-18, AI sang 19-20. V1 và các thư viện procurement giữ nguyên. 240h chưa chứa trọn 200h Part A+B.

Các CSV chỉ là dữ liệu giá trị mô phỏng, không có công thức hay nút thay giả định. Dùng để nhập và tự xây phép tính khi học. Mindmap có hai SVG và một nguồn Mermaid ở thư mục này.

Thời gian quan sát mua lại/thu thật có thể kéo dài hơn thời gian học. Chưa kiểm toán dữ liệu công ty hoặc chứng minh sản phẩm khả thi. [Biên bản kiểm tra](QA_Delivery_V2.json).
"""
    (ROOT/"README.md").write_text(txt,encoding="utf-8")
if __name__=="__main__":
    sp=roadmap();mindmap();export_text(sp);qa=verify(sp);readme(qa)
    print(json.dumps({"roadmap_pages":qa["roadmap_pages"],"mindmap_pages":2,"spills":qa["spills"],"section_pages":sp},ensure_ascii=False))

