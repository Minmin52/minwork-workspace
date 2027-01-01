"""Reproduce simulated R0 CSVs and independent Decimal control totals."""
from pathlib import Path
import csv
from decimal import Decimal as D
root=Path(__file__).resolve().parents[1]
ds=root/'06_datasets'; sol=root/'02_R0'
ds.mkdir(exist_ok=True); sol.mkdir(exist_ok=True)
def save(path,rows):
    rows=[dict(r,simulation='SIMULATED') for r in rows]
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
quotes=[dict(quote_id='Q-A',supplier='Alder Computing',quote_date='2026-11-02',valid_through='2026-11-20',quantity_purchase_units=20,purchase_uom='EACH',each_per_purchase_unit=1,price_per_purchase_unit=720,currency='USD',discount_pct_goods=5,delivery_one_time=220,fx_usd_per_currency_unit='1.00',fx_comparison_date='2026-11-02',assumed_tax_pct=10,arrival='2026-11-16',warranty_response='Provisional scope; Finance tax check'),dict(quote_id='Q-B',supplier='Beacon Systems',quote_date='2026-11-02',valid_through='2026-11-20',quantity_purchase_units=4,purchase_uom='PACK5',each_per_purchase_unit=5,price_per_purchase_unit=3150,currency='EUR',discount_pct_goods=0,delivery_one_time=100,fx_usd_per_currency_unit='1.10',fx_comparison_date='2026-11-02',assumed_tax_pct=10,arrival='2026-11-16',warranty_response='Provisional scope; Finance tax check'),dict(quote_id='Q-C',supplier='Cove Technology',quote_date='2026-11-02',valid_through='2026-11-20',quantity_purchase_units=20,purchase_uom='EACH',each_per_purchase_unit=1,price_per_purchase_unit=665,currency='USD',discount_pct_goods=0,delivery_one_time=900,fx_usd_per_currency_unit='1.00',fx_comparison_date='2026-11-02',assumed_tax_pct=10,arrival='About two weeks; unconfirmed',warranty_response='Missing')]
save(ds/'practice_quotes.csv',quotes)
save(ds/'item_master.csv',[dict(item_id='PC',description='Training computer',purchase_uom='EACH',base_uom='EACH',base_per_purchase=1),dict(item_id='KB',description='Keyboard pack',purchase_uom='PACK5',base_uom='EACH',base_per_purchase=5),dict(item_id='CLN',description='Ordinary office cleaning',purchase_uom='MONTH',base_uom='MONTH',base_per_purchase=1)])
save(ds/'supplier_master.csv',[dict(supplier_id='S01',supplier_name='Cedar Devices'),dict(supplier_id='S02',supplier_name='ClearPath Cleaning'),dict(supplier_id='S03',supplier_name='Keyline Accessories')])
save(ds/'fx_rates.csv',[dict(currency='USD',usd_per_currency_unit='1.00',comparison_date='2026-11-04',source='FX-DATA-01 teaching rate'),dict(currency='EUR',usd_per_currency_unit='1.10',comparison_date='2026-11-04',source='FX-DATA-01 teaching rate')])
raw=[]
specs=[('S01','PC',2,'EACH',700,'USD',2,20),('S02','CLN',1,'MONTH',1200,'USD',0,0),(' s01 ','PC',1,'EACH',700,'USD',2,0),('S03','KB',3,'PACK5',50,'USD',0,10),('S03','KB','2 packs','PACK5',50,'USD',0,0),('S02','CLN',1,'MONTH',1200,'USD',0,0),('S01','PC',1,'EACH','$700','USD',2,0),('S03','KB',1,'PACK5',45,'EUR',0,0),('S01','PC',1,'EACH',700,'',2,0),('S02','CLN',1,'MONTH',1200,'USD',0,0),('S03','KB',2,'PACK5',50,'USD',0,0),('S01','PC',1,'EACH',700,'USD',2,0),('S03','KB',2,'PACK',50,'USD',0,0),('S01','PC',1,'EACH',700,'USD',0,0),('S02','CLN',1,'MONTH','1,200','USD',0,0),('S01','PC',1,'EACH',700,'USD',2,0),('S03','KB',2,'PACK5',50,'USD','5%',0),('S03','KB',2,'PACK5',45,'EUR',0,0),('S 02','CLN',1,'MONTH',1200,'USD',0,0),('S01','PC',1,'EACH',700,'USD',2,0),('S02','CLN',-1,'MONTH',1200,'USD',0,0),('S03','KB',1,'PACK5',50,'USD',0,0),('S01','PC',1,'EACH',700,'USD',2,0),('S01','KB',1,'PACK5',50,'USD',0,0),('S03','KB',1,'PACK5',50,'usd',0,0),('','CLN',1,'MONTH',1200,'USD',0,0),('S01','PC',1,'EACH',700,'USD',2,0),('S03','KB',2,'UNIT',50,'USD',0,0),('S01','PC',1,'EACH','','USD',2,0)]
for i,v in enumerate(specs,1):
    supplier,item,qty,uom,price,cur,disc,delivery=v
    raw.append(dict(row_id=f'D{i:02}',transaction_id=f'T{i:03}' if i!=24 else 'T023',date='11/04/26' if i==11 else '2026-11-04',supplier_id=supplier,item_id=item,quantity=qty,purchase_uom=uom,unit_price=price,currency=cur,discount_pct=disc,delivery=delivery,source_ref=f'SR{i:02}'))
