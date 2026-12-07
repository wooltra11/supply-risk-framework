#!/usr/bin/env python3
"""Local cached-value importer; only explicit reviewed layouts, no macro execution."""
import argparse,datetime as dt,json,math,posixpath,re,zipfile,xml.etree.ElementTree as ET
NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main'; R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'; q=lambda x:f'{{{NS}}}{x}'
# Public interchange layout, intentionally independent of operational spreadsheet columns.
FIELDS=['plantDemand','production','shipment','plantAdj','demand','receipt','warehouseAdj']
PROFILES={'US':{'plant':True},'MX':{'plant':True,'warehouse':True},'IMPORT':{'warehouse':True}}
HEADERS=['date','mode','plant_balance','warehouse_balance','plantDemand','production','shipment','plantAdj','demand','receipt','warehouseAdj']
COLS=dict(zip(HEADERS,'ABCDEFGHIJK'))
def checked_zip(path):
 z=zipfile.ZipFile(path)
 if len(z.infolist())>10000 or sum(i.file_size for i in z.infolist())>200*1024*1024 or any(i.file_size>64*1024*1024 for i in z.infolist()):
  z.close();raise ValueError('Workbook exceeds expanded size limits')
 return z
def get_rows(path,sheet):
 with checked_zip(path) as z:
  w=ET.fromstring(z.read('xl/workbook.xml')); props=w.find(q('workbookPr'))
  if props is not None and props.get('date1904') in ('1','true'):raise ValueError('1904 date system unsupported')
  rel={x.get('Id'):x.get('Target') for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}; sheets={x.get('name'):x.get(f'{{{R}}}id') for x in w.iter(q('sheet'))}
  if sheet not in sheets:raise ValueError('Sheet not found: '+sheet)
  target=rel[sheets[sheet]]; target=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join('xl',target))
  strings=[]
  if 'xl/sharedStrings.xml' in z.namelist():strings=[''.join(t.text or '' for t in x.iter(q('t'))) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
  with z.open(target) as f:
   for _,row in ET.iterparse(f,events=('end',)):
    if row.tag!=q('row'):continue
    data={}
    for c in row.findall(q('c')):
     col=re.sub(r'\d+$','',c.get('r'));v=c.find(q('v'));form=c.find(q('f')); val=v.text if v is not None else None
     if c.get('t')=='s' and val is not None:val=strings[int(val)]
     elif c.get('t')=='inlineStr':val=''.join(t.text or '' for t in c.iter(q('t')))
     elif c.get('t')=='e':val='ERROR:'+str(val)
     elif form is not None and val is None:val='ERROR:uncached formula'
     if val is not None:data[col]=val
    yield int(row.get('r')),data
    row.clear()
def number(r,col,blank=True):
 v=r.get(col)
 if v is None and blank:return 0
 try:n=float(v)
 except (TypeError,ValueError):raise ValueError(f'Non-numeric or missing value in column {col}')
 if not math.isfinite(n):raise ValueError('Non-finite value')
 return n
def day(v):
 try:return dt.date.fromisoformat(v)
 except (TypeError,ValueError):
  n=float(v)
  if not math.isfinite(n) or not n.is_integer() or n<61:raise ValueError('Invalid date')
  return dt.date(1899,12,30)+dt.timedelta(days=int(n))
def header(r,labels):return all(r.get(chr(65+i),'').strip()==h for i,h in enumerate(labels))
def convert(path,sheet,mode,start,days):
 if not 1<=days<=366:raise ValueError('Days must be 1–366')
 p=PROFILES[mode];first=dt.date.fromisoformat(start);selected={};headers=False
 for i,r in get_rows(path,sheet):
  if i==1:
   if not header(r,HEADERS):raise ValueError('Use public daily template headers')
   headers=True;continue
  if not r.get('A'):continue
  d=day(r['A']);offset=(d-first).days
  if -1<=offset<days:
   if offset in selected:raise ValueError('Duplicate date')
   if r.get('B')!=mode:raise ValueError('Mode mismatch')
   selected[offset]=(i,r)
 if not headers or any(d not in selected for d in range(-1,days)):raise ValueError('Missing date or layout header')
 opening=selected[-1][1];output={'mode':mode,'openingPlant':number(opening,'C',False) if 'plant'in p else None,'openingWarehouse':number(opening,'D',False) if 'warehouse'in p else None,'rows':[]};checks=[]
 for d in range(days):
  i,r=selected[d];row={'date':(first+dt.timedelta(days=d)).isoformat()}
  for k in FIELDS:row[k]=number(r,COLS[k],False)
  if any(row[k]<0 for k in ['plantDemand','production','shipment','demand','receipt']):raise ValueError(f'Unexpected sign at row {i}')
  if mode=='US' and any(row[k] for k in ['shipment','demand','receipt','warehouseAdj']) or mode=='IMPORT' and any(row[k] for k in ['plantDemand','production','shipment','plantAdj']):raise ValueError('Nonzero inactive flow')
  output['rows'].append(row);checks.append({'row':i,'plant':number(r,'C',False) if 'plant'in p else None,'warehouse':number(r,'D',False) if 'warehouse'in p else None})
 return output,checks
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('workbook');a.add_argument('--sheet',required=True);a.add_argument('--mode',choices=PROFILES,required=True);a.add_argument('--start',required=True);a.add_argument('--days',type=int,default=84);a.add_argument('--out',required=True);x=a.parse_args(); data,checks=convert(x.workbook,x.sheet,x.mode,x.start,x.days); data['reference']=checks
 with open(x.out,'w',encoding='utf8') as f:json.dump(data,f,indent=2)
 print(f'Exported {len(checks)} days. Contains confidential source values; keep local.')
