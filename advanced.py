"""Public standardized daily, receipt and forecast workbook interchange."""
from import_workbook import *
from collections import defaultdict

def sheets(path):
 with checked_zip(path) as z:
  return [x.get('name') for x in ET.fromstring(z.read('xl/workbook.xml')).iter(q('sheet')) if x.get('state','visible')=='visible']
def discover(path):
 result=[]
 for sheet in sheets(path):
  g=get_rows(path,sheet)
  try:
   h=next(g,(0,{}))[1];r=next(g,(0,{}))[1]
   if header(h,HEADERS) and r.get('B') in PROFILES:result.append({'sheet':sheet,'mode':r['B']})
  finally:g.close()
 return result

def receipt_events(path,sheet,mode,start,end):
 if mode=='US':return None
 name=sheet+'_Receipts'
 if name not in sheets(path):return None
 lo,hi=dt.date.fromisoformat(start),dt.date.fromisoformat(end);out=[];seen=set()
 for i,r in get_rows(path,name):
  if i==1:
   if not header(r,['id','eta','qty','actual','reference']):raise ValueError('Receipt template header mismatch')
   continue
  if not r.get('A'):continue
  ident=r['A'];d=day(r['B']);n=number(r,'C',False)
  if ident in seen or n<0:raise ValueError('Duplicate receipt or negative quantity')
  seen.add(ident)
  if lo<=d<=hi:out.append({'id':ident,'date':d.isoformat(),'qty':n,'actual':day(r['D']).isoformat() if r.get('D') else None,'reference':r.get('E','')})
 return out

def convert_advanced(path,sheet,mode,start,days):
 data,ref=convert(path,sheet,mode,start,days);data['reference']=ref
 try:events=receipt_events(path,sheet,mode,start,data['rows'][-1]['date'])
 except (ValueError,KeyError) as e:events=None;data['receiptWarning']=str(e)
 if events is not None:
  totals=defaultdict(float)
  for e in events:totals[e['date']]+=e['qty']
  data['receiptEvents']=events;data['receiptCheck']={'checked':days,'matched':sum(abs(totals[r['date']]-r['receipt'])<1e-7 for r in data['rows'])}
 return data

def forecast(path,sheet,first,last):
 lo,hi=dt.date.fromisoformat(first),dt.date.fromisoformat(last);out=[];seen=set()
 for i,r in get_rows(path,sheet):
  if i==1:
   if not header(r,['item','week','qty']):raise ValueError('Forecast template header mismatch')
   continue
  if not r.get('A'):continue
  item=r['A'];d=day(r['B']);n=number(r,'C',False)
  if d.weekday()!=0 or n<0 or (item,d) in seen:raise ValueError('Invalid or duplicate forecast')
  seen.add((item,d))
  if lo<=d<=hi:out.append({'item':item,'week':d.isoformat(),'qty':n})
 if not out:raise ValueError('No forecast rows for selected weeks')
 return out
