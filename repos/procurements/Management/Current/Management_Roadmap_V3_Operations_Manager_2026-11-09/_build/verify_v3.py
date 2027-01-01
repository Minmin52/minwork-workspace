from pathlib import Path
from decimal import Decimal as D
from datetime import date
import json,csv,hashlib,sys,math
ROOT=Path(__file__).resolve().parent.parent
BUILD=ROOT/"_build"
WORK=ROOT.parent
def read(name): return json.loads((BUILD/name).read_text(encoding="utf-8"))
def dump(path,obj): path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")
def file_hash(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()
def protected_paths():
    found=[]
    for name in ["Management_Roadmap_2026-11-09","Management_Roadmap_V2_Product_Cash_2026-11-09"]:
        for p in (WORK/name).rglob("*"):
            if p.is_file() and p.suffix.lower() in {".md",".mmd",".csv",".json",".pdf",".svg",".py"}: found.append(p)
    for name in ["Part_A_Learning_Library","Part_B_Learning_Library"]:
        for p in (WORK/name).rglob("*"):
            if p.is_file() and p.suffix.lower() in {".md",".csv"}: found.append(p)
    found.append(WORK/"Procurement_Roadmap_V2_Mindmap.pdf")
    return sorted(set(p for p in found if p.exists()))
def before():
    paths=protected_paths()
    d={"scope":"Selected protected review inputs: old roadmap non-raster sources/outputs; Part A/B Markdown/CSV; procurement mindmap. Not a hash audit of all native Word/Excel/archive files.",
       "files":[{"file":str(p.relative_to(WORK)).replace("\\","/"),"bytes":p.stat().st_size,"sha256":file_hash(p)} for p in paths]}
    dump(BUILD/"protected_before.json",d)
    print(json.dumps({"protected_files":len(paths),"bytes":sum(x["bytes"] for x in d["files"])}))
def after():
    b=read("protected_before.json");changes=[]
    for x in b["files"]:
        p=WORK/x["file"]
        if not p.exists() or file_hash(p)!=x["sha256"]:changes.append(x["file"])
    d={"files_checked":len(b["files"]),"changed":changes,"scope":b["scope"]}
    dump(BUILD/"protected_after.json",d)
    assert not changes,changes
    print(json.dumps(d,ensure_ascii=False))
def validate():
    f=read("validation_inputs.json");results=[]
    def check(cid,name,actual,expected,assumption):
        def equal(a,b):
            if isinstance(a,dict): return set(a)==set(b) and all(equal(a[k],b[k]) for k in a)
            if isinstance(a,list): return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
            if isinstance(a,(int,float,D)) and isinstance(b,(int,float,D)): return abs(D(str(a))-D(str(b)))<D("0.00000001")
            return a==b
        ok=equal(actual,expected)
        def serial(x):
            if isinstance(x,D): return float(x)
            if isinstance(x,dict): return {k:serial(v) for k,v in x.items()}
            if isinstance(x,list): return [serial(v) for v in x]
            return x
        results.append({"id":cid,"name":name,"pass":ok,"actual":serial(actual),"expected":serial(expected),"assumptions":assumption})
        assert ok,(cid,actual,expected)
    a=f["finance"]
    actual={"closing_cash":a["opening_cash"]-a["purchase"],"profit":a["credit_sale"]-a["cogs"],"inventory":a["purchase"]-a["cogs"],"ar":a["credit_sale"]}
    actual["assets"]=actual["closing_cash"]+actual["inventory"]+actual["ar"];actual["equity"]=a["opening_cash"]+actual["profit"]
    check("VAL01","Profit/cash/balance bridge",actual,a["expected"],"Only cash purchase and credit sale; no tax/other expenses.")
    a=f["eggs"];rev=a["sold"]*a["price"];naive=rev-a["sold"]*a["cost"]-a["sold"]*a["selling"]
    check("VAL02","Perishable batch cost conservation",{"contribution":rev-a["purchased"]*a["cost"]-a["sold"]*a["selling"],"naive":naive,"omitted_loss":a["scrap"]*a["cost"]},a["expected"],"All units sold or scrapped; no ending stock.")
    a=f["ar"]
    def ar_snapshot(cutoff,allocs):
        invs={x["id"]:D(str(x["amount"])) for x in a["invoices"] if x["post"]<=cutoff}
        for c in a["credits"]:
            if c["post"]<=cutoff:invs[c["invoice"]]-=D(str(c["amount"]))
        eligible=[x for x in allocs if x["date"]<=cutoff]
        for x in eligible:invs[x["invoice"]]-=D(str(x["amount"]))
        receipts=sum((D(str(x["amount"])) for x in a["receipts"] if x["post"]<=cutoff),D(0))
        unallocated=receipts-sum((D(str(x["amount"])) for x in eligible),D(0))
        overdue=sum((invs[x["id"]] for x in a["invoices"] if x["id"] in invs and x["due"]<cutoff and invs[x["id"]]>0),D(0))
        return {"open":sum(invs.values()),"unallocated":unallocated,"net":sum(invs.values())-unallocated,"overdue":overdue}
    t0=ar_snapshot(a["t0"],a["allocations"]);t0["days_past_due_A"]=(date.fromisoformat(a["t0"])-date.fromisoformat(a["invoices"][0]["due"])).days
    check("VAL03","AR at T0",t0,a["expected_t0"],"Receipts and credits posted in same AR control.")
    t1=ar_snapshot(a["t1"],a["allocations"])
    check("VAL04","AR at T1",t1,a["expected_t1"],"New6 less new cash2; B ages without increasing total.")
    old=a["old_receipt_allocation"];s=ar_snapshot(a["t1"],a["allocations"]+[old])
    check("VAL05","Old receipt allocation no second collection",{k:s[k] for k in ["open","unallocated","net"]},{"open":old["expected_open"],"unallocated":old["expected_unallocated"],"net":old["expected_net"]},"Allocate already-received1.5; bank cash unchanged.")
    a=f["refund"]
    check("VAL06","Refund reduces unapplied cash",a["receipt"]-a["allocated"]-a["refund"],a["expected_unallocated"],"Refund taken from unapplied overpayment with correct journal mapping.")
    a=f["asof"];valid=sum(x["amount"] for x in a["allocations"] if x["date"]<=a["cutoff"])
    check("VAL07","Future allocation excluded",{"open":a["invoice"]-valid,"unallocated":a["receipts"]-valid,"net":a["invoice"]-a["receipts"]},a["expected"],"Invoice/receipt posted by cutoff; allocation effective date governs snapshot.")
    dup=[x["id"] for x in f["ar"]["allocations"]]+[f["ar"]["allocations"][0]["id"]]
    check("VAL08","Duplicate allocation key detected",len(dup)-len(set(dup)),1,"Flag duplicates before aggregation; do not silently post again.")
    a=f["netting"];xs=a["differences"]
    check("VAL09","Net-zero trap",{"net":sum(xs),"absolute":sum(abs(x) for x in xs),"unmatched":sum(x!=0 for x in xs)},a["expected"],"Two keys; same basis/currency.")
    a=f["join"];joined=[(x,y) for x in a["lines"] for y in a["allocations"]]
    check("VAL10","Many-to-many join inflation",{"rows":len(joined),"wrong_sales":sum(x for x,y in joined),"wrong_cash":sum(y for x,y in joined),"correct_sales":sum(a["lines"]),"correct_cash":sum(a["allocations"])},a["expected"],"One invoice; aggregate child tables before joining.")
    a=f["budget"];pq=a["plan_qty"];aq=a["actual_qty"];pp=a["plan_price"];ap=a["actual_price"];pv=a["plan_vc"];av=a["actual_vc"];pf=a["plan_fixed"];af=a["actual_fixed"]
    check("VAL11","Budget profit/cost variance bridge",{"plan_profit":pq*(pp-pv)-pf,"flexed_profit":aq*(pp-pv)-pf,"actual_profit":aq*(ap-av)-af,"volume":(aq-pq)*(pp-pv),"price":aq*(ap-pp),"unit_cost":aq*(pv-av),"fixed":pf-af,"total_variance":aq*(ap-av)-af-(pq*(pp-pv)-pf),"plan_cost":pq*pv+pf,"flexed_cost":aq*pv+pf,"actual_cost":aq*av+af,"activity_cost_effect":(aq-pq)*pv,"performance_cost_effect":aq*(av-pv)+af-pf},a["expected"],"One SKU; fixed/variable valid in range; all units sold.")
    a=f["inventory"];L=a["lead_time"];R=a["review_period"];daily=a["daily_demand"];S=daily*(L+R);Q=max(0,S-a["initial"]);naive=max(0,daily*L-a["initial"])
    def shortage(q):
        onhand=a["initial"];lost=0
        for day in range(L+R):
            if day==L:onhand+=q
            filled=min(onhand,daily);onhand-=filled;lost+=daily-filled
        return lost
    check("VAL12","Periodic-review day simulation",{"protection_period":L+R,"target":S,"order":Q,"naive_order":naive,"correct_shortage":shortage(Q),"naive_shortage":shortage(naive)},a["expected"],"Deterministic demand, zero buffer, arrival before demand that day; no shelf/cash constraints.")
    a=f["capacity"];req=a["lines"]*a["minutes"]/60;avail=a["people"]*a["productive_hours"]
    check("VAL13","Capacity feasibility",{"required":req,"available":avail,"gap":max(0,req-avail)},a["expected"],"Qualified resources; productive time excludes unavailable hours.")
    a=f["product"]
    def calendar(events,opening=0):
        balance=D(str(opening));minimum=balance;rows=[]
        for x in sorted(events,key=lambda x:x["day"]):
            balance+=D(str(x["amount"]));minimum=min(minimum,balance);rows.append({**x,"cumulative":float(balance)})
        return balance,minimum,rows
    e=a["expected"];end,minc,rows=calendar(a["one"]);sales=a["sold"]*a["price"];cogs=a["sold"]*a["cost"];scrap=a["scrap"]*a["cost"];cm=sales-cogs-scrap-a["sold"]*a["sell_vc"]
    check("VAL14","One-batch accounting and cash",{"sales":sales,"cogs":cogs,"scrap_cost":scrap,"contribution":cm,"trial":cm-a["setup"],"peak_one":max(0,-minc)},{k:e[k] for k in ["sales","cogs","scrap_cost","contribution","trial","peak_one"]},"No ending stock; setup expensed once; tax/finance/shared costs excluded.")
    end2,min2,rows2=calendar(a["two"])
    check("VAL15","Two-batch funding and gap",{"peak_two":max(0,-min2),"end_two":end2,"gap_two":max(0,a["reserve"]-(D(a["budget"])+min2))},{k:e[k] for k in ["peak_two","end_two","gap_two"]},"Two batches only; dedicated30m; reserve0; setup once.")
    b=a["remaining_variant"];trial=sales-cogs-b["scrap"]*a["cost"]-a["sold"]*a["sell_vc"]-a["setup"]
    check("VAL16","Unsold inventory vs P&L/cash",{"inventory":b["ending_units"]*a["cost"],"trial":trial,"cash":end},{"inventory":b["expected_inventory"],"trial":b["expected_trial"],"cash":b["expected_cash"]},"20units remain saleable;30scrap; cash purchase unchanged; accounting treatment teaching assumption.")
    delayed=[{**x,"day":x["day"]+14 if x["amount"]>0 else x["day"]} for x in a["two"]]
    _,dmin,_=calendar(delayed)
    check("VAL17","Delay need not raise peak in fixed two-batch model",max(0,-dmin),e["delay14_two_peak"],"Both receipts+14days, same two purchase batches; trough precedes either receipt.")
    a=f["weighted"];rs=a["revenues"];cs=a["contributions"]
    check("VAL18","Weighted margin",{"weighted":sum(cs)/sum(rs),"naive_mean":sum(c/r for c,r in zip(cs,rs))/len(rs)},a["expected"],"Same cost scope and nonzero revenue; amount aggregation first.")
    a=f["repeat"]
    check("VAL19","Cohort maturity denominator",{"rate":a["repeated"]/a["eligible"],"coverage":a["eligible"]/a["total"],"incorrect_rate":a["repeated"]/a["total"]},a["expected"],"Only10of15 have full observation window;6repeat.")
    a=f["sku_cash"];alloc=[a["receipt"]*x/a["invoice"] for x in a["lines"]]
    check("VAL20","Invoice cash attribution conservation",{"allocations":alloc,"total":sum(alloc),"wrong_total":a["receipt"]*len(a["lines"])},{"allocations":a["expected_allocations"],"total":a["expected_total"],"wrong_total":a["wrong_total"]},"Agreed proportional management allocation on same tax basis; not direct bank tagging.")
    a=f["due"];tot={"unknown":0,"current":0,"overdue":0}
    for x in a["items"]:
        k="unknown" if x["due"] is None else "overdue" if x["due"]<a["cutoff"] else "current";tot[k]+=x["amount"]
    check("VAL21","Unknown and due-today handling",tot,a["expected"],"Positive open invoices; overdue starts day after due date.")
    a=f["refund"];out="REJECT_REFUND_GREATER_THAN_UNALLOCATED" if a["invalid_refund"]>a["receipt"]-a["allocated"] else "OK"
    check("VAL22","Invalid refund rejected",out,a["expected_invalid"],"Cannot refund40 from unallocated30 without other authorised correction/unapplication.")
    a=f["intraday"];end,minc,_=calendar(a["events"],a["opening"])
    check("VAL23","Weekly closing hides daily shortfall",{"week_end":end,"min_cash":minc,"funding_gap":max(0,-minc)},a["expected"],"Opening10, payment20 before receipt20 in same week.")
    report={"status":"PASS","cases":results,"passed":len(results),"failed":0,"method":"Independent event-ledger and quantity/budget/reconciliation counterexamples with literal expected values in validation_inputs.json.","limits":["All data simulated; no company records tested.","Not independent external review or learner assessment.","Tests establish stated examples/edge cases, not universal completeness."]}
    dump(BUILD/"validation_results.json",report)
    with (ROOT/"Validation_Cases_V3.csv").open("w",encoding="utf-8-sig",newline="") as q:
        w=csv.DictWriter(q,fieldnames=["id","name","pass","actual","expected","assumptions"]);w.writeheader()
        for x in results:w.writerow({**x,"actual":json.dumps(x["actual"],ensure_ascii=False),"expected":json.dumps(x["expected"],ensure_ascii=False)})
    for name,rows in [("One_Batch",rows),("Two_Batches",rows2)]:
        with (ROOT/(name+"_V3_Raw.csv")).open("w",encoding="utf-8-sig",newline="") as q:
            w=csv.DictWriter(q,fieldnames=["day","label","amount","cumulative"]);w.writeheader();w.writerows(rows)
    print(json.dumps({"validation_cases":len(results),"passed":len(results)},ensure_ascii=False))
if __name__=="__main__":
    {"before":before,"validate":validate,"after":after}[sys.argv[1]]()