dup=raw[0].copy();dup['row_id']='D30';dup['source_ref']='SR30';raw.append(dup)
assert len(raw)==30
save(ds/'practice_transactions_raw.csv',raw)
corrections={'D03':{'supplier_id':'S01'},'D05':{'quantity':2},'D07':{'unit_price':700},'D09':{'currency':'USD'},'D11':{'date':'2026-11-04'},'D13':{'purchase_uom':'PACK5'},'D15':{'unit_price':1200},'D17':{'discount_pct':5},'D19':{'supplier_id':'S02'},'D25':{'currency':'USD'},'D26':{'supplier_id':'S02'}}
clean=[];changes=[]
for r in raw:
    c=r.copy()
    for field,value in corrections.get(r['row_id'],{}).items():
        changes.append(dict(row_id=r['row_id'],field=field,original=r[field],corrected=value,evidence=r['source_ref'],reason='Confirmed by source correction notes',author='Model answer',version='1.0'))
        c[field]=value
    status='INCLUDE';reason='Source-supported transaction'
    if r['row_id']=='D28':status='HOLD';reason='UNIT pack contents unconfirmed; no conversion authorized'
    if r['row_id']=='D29':status='HOLD';reason='Unit price missing; no source confirmation'
    if r['row_id']=='D30':status='EXCLUDE_DUPLICATE';reason='SR30 confirms re-export of D01; preserve raw record'
    c.update(status=status,disposition_reason=reason,base_quantity='',fx_usd_per_currency_unit='',net_usd='')
    if status=='INCLUDE':
        qty=D(str(c['quantity']));price=D(str(c['unit_price']));disc=D(str(c['discount_pct']));delivery=D(str(c['delivery']));fx=D('1.10') if c['currency']=='EUR' else D('1')
        c['base_quantity']=str(qty*(D(5) if c['item_id']=='KB' else D(1)))
        c['fx_usd_per_currency_unit']=str(fx)
        c['net_usd']=str(((qty*price*(D(1)-disc/D(100))+delivery)*fx).quantize(D('.01')))
    clean.append(c)
save(sol/'L04_transactions_model.csv',clean);save(sol/'L04_change_log_model.csv',changes)
total=sum(D(c['net_usd']) for c in clean if c['status']=='INCLUDE')
by_sup={s:sum(D(c['net_usd']) for c in clean if c['status']=='INCLUDE' and c['supplier_id']==s) for s in ['S01','S02','S03']}
by_item={s:sum(D(c['net_usd']) for c in clean if c['status']=='INCLUDE' and c['item_id']==s) for s in ['PC','KB','CLN']}
print('rows',len(raw),'included',sum(c['status']=='INCLUDE' for c in clean),'held',sum(c['status']=='HOLD' for c in clean),'duplicate',sum(c['status']=='EXCLUDE_DUPLICATE' for c in clean),'field_corrections',len(changes))
print('net_usd',total,'suppliers',by_sup,'items',by_item)
print('base_qty_by_item',{s:sum(D(c['base_quantity']) for c in clean if c['status']=='INCLUDE' and c['item_id']==s) for s in ['PC','KB','CLN']})
