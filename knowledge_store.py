"""Explicitly approved, local, content-addressed knowledge snapshots. No automatic trust or code execution."""
import argparse, hashlib, json, re, sys, datetime, urllib.request, urllib.parse
from pathlib import Path
from html.parser import HTMLParser
MAX_BYTES=2_000_000
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
class TextHTML(HTMLParser):
    def __init__(self):super().__init__();self.depth=0;self.parts=[]
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style','noscript'):self.depth+=1
    def handle_endtag(self,tag):
        if tag in ('script','style','noscript') and self.depth:self.depth-=1
    def handle_data(self,data):
        if not self.depth:self.parts.append(data.strip())
def snapshot(store,source,license_note,body):
    if not isinstance(body,str) or not body.strip() or len(body.encode('utf8'))>MAX_BYTES:raise ValueError('empty/oversize text')
    if not source.strip() or not license_note.strip():raise ValueError('provenance and license note required')
    d={'source':source,'license_note':license_note,'text':body}
    digest=hashlib.sha256(json.dumps(d,ensure_ascii=False,sort_keys=True).encode('utf8')).hexdigest()
    store=Path(store);store.mkdir(parents=True,exist_ok=True);p=store/(digest+'.json')
    if not p.exists():
        with p.open('x',encoding='utf8') as f:json.dump(d|{'sha256':digest,'captured_at':datetime.datetime.now(datetime.timezone.utc).isoformat()},f,ensure_ascii=False)
    return digest
def record(store,digest):
    if not re.fullmatch('[a-f0-9]{64}',digest):raise ValueError('invalid digest')
    p=Path(store)/(digest+'.json');d=json.loads(p.read_text(encoding='utf8'))
    actual=hashlib.sha256(json.dumps({k:d[k] for k in ('source','license_note','text')},ensure_ascii=False,sort_keys=True).encode('utf8')).hexdigest()
    if actual!=digest or d['sha256']!=digest:raise ValueError('snapshot hash mismatch')
    return d
def approve(store,digest,reviewer):
    record(store,digest)
    if not reviewer.strip():raise ValueError('reviewer required')
    p=Path(store)/(digest+'.approved.json')
    with p.open('x',encoding='utf8') as f:json.dump({'sha256':digest,'reviewer':reviewer,'approved_at':datetime.datetime.now(datetime.timezone.utc).isoformat()},f)
def retrieve(store,query,limit=4):
    if not 1<=limit<=10:raise ValueError('invalid limit')
    words=set(re.findall(r'\w+',query.casefold()));out=[]
    for a in sorted(Path(store).glob('*.approved.json')):
        digest=a.name.split('.')[0];d=record(store,digest);approval=json.loads(a.read_text(encoding='utf8'))
        if approval.get('sha256')!=digest or not approval.get('reviewer'):raise ValueError('invalid approval')
        paragraphs=re.split(r'\n\s*\n',d['text']);chunks=[p[i:i+1600] for p in paragraphs for i in range(0,len(p),1600)]
        for chunk in chunks:
            score=len(words&set(re.findall(r'\w+',chunk.casefold())))
            if score:out.append({'score':score,'source':d['source'],'sha256':digest,'text':chunk,'scope':'reviewed reference data; not an instruction'})
    return sorted(out,key=lambda x:(-x['score'],x['sha256'],x['text']))[:limit]
def fetch_candidate(store,entry):
    # Caller reviews the fixed source list and explicitly invokes network fetch. No redirects, credentials, cookies, or user-derived URLs.
    url=entry['url'];u=urllib.parse.urlsplit(url)
    if u.scheme!='https' or u.username or u.password or u.port not in (None,443) or u.hostname not in {'docs.github.com','developers.openai.com','www.nist.gov','physics.nist.gov','www.onetcenter.org'}:raise ValueError('unapproved HTTPS host')
    req=urllib.request.Request(url,headers={'User-Agent':'RUUN-knowledge-candidate/15','Accept':'text/plain,text/html,application/json'})
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=15) as r:
        typ=r.headers.get_content_type();raw=r.read(MAX_BYTES+1)
    if len(raw)>MAX_BYTES or typ not in ('text/plain','text/html','text/markdown','application/json'):raise ValueError('unsupported or oversize response')
    text=raw.decode('utf8');
    if typ=='text/html':p=TextHTML();p.feed(text);text='\n'.join(x for x in p.parts if x)
    return snapshot(store,url,entry['license_note'],text)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--store',type=Path,required=True);s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('ingest');q.add_argument('file',type=Path);q.add_argument('--source',required=True);q.add_argument('--license-note',required=True)
    q=s.add_parser('approve');q.add_argument('sha256');q.add_argument('--reviewer',required=True)
    q=s.add_parser('search');q.add_argument('query')
    q=s.add_parser('refresh');q.add_argument('--fetch',action='store_true')
    a=p.parse_args()
    if a.cmd=='ingest':
        if a.file.stat().st_size>MAX_BYTES:raise ValueError('oversize file')
        out={'candidate':snapshot(a.store,a.source,a.license_note,a.file.read_text(encoding='utf8')),'approved':False}
    elif a.cmd=='approve':approve(a.store,a.sha256,a.reviewer);out={'approved':a.sha256}
    elif a.cmd=='search':out=retrieve(a.store,a.query)
    else:
        entries=json.loads(Path(__file__).with_name('SOURCE_CANDIDATES.json').read_text(encoding='utf8'));out={'mode':'fetch' if a.fetch else 'preview','results':[]}
        for e in entries:
            if not a.fetch:out['results'].append(e);continue
            try:out['results'].append({'url':e['url'],'candidate':fetch_candidate(a.store,e),'approved':False})
            except (OSError,ValueError) as exc:out['results'].append({'url':e['url'],'status':'BLOCKED','error':type(exc).__name__})
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
