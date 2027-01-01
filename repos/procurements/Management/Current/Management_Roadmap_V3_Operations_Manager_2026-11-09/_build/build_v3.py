from pathlib import Path
import json,csv,re,html,math
from xml.sax.saxutils import escape as xe
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,Table,TableStyle,PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4,A3,landscape
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
BUILD=ROOT/"_build"
DATA=json.loads((BUILD/"roadmap_v3_content.json").read_text(encoding="utf-8"))
SOURCES={s["id"]:s for s in DATA["sources"]}
METRICS=json.loads((ROOT/"Metric_Dictionary_V3.json").read_text(encoding="utf-8"))
TEMPLATES=json.loads((BUILD/"template_fields.json").read_text(encoding="utf-8"))
MAP=json.loads((ROOT/"Knowledge_Map_V3.json").read_text(encoding="utf-8"))
for name,filename in [("Arial","arial.ttf"),("Arial-Bold","arialbd.ttf"),("Arial-Italic","ariali.ttf")]:
    pdfmetrics.registerFont(TTFont(name,str(Path("C:/Windows/Fonts")/filename)))
pdfmetrics.registerFontFamily("Arial",normal="Arial",bold="Arial-Bold",italic="Arial-Italic",boldItalic="Arial-Bold")
NAVY=colors.HexColor("#183B4B");TEAL=colors.HexColor("#136F63");INK=colors.HexColor("#233C46")
MUTED=colors.HexColor("#51666F");LINE=colors.HexColor("#D6E1E6");SOFT=colors.HexColor("#F1F6F7")
ORANGE=colors.HexColor("#B55D22")
STYLE={
"title":ParagraphStyle("title",fontName="Arial-Bold",fontSize=20,leading=25,textColor=NAVY,spaceAfter=13),
"h2":ParagraphStyle("h2",fontName="Arial-Bold",fontSize=11.5,leading=15,textColor=TEAL,spaceBefore=9,spaceAfter=4,keepWithNext=True),
"body":ParagraphStyle("body",fontName="Arial",fontSize=10.15,leading=14.5,textColor=INK,spaceAfter=6),
"bullet":ParagraphStyle("bullet",fontName="Arial",fontSize=10.15,leading=14.5,textColor=INK,leftIndent=12,bulletIndent=1,spaceAfter=4.5),
"cell":ParagraphStyle("cell",fontName="Arial",fontSize=9.3,leading=12.7,textColor=INK),
"head":ParagraphStyle("head",fontName="Arial-Bold",fontSize=9.3,leading=12.7,textColor=NAVY),
"source":ParagraphStyle("source",fontName="Arial",fontSize=9.6,leading=13.3,textColor=INK,spaceAfter=7),
"sourceh":ParagraphStyle("sourceh",fontName="Arial-Bold",fontSize=10.4,leading=14,textColor=TEAL,spaceBefore=9,spaceAfter=4,keepWithNext=True)
}
def inline(s):
    s=html.escape(s,quote=False)
    s=re.sub(r"\[([^\]]+)\]\(([^)]+)\)",lambda m:'<link href="'+html.escape(m[2],quote=True)+'" color="#136F63">'+m[1]+'</link>',s)
    return re.sub(r"\[(S\d{2})\]",lambda m:'<link href="'+SOURCES[m[1]]["url"]+'" color="#136F63">['+m[1]+']</link>',s)
def table(lines,pid,width):
    rows=[]
    for line in lines:
        row=[v.strip() for v in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?",v) for v in row):continue
        rows.append(row)
    n=len(rows[0]);assert all(len(r)==n for r in rows),pid
    ratios={2:[.38,.62],3:[.22,.39,.39],4:[.24,.25,.25,.26]}[n]
    if pid.startswith("weeks-"):ratios=[.20,.43,.37]
    if pid.startswith("glossary"):ratios=[.43,.57]
    if pid=="procurement-map":ratios=[.26,.25,.49]
    if pid=="job-sample":ratios=[.42,.58]
    t=Table([[Paragraph(inline(v),STYLE["head" if i==0 else "cell"]) for v in r] for i,r in enumerate(rows)],colWidths=[width*x for x in ratios],repeatRows=1,hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),SOFT),("VALIGN",(0,0),(-1,-1),"TOP"),
       ("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7),
       ("TOPPADDING",(0,0),(-1,-1),6.5),("BOTTOMPADDING",(0,0),(-1,-1),6.5),
       ("LINEBELOW",(0,0),(-1,-1),.4,LINE)]))
    return t
