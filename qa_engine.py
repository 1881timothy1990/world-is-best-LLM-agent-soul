"""Offline structural QA, deterministic routing and evidence checks. No skill execution."""
import argparse, hashlib, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def load(name, root=ROOT):
    return json.loads((root/name).read_text(encoding='utf-8'))

def validate(root=ROOT):
    errors=[]; index=load('SKILL_INDEX.json',root); manifest=load('HASH_MANIFEST.json',root)
    names=[e['name'] for e in index]; paths=[e['path'] for e in index]
    if len(names)!=len(set(names)): errors.append('Duplicate skill names')
    if len(paths)!=len(set(paths)): errors.append('Duplicate paths')
    if set(paths)!=set(manifest): errors.append('Manifest/index mismatch')
    actual={p.relative_to(root).as_posix() for p in (root/'.agents/skills').glob('*/SKILL.md')}
    if set(paths)!=actual: errors.append('Index/files mismatch')
    for e in index:
        name=e['name']; path=e['path']; f=root/path
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) or len(name)>64: errors.append('Invalid name: '+name)
        if path!=f'.agents/skills/{name}/SKILL.md' or any(x.is_symlink() for x in (f,f.parent,f.parent.parent,f.parent.parent.parent)) or not f.is_file(): errors.append('Invalid path: '+path); continue
        raw=f.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=manifest.get(path): errors.append('Hash mismatch: '+path)
        try: header=raw.decode('utf-8').split('---',2)[1]
        except (UnicodeError,IndexError): errors.append('Invalid front matter: '+path);continue
        if not re.search(r'^name:\s*'+re.escape(name)+r'\s*$',header,re.M): errors.append('Name mismatch: '+path)
        if not re.search(r'^description:\s*\S',header,re.M): errors.append('Missing description: '+path)
    if not set(load('CORE_SKILLS.json',root))<=set(names): errors.append('Unknown core skill')
    graph=load('KNOWLEDGE_GRAPH.json',root); ids=[n['id'] for n in graph['nodes']]; idset=set(ids)
    if len(ids)!=len(idset): errors.append('Duplicate graph nodes')
    if {n['id'] for n in graph['nodes'] if n['type']=='skill'}!=set(names): errors.append('Graph/index mismatch')
    if any(e['from'] not in idset or e['to'] not in idset for e in graph['edges']): errors.append('Dangling graph edge')
    if any(s not in set(names) for rule in load('ROUTER_RULES.json',root) for s in rule['skills']): errors.append('Unknown route target')
    return {'status':'FAIL' if errors else 'PASS','skills':len(index),'graph_nodes':len(ids),'graph_edges':len(graph['edges']),'errors':errors}

def route(query, rules=None):
    if rules is None: rules=load('ROUTER_RULES.json')
    q=query.casefold(); scored=[]
    for r in rules:
        hits=[t for t in r['terms'] if (re.search(r'(?<!\w)'+re.escape(t.casefold())+r'(?!\w)',q) if r['id'].startswith(('v12-','v13-','v14-')) else t.casefold() in q)]
        if hits: scored.append((len(hits),r['id'],r['skills'],hits))
    scored.sort(key=lambda x:(-x[0],x[1])); selected=list(dict.fromkeys(s for _,_,skills,_ in scored[:3] for s in skills))
    return {'skills':selected[:8],'matches':[{'rule':r,'terms':h} for _,r,_,h in scored[:3]],'status':'MATCH' if scored else 'NEEDS_REVIEW'}

def benchmark():
    results=[]
    for case in load('BENCHMARK_CASES.json'):
        r=route(case['query']); passed=set(case['required'])<=set(r['skills']) and (not case.get('unmatched') or r['status']=='NEEDS_REVIEW')
        results.append({'id':case['id'],'status':'PASS' if passed else 'FAIL','actual':r['skills']})
    return {'status':'PASS' if all(r['status']=='PASS' for r in results) else 'FAIL','passed':sum(r['status']=='PASS' for r in results),'total':len(results),'scope':'synthetic deterministic routing fixtures, not independent LLM eval','cases':results}

def evidence_check(claims):
    errors=[]
    for c in claims:
        if c.get('status') not in ('VERIFIED','INFERENCE','HYPOTHESIS','UNKNOWN'): errors.append('Invalid claim status: '+str(c.get('id')))
        if c.get('status')=='VERIFIED' and not all(c.get(k) for k in ('source','locator','checked_at','evidence')): errors.append('Missing evidence fields: '+str(c.get('id')))
    return {'status':'FAIL' if errors else 'PASS','errors':errors,'scope':'checks completeness, not truth or entailment'}

def main():
    p=argparse.ArgumentParser(); p.add_argument('command',choices=['validate','route','benchmark','evidence']);p.add_argument('input',nargs='?'); a=p.parse_args()
    if a.command in ('route','evidence') and not a.input: p.error('input required')
    r=validate() if a.command=='validate' else benchmark() if a.command=='benchmark' else route(a.input) if a.command=='route' else evidence_check(json.loads(Path(a.input).read_text(encoding='utf-8')))
    print(json.dumps(r,ensure_ascii=False,indent=2));return int(r['status']=='FAIL')
if __name__=='__main__': sys.exit(main())
