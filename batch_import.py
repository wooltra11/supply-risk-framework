"""Import explicit reviewed layouts across workbooks. Outputs stay local."""
import argparse,json,sys
from pathlib import Path
from import_workbook import convert,PROFILES

def batch(manifest):
 items=[]; errors=[]; seen=set()
 for spec in manifest['items']:
  ident=spec['id']
  if not isinstance(ident,str) or not ident.strip() or ident in seen: raise ValueError('Missing or duplicate ID')
  seen.add(ident)
  try:
   data,ref=convert(spec['workbook'],spec['sheet'],spec['mode'],spec['start'],spec.get('days',84));data['reference']=ref;items.append({'id':ident,'input':data})
  except Exception as e:errors.append({'id':ident,'error':str(e)})
 return {'schema':'portfolio-v1','items':items,'errors':errors}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('--out',required=True);a=p.parse_args();m=json.loads(Path(a.manifest).read_text(encoding='utf-8-sig'));b=batch(m);Path(a.out).write_text(json.dumps(b,indent=2),encoding='utf8');print(f"Imported {len(b['items'])}; rejected {len(b['errors'])}. Keep output private.");sys.exit(1 if b['errors'] else 0)