def blocks(body,pid,width):
    src=pid.startswith("sources-");bs=STYLE["source" if src else "body"];hs=STYLE["sourceh" if src else "h2"]
    lines=body.strip().splitlines();out=[];i=0
    while i<len(lines):
        s=lines[i].strip()
        if not s:i+=1;continue
        if s.startswith("## "):out.append(Paragraph(inline(s[3:]),hs));i+=1;continue
        if s.startswith("|"):
            chunk=[]
            while i<len(lines) and lines[i].strip().startswith("|"):chunk.append(lines[i]);i+=1
            out.extend([table(chunk,pid,width),Spacer(1,7)]);continue
        if s.startswith("- "):out.append(Paragraph(inline(s[2:]),STYLE["bullet"],bulletText="•"));i+=1;continue
        if re.match(r"^\d+\.\s",s):out.append(Paragraph(inline(s),bs));i+=1;continue
        chunk=[s];i+=1
        while i<len(lines):
            s=lines[i].strip()
            if not s or s.startswith(("## ","|","- ")) or re.match(r"^\d+\.\s",s):break
            chunk.append(s);i+=1
        out.append(Paragraph(inline(" ".join(chunk)),bs))
    return out
class Doc(BaseDocTemplate):
    def __init__(self,path):
        super().__init__(str(path),pagesize=A4,leftMargin=43,rightMargin=43,topMargin=56,bottomMargin=43,
             title="Operations Manager Roadmap V3",author="Practical Management Learning",pageCompression=1)
        self.section_pages={}
        f=Frame(self.leftMargin,self.bottomMargin,self.width,self.height,id="content",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="main",frames=[f],onPage=self.footer))
    def footer(self,c,doc):
        w,h=A4;c.setFont("Arial",8);c.setFillColor(MUTED)
        c.drawString(43,h-29,"OPERATIONS MANAGER / FOOD & FMCG DISTRIBUTION")
        c.drawRightString(w-43,h-29,"10.11.2026 | v3.0")
        c.setStrokeColor(LINE);c.setLineWidth(.5);c.line(43,h-37,w-43,h-37)
        c.setFont("Arial",7.5);c.drawString(43,24,"Learning design • Ví dụ mô phỏng • Năng lực cần bằng chứng thực hành")
        c.drawRightString(w-43,24,str(doc.page))
    def afterFlowable(self,f):
        if getattr(f,"sid",None):
            self.section_pages[f.sid]=self.page;self.canv.bookmarkPage(f.sid);self.canv.addOutlineEntry(f.getPlainText(),f.sid,0,False)
def build_roadmap():
    doc=Doc(ROOT/"Roadmap_Operations_Manager_V3.pdf");story=[];heights=[]
    for i,p in enumerate(DATA["pages"]):
        if i:story.append(PageBreak())
        title=Paragraph(inline(p["title"]),STYLE["title"]);title.sid=p["id"]
        fs=[title]+blocks(p["body"],p["id"],doc.width)
        height=0
        for f in fs:
            _,h=f.wrap(doc.width,doc.height);height+=h+f.getSpaceBefore()+f.getSpaceAfter()
        heights.append({"id":p["id"],"estimated_height":round(height,1),"frame_height":round(doc.height,1)})
        story.extend(fs)
    doc.build(story)
    (BUILD/"section_pages.json").write_text(json.dumps(doc.section_pages,ensure_ascii=False,indent=2),encoding="utf-8")
    (BUILD/"height_checks.json").write_text(json.dumps(heights,indent=2),encoding="utf-8")
    return doc.section_pages

