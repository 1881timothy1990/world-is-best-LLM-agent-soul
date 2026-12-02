"""Import normalized CSV records from user-provided, licensed classifications; no network or skill execution."""
import argparse,csv,hashlib,json,sys
from pathlib import Path
from urllib.parse import urlparse
AXES={'ISCED-F':'education','CIP':'education','ISCO-08':'occupation','ESCO':'competency','O*NET':'occupation','ISIC':'industry'}

def ingest(path,system,version,source,license_text):
    if system not in AXES or not all(isinstance(s,str) and s.strip() for s in (version,source,license_text)): raise ValueError('classification, version, source and license required')
    u=urlparse(source)
    if u.scheme!='https' or not u.netloc:raise ValueError('HTTPS provenance URL required')
    path=Path(path); raw=path.read_bytes(); rows=[];seen=set()
    with path.open('r',encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or not {'code','title'}<=set(reader.fieldnames):raise ValueError('CSV requires code,title columns')
        for line,r in enumerate(reader,2):
            code=(r.get('code') or '').strip();title=(r.get('title') or '').strip(); parent=(r.get('parent') or '').strip()
            if not code or not title or code in seen or code==parent:raise ValueError(f'row {line}: missing/duplicate/self-parent code')
            if len(code)>256 or len(title)>2000:raise ValueError(f'row {line}: field too long')
            seen.add(code);rows.append({'code':code,'title':title,'parent':parent or None})
    if not rows:raise ValueError('empty classification')
    parents={r['code']:r['parent'] for r in rows}
    for code,parent in parents.items():
        visited={code}
        while parent is not None:
            if parent not in parents:raise ValueError('unknown parent: '+parent)
            if parent in visited:raise ValueError('parent cycle: '+code)
            visited.add(parent);parent=parents[parent]
    return {'system':system,'axis':AXES[system],'version':version,'source':source,'license_declared':license_text,'input_sha256':hashlib.sha256(raw).hexdigest(),'count':len(rows),'records':rows,'scope':'normalized user-provided data; authenticity, license and coverage require independent review; no instructions executed'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('csv',type=Path);p.add_argument('--system',choices=AXES,required=True);p.add_argument('--version',required=True);p.add_argument('--source',required=True);p.add_argument('--license',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    try:
        result=ingest(a.csv,a.system,a.version,a.source,a.license)
        with a.output.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
    except (ValueError,OSError) as e:p.exit(1,str(e)+'\n')
    print(f"Imported {result['count']} records; source authenticity and license NOT VERIFIED.")
if __name__=='__main__':main()