MW,MH=landscape(A3)
SVG=[];TEXT_CHECKS=[]
def col(c):return c.hexval().replace("0x","#")
def tx(c,x,y,s,size=10,font="Arial",color=INK,anchor="start",maxw=None):
    if maxw is not None:
        assert pdfmetrics.stringWidth(s,font,size)<=maxw+.1,("TEXT_WIDTH",s,size,maxw,pdfmetrics.stringWidth(s,font,size))
    assert 12<=y<=MH-12,(s,y)
    c.setFillColor(color);c.setFont(font,size)
    if anchor=="middle":c.drawCentredString(x,y,s)
    elif anchor=="end":c.drawRightString(x,y,s)
    else:c.drawString(x,y,s)
    SVG.append(f'<text x="{x:.2f}" y="{MH-y:.2f}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{700 if font=="Arial-Bold" else 400}" fill="{col(color)}" text-anchor="{anchor}">{xe(s)}</text>')
    TEXT_CHECKS.append({"text":s,"x":round(x,2),"y":round(y,2),"size":size,"max_width":maxw})
def box(c,x,y,w,h,fill=SOFT,stroke=LINE,r=8):
    assert x>=0 and y>=0 and x+w<=MW and y+h<=MH,(x,y,w,h)
    c.setFillColor(fill);c.setStrokeColor(stroke);c.setLineWidth(.65);c.roundRect(x,y,w,h,r,fill=1,stroke=1)
    SVG.append(f'<rect x="{x:.2f}" y="{MH-y-h:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{col(fill)}" stroke="{col(stroke)}" stroke-width=".65"/>')
def curve(c,x1,y1,x2,y2):
    mid=(x1+x2)/2;c.setStrokeColor(colors.HexColor("#A2BAC3"));c.setLineWidth(.8)
    p=c.beginPath();p.moveTo(x1,y1);p.curveTo(mid,y1,mid,y2,x2,y2);c.drawPath(p)
    SVG.append(f'<path d="M{x1},{MH-y1} C{mid},{MH-y1} {mid},{MH-y2} {x2},{MH-y2}" fill="none" stroke="#A2BAC3" stroke-width=".8"/>')
def header(c,title,subtitle,note):
    tx(c,36,MH-39,title,21,"Arial-Bold",NAVY,maxw=MW-72)
    tx(c,36,MH-62,subtitle,10.9,color=MUTED,maxw=MW-72)
    tx(c,36,MH-81,note,9.8,color=MUTED,maxw=MW-72)
def root_box(c,lines,cy=437):
    w=270;h=174;x=(MW-w)/2;y=cy-h/2
    box(c,x,y,w,h,NAVY,NAVY,12)
    for i,line in enumerate(lines):tx(c,MW/2,cy+58-i*22,line,12 if i<2 else 10.4,"Arial-Bold" if i<2 else "Arial",colors.white,"middle",w-20)
    return x,y,w,h
def export_svg(name,title,desc):
    text=f'<svg xmlns="http://www.w3.org/2000/svg" width="{MW:.2f}pt" height="{MH:.2f}pt" viewBox="0 0 {MW:.2f} {MH:.2f}" role="img" aria-labelledby="title desc"><title id="title">{xe(title)}</title><desc id="desc">{xe(desc)}</desc><rect width="100%" height="100%" fill="white"/>'+"\n".join(SVG)+"</svg>"
    (ROOT/name).write_text(text,encoding="utf-8")
PRODUCT=[
{"id":"SP01","title":"Existing Assortment","week":13,"module":"M06","anchor":"sp01","topics":["SKU × Channel × Customer","Contribution, Stock, AR, Service","Relevant / Avoidable Costs","Cannibalization & portfolio effect","Keep / change / investigate"],"out":"Assortment Scorecard","sources":["S05","S28"]},
{"id":"SP02","title":"Customer Need & Proposition","week":14,"module":"M06","anchor":"sp02","topics":["Jobs, Pains, Current Alternatives","SKU / Pack / Price / Channel / Terms","Measurable Specification","Desirability • Feasibility • Viability","Evidence & assumptions"],"out":"Product Opportunity Brief","sources":["S19","S20","S26"]},
{"id":"SP03","title":"Economics & Cash","week":15,"module":"M06","anchor":"sp03-economics","topics":["Net Sales, COGS, cost scope","Sold / Scrap / Ending Inventory","Cash Calendar & Peak Funding","Overlapping batches / downside","Company Cash Forecast link"],"out":"Business Case + Cash Model","sources":["S02","S03","S04","S37"]},
{"id":"SP04","title":"Feasibility & Pilot","week":16,"module":"M06","anchor":"sp04","topics":["Supplier / Quality / Acceptance","MOQ, Lead Time, shelf life, capacity","Hypothesis, Metric, Window, Threshold","Cash cap / Stop Rule / Approval","Dry-run O2C + P2P"],"out":"Approved / Proposed Pilot Plan","sources":["S13","S17","S27","S36"]},
{"id":"SP05","title":"Pilot Readout","week":17,"module":"M06","anchor":"sp05","topics":["Actual vs locked Plan","Eligible Cohort / Repeat Purchase","Sell-in vs Sell-through","AR due / Allocations / Cash","Observed • Pending • Uncertain"],"out":"Pilot Evidence Readout","sources":["S17","S27"]},
{"id":"SP06","title":"Portfolio Decision","week":18,"module":"M06","anchor":"sp06","topics":["Scale / Change / Hold / Stop","Cash + Quality + Capacity gates","Next batches & Cannibalization","Exit: Stock / PO / AR / AP tail","Owner, approval, next review"],"out":"Decision Memo + Follow-up","sources":["S25","S28"]}]
PRACTICE=[
{"id":"P01","title":"People & Delegation","module":"M07","anchor":"m07-people","topics":["Role Clarity & Goals","Outcome / Authority / Checkpoints","Skills Matrix / Training / Backup","Coaching / Feedback / Review","Evidence of independent work"],"out":"E07 Team Management Pack","sources":["S29","S31","S32"]},
{"id":"P02","title":"Cross-functional Alignment","module":"M07","anchor":"m07-stakeholders","topics":["Sales / Finance / Quality / Ops","Shared Data & Assumptions","Options / trade-offs / decision","Decision Rights / Escalation","English executive readout"],"out":"Decision + owner + due date","sources":["S29","S30"]},
{"id":"P03","title":"Controls & Exceptions","module":"M08","anchor":"m08-sop","topics":["O2C / P2P Process Map","SOP / RACI / audit trail","Prevent / Detect / Review","Reconcile: Net + Count + Absolute","Handover & exception test"],"out":"E08 Controlled Workflow","sources":["S06","S13","S30"]},
{"id":"P04","title":"Performance Review","module":"M04","anchor":"m04-budget","topics":["Budget / Flexed / Actual / Forecast","Profit / Cash / Service / Quality","Daily Huddle • WBR • MBR","Driver analysis + Action Log","Check effect, not only activity"],"out":"E04 + E08 Business Review","sources":["S33","S30"]},
{"id":"P05","title":"Improvement & Continuity","module":"M08","anchor":"m08-improve","topics":["Problem → Evidence → Root Cause","PDCA / small Change Project","Adoption / benefits / rework","Supplier Review / Risk Register","Contingency / restore / recall drill"],"out":"Tested change + response plan","sources":["S17","S18","S30","S36"]},
{"id":"P06","title":"Execution & Role Evidence","module":"M10","anchor":"m10-portfolio","topics":["90-day priorities & Business Case","Resource / Budget / Cash limits","Five cases with source & scope","Must-have vs Preferred in JD","Explain / Perform / Lead & Sustain"],"out":"E10 Manager Evidence Pack","sources":["S29","S30","S42","S43","S44"]}]
def detail_card(c,n,x,y,w,h,meta):
    box(c,x,y,w,h);top=y+h
    tx(c,x+13,top-20,n["id"]+"  "+n["title"],12,"Arial-Bold",TEAL,maxw=w-26)
    tx(c,x+13,top-36,meta,9.4,color=MUTED,maxw=w-26)
    for j,t in enumerate(n["topics"]):tx(c,x+13,top-54-j*13,"• "+t,10,maxw=w-26)
    tx(c,x+13,y+27,"Output: "+n["out"],9.8,"Arial-Bold",maxw=w-26)
    tx(c,x+13,y+11,"Sources: "+", ".join(n["sources"]),8.2,color=MUTED,maxw=w-26)
def build_mindmap(sp):
    global SVG
    c=canvas.Canvas(str(ROOT/"Mindmap_Operations_Manager_V3.pdf"),pagesize=(MW,MH),pageCompression=1)
    c.setTitle("Operations Manager Knowledge Mindmap V3");c.setAuthor("Practical Management Learning")
    SVG=[]
    header(c,"OPERATIONS MANAGER | KNOWLEDGE MAP V3","Vietnam • Agricultural food / FMCG distribution • Target context: 50-200 staff, 50-300bn VND revenue","28 weeks × 12h = 336h. Professional terms in English; explanations, sources and gates in the Roadmap.")
    cw,ch=350,110;cx=MW/2;cy=435;positions=[]
    for i,m in enumerate(DATA["modules"]):
        x=36 if i<5 else MW-36-cw;top=721-(i%5)*123;y=top-ch
        curve(c,cx-135 if i<5 else cx+135,cy,x+cw if i<5 else x,y+ch/2);positions.append((m,x,y,top))
    root_box(c,["OPERATIONS MANAGER","DECISIONS WITH EVIDENCE","Data • Cash • Stock • People","Read → Diagnose → Decide","Delegate → Review → Improve","Start: comparable AR baseline"],cy)
    for m,x,y,top in positions:
        box(c,x,y,cw,ch)
        tx(c,x+12,top-18,m["id"]+"  "+m["short"],11.4,"Arial-Bold",TEAL,maxw=cw-24)
        w1,w2=m["weeks"];week=str(w1) if w1==w2 else f"{w1}-{w2}"
        tx(c,x+12,top-32,f"Weeks {week} • {m['hours']}h",9.2,color=MUTED)
        for j,t in enumerate(m["topics"]):tx(c,x+12,top-47-j*11.5,"• "+t,9.5,maxw=cw-24)
        tx(c,x+12,y+15,"Output: "+m["out"],9.1,"Arial-Bold",maxw=cw-24)
        tx(c,x+12,y+4,"Sources: "+", ".join(m["sources"]),7.9,color=MUTED,maxw=cw-24)
    tx(c,36,90,"CROSS-LINKS:  M02 → M03 → M04/M05 → M06  |  M07 → M08 → M09  |  M10 → next plan & review",10.1,"Arial-Bold",NAVY,maxw=MW-72)
    tx(c,36,70,"Procurement: Need → Specification → Sourcing / PO → Receipt / Lot → Sale / AR → Cash → Next Batch",10.2,maxw=MW-72)
    tx(c,36,50,"Habits for People, Quality, Controls and AI verification start in Week 1; module weeks mark deeper practice.",9.6,maxw=MW-72)
    tx(c,36,29,"10.11.2026 • Learning design, not a qualification or hiring guarantee. Optional BI/SQL depends on the actual role.",9,color=MUTED,maxw=MW-72)
    export_svg("Mindmap_V3_Core.svg","Operations Manager V3: core knowledge","Ten modules and dependencies; total336hours; linked procurement, product, cash and management practice.")
    c.showPage();SVG=[]
    header(c,"PRODUCT & CATEGORY MANAGEMENT | CASH THROUGH THE CYCLE","M06 • Weeks 13-18 • SP01-SP06 × 12h = 72h, already included in 336h","Existing assortment + new SKU / Pack Size. Every decision checks demand, economics, cash, quality and capacity.")
    positions=[];cw,ch=350,168;cy=435
    for i,n in enumerate(PRODUCT):
        x=36 if i<3 else MW-36-cw;top=720-(i%3)*198;y=top-ch
        curve(c,MW/2-135 if i<3 else MW/2+135,cy,x+cw if i<3 else x,y+ch/2);positions.append((n,x,y))
    root_box(c,["PRODUCT → CASH","→ NEXT BATCH","Desirability • Feasibility","Viability • Funding","Cohort & collection maturity","Evidence → decision → review"],cy)
    for n,x,y in positions:
        detail_card(c,n,x,y,cw,ch,f"Week {n['week']} • 12h • Roadmap: {n['anchor']}")
    tx(c,36,99,"CASH MODEL: Setup / Supplier → Inventory → Delivery / Sale → AR → Receipt → overlapping next batches",10.3,"Arial-Bold",NAVY,maxw=MW-72)
    tx(c,36,78,"Simulated example: one-batch Peak Funding 22.95m VND; two batches 43.90m; budget30m/reserve0 → gap13.90m.",10,maxw=MW-72)
    tx(c,36,57,"Trial Result is not Company Net Profit. Include ending stock, tax, finance, shared obligations and cash constraints as applicable.",9.5,maxw=MW-72)
    tx(c,36,33,"10.11.2026 • Pilot time may extend beyond study weeks; Hold is valid when collection / repeat evidence is still pending.",9,color=MUTED,maxw=MW-72)
    export_svg("Mindmap_V3_Product_Cash.svg","Product and Cash V3","Six product steps,outputs,source IDs and cashcycle; one and two batch financing limits.")
    c.showPage();SVG=[]
    header(c,"MANAGER PRACTICE | PEOPLE, CONTROL & EXECUTION","Expanded branches of M04 / M07 / M08 / M10 • no additional hours beyond 336h","Professional scope: deliver through others, coordinate functions, control risks and explain outcomes with evidence.")
    positions=[]
    for i,n in enumerate(PRACTICE):
        x=36 if i<3 else MW-36-cw;top=720-(i%3)*198;y=top-ch
        curve(c,MW/2-135 if i<3 else MW/2+135,cy,x+cw if i<3 else x,y+ch/2);positions.append((n,x,y))
    root_box(c,["LEAD → MEASURE","→ IMPROVE","Goals + resources + authority","Action + evidence + follow-up","SOP / Data ready → M09 AI","Portfolio → specific JD fit"],cy)
    for n,x,y in positions:
        detail_card(c,n,x,y,cw,ch,n["module"]+" • Roadmap: "+n["anchor"])
    tx(c,36,99,"ROLE EVIDENCE: self-report → demonstrated work → handover / repeated results; do not convert study hours into experience.",10,"Arial-Bold",NAVY,maxw=MW-72)
    tx(c,36,78,"JD Match: scope, industry, team/P&L, education, English, systems and results. No universal manager-ready percentage.",10,maxw=MW-72)
    tx(c,36,57,"Procurement depth: selection/handover differs from Negotiation, Contract Management and post-award Supplier Management.",9.6,maxw=MW-72)
    tx(c,36,33,"10.11.2026 • Sources and old/closed job-post status are documented in Roadmap and source register.",9,color=MUTED,maxw=MW-72)
    export_svg("Mindmap_V3_Manager_Practice.svg","Manager Practice V3","People, crossfunctional management,controls,performance,change and portfolio; rolefit evidence limitations.")
    c.showPage();c.save()
    (BUILD/"mindmap_text_checks.json").write_text(json.dumps(TEXT_CHECKS,ensure_ascii=False,indent=2),encoding="utf-8")
    (BUILD/"mindmap_nodes.json").write_text(json.dumps({"core":DATA["modules"],"product":PRODUCT,"practice":PRACTICE},ensure_ascii=False,indent=2),encoding="utf-8")
def write_csv(name,rows):
    assert rows,name
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with (ROOT/name).open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()})
def exports(sp):
    md=["# Operations Manager Roadmap V3\n\nVersion 3.0 | 10 Nov 2026 | Research 09-10 Nov 2026 | 28 weeks, 336h.\n\nEnglish professional terms, Vietnamese explanations. Simulated examples are labelled.\n\n## Contents\n"]
    md += [f"- [{p['title']}](#{p['id']}) — PDF page {sp[p['id']]}" for p in DATA["pages"]]
    md += [f"\n\n<a id=\"{p['id']}\"></a>\n\n# {p['title']}\n\n{p['body']}\n" for p in DATA["pages"]]
    md += ["\n## Source links\n"]+[f"[{s['id']}]: {s['url']}" for s in DATA["sources"]]
    (ROOT/"Roadmap_Operations_Manager_V3.md").write_text("\n".join(md),encoding="utf-8")
    mm=["mindmap","  root((Operations Manager V3))"]
    for m in DATA["modules"]:
        mm += [f"    {m['id']}[\"{m['id']} {m['short']} — {m['hours']}h\"]"]
        mm += [f"      {m['id']}_{i}[\"{t}\"]" for i,t in enumerate(m["topics"])]
        if m["id"]=="M06":
            for n in PRODUCT:
                mm += [f"      {n['id']}[\"{n['id']} {n['title']} — 12h\"]"]+[f"        {n['id']}_{i}[\"{t}\"]" for i,t in enumerate(n["topics"])]
    mermaid="\n".join(mm)+"\n";(ROOT/"Mindmap_Operations_Manager_V3.mmd").write_text(mermaid,encoding="utf-8")
    out=["# Operations Manager Mindmap V3\n\n10 Nov 2026 | 336h / 28 weeks; M06 72h is included.\n",
         "Three PDF/SVG views: Core Knowledge, Product & Cash, Manager Practice. The last view expands existing modules and adds no hours.\n",
         "## Editable Mermaid\n\n"+chr(96)*3+"mermaid\n"+mermaid+chr(96)*3,
         "## Dependencies, decisions and outputs\n"]
    for m in MAP["modules"]:
        out += [f"### {m['id']} — {m['title']}\n\nWeeks {m['weeks'][0]}-{m['weeks'][1]}; {m['hours']}h. Prerequisites: {', '.join(m['pre']) or 'basic units/ratios; diagnostic in M01'}. Decision: {m['decisions']}. Output: {m['out']}. Downstream: {', '.join(m['downstream']) or 'next90-day plan and JD evidence'}. Procurement: {m['proc']}. Sources: {', '.join('['+s+']('+SOURCES[s]['url']+')' for s in m['sources'])}.\n"]
    out += ["## Cross-links\n\nM02→M03: AR becomes collection timing. M03→M05/M06: cash constrains purchases/scale. M05→M04/M06: spoilage/service/capacity changes economics. M07→M08: ownership/authority enables workflow. M08→M09: controlled data/process precedes automation. M10→M03/M04/M05:90-day priorities must fit cash/budget/capacity.\n",
       "## Evidence limit\n\nLearning design and authored examples have been checked. Self-reported experience is not verified competence. Read the Roadmap for source/job-post dates, scope and assessment limits."]
    (ROOT/"Mindmap_Operations_Manager_V3.md").write_text("\n".join(out),encoding="utf-8")
    write_csv("V2_Audit_Register.csv",DATA["audit"]);write_csv("Role_Requirements_V3.csv",DATA["jobs"]);write_csv("Manager_Readiness_Matrix_V3.csv",DATA["requirements"])
    write_csv("Metric_Dictionary_V3.csv",METRICS);write_csv("Template_Fields_V3.csv",TEMPLATES)
    write_csv("Selected_Sources_V3.csv",[{**s,"checked_window":"2026-11-09 to 2026-11-10"} for s in DATA["sources"]])
    (ROOT/"Source_Access_Notes_V3.json").write_text(json.dumps({"research_window":"09-10Nov2026","v2_sources_revisited":28,"total_sources":44,"new_learning_sources":10,"full_job_descriptions_read":["S42","S43","S44"],"team_pages_not_JDs":["S39","S40"],"indexed_extract_only":["S41"],"gated_detail_not_claimed_read":["S31"],"excluded_from_core_evidence":["Blocked Codex PDF direct links; FAO accessible GHP page used instead","ASCM SCOR page/PDF with access limitations; not used to substantiate core claims","Unrelated/future-looking/expired job snippets not used as current vacancy listings"],"target_company_sample_limit":"No employer in reference sample verified simultaneously at50-200staff and50-300bVND revenue; no prevalence or hiring-probability estimate.","sources":[{"id":s["id"],"url":s["url"],"access":s["verification"],"limit":s["limit"]} for s in DATA["sources"]]},ensure_ascii=False,indent=2),encoding="utf-8")
def verify(sp):
    road=PdfReader(ROOT/"Roadmap_Operations_Manager_V3.pdf");mind=PdfReader(ROOT/"Mindmap_Operations_Manager_V3.pdf")
    assert len(sp)==len(DATA["pages"])
    spills=[]
    for i,p in enumerate(DATA["pages"]):
        end=sp[DATA["pages"][i+1]["id"]]-1 if i+1<len(DATA["pages"]) else len(road.pages)
        if end>sp[p["id"]]:spills.append({"id":p["id"],"start":sp[p["id"]],"end":end})
    assert not spills,spills
    assert len(road.pages)==len(DATA["pages"])
    assert len(mind.pages)==3
    mods=DATA["modules"];assert sum(m["hours"] for m in mods)==336
    assert sum(m["hours"] for m in mods)==28*12 and 336-240==96 and 336+200==536 and math.ceil(536/12)==45
    weeks=[w for m in mods for w in range(m["weeks"][0],m["weeks"][1]+1)]
    assert weeks==list(range(1,29))
    for i,m in enumerate(mods):
        assert m["hours"]==(m["weeks"][1]-m["weeks"][0]+1)*12
        assert set(m["pre"])<=set(x["id"] for x in mods[:i])
        assert any(p.get("module")==m["id"] for p in DATA["pages"])
        assert set(m["sources"])<=set(SOURCES)
    refs=set(re.findall(r"\[(S\d{2})\]","\n".join(p["body"] for p in DATA["pages"])))
    assert refs<=set(SOURCES),refs-set(SOURCES)
    assert len(DATA["audit"])==42 and set(a["v2_page"] for a in DATA["audit"])==set(range(1,43))
    assert len(DATA["jobs"])==6 and len(DATA["requirements"])==11
    assert set(n["id"] for n in PRODUCT)=={"SP01","SP02","SP03","SP04","SP05","SP06"}
    local=[]
    for target in re.findall(r"\]\((\.\./[^)]+)\)","\n".join(p["body"] for p in DATA["pages"])):
        exists=(ROOT/target).resolve().exists();local.append({"target":target,"exists":exists});assert exists,target
    txt="\n".join(p.extract_text() for p in road.pages);mt="\n".join(p.extract_text() for p in mind.pages)
    assert "\ufffd" not in txt+mt
    assert all(m["id"] in mt for m in mods) and all(n["id"] in mt for n in PRODUCT)
    assert all("Selected Sources" in road.pages[sp[p["id"]]-1].extract_text() for p in DATA["pages"] if p["id"].startswith("sources-"))
    (BUILD/"roadmap_extracted.txt").write_text(txt,encoding="utf-8")
    report={"status":"BUILD_CHECKS_PASS","roadmap_pages":len(road.pages),"mindmap_pages":len(mind.pages),"sections":len(sp),"section_pages":sp,"spills":spills,"core_hours":336,"weeks":28,"sources":44,"v2_sections_audited":42,"role_sources":6,"read_job_descriptions":3,"requirement_areas":11,"metric_rows":len(METRICS),"field_blueprints":len(TEMPLATES),"local_links":local,"unicode_replacement_characters":0,"visual_review":"PENDING_RENDER_AND_INSPECTION","limits":["Document verification only, not company financial/food-safety audit.","Author/tool validation, no independent external reviewer claimed.","No learner competence, employer approval or hiring outcome observed.","No Excel formula workbook/live automation/ERP deployment created.","Mounted-drive readback only; remote GoogleDrive sync and MicrosoftOfficeDesktop not observed."]}
    (BUILD/"build_checks.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({k:report[k] for k in ["status","roadmap_pages","mindmap_pages","core_hours","sources","v2_sections_audited"]},ensure_ascii=False))
if __name__=="__main__":
    sp=build_roadmap();build_mindmap(sp);exports(sp);verify(sp)

