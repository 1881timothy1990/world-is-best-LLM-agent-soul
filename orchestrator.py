"""Offline skill/task planner. Does not execute instructions, code, LLMs or tools."""
import argparse, json, re, sys
from pathlib import Path
from qa_engine import ROOT, load, route
from efficient_search import search
from functools import lru_cache

@lru_cache(maxsize=4)
def _rules(stamp):
    return load("V12_ALIASES.json"),load("ROUTER_RULES.json")

def select(query, limit=12):
    if not isinstance(query,str) or not query.strip(): raise ValueError('query must be nonempty')
    if type(limit) is not int or not 1<=limit<=64: raise ValueError('limit must be 1..64')
    aliases,rules=_rules(tuple((ROOT/n).stat().st_mtime_ns for n in ('V12_ALIASES.json','ROUTER_RULES.json'))); q=query.casefold(); scored=[]
    for rule in rules:
        terms=set(rule['terms']+aliases.get(rule['id'],[])); hits=[t for t in terms if re.search(r'(?<!\w)'+re.escape(t.casefold())+r'(?!\w)',q)]
        if hits: scored.append((len(hits),max(map(len,hits)),rule['id'],rule['skills']))
    scored.sort(key=lambda t:(-t[0],-t[1],t[2])); skills=list(dict.fromkeys(s for _,_,_,ss in scored for s in ss))
    # Preserve existing rule priority; discover the rest of the catalogue when capacity remains.
    extra=search(query,limit)['matches']
    skills=list(dict.fromkeys(skills+[e['name'] for e in extra]))
    return {'skills':skills[:limit],'omitted':skills[limit:],'status':'MATCH' if skills else 'NEEDS_REVIEW'}

def plan(tasks,max_parallel=4,known=None):
    if type(max_parallel) is not int or not 1<=max_parallel<=64: raise ValueError('max_parallel must be 1..64')
    if not isinstance(tasks,list) or not tasks: raise ValueError('nonempty task list required')
    if known is None: known={e['name'] for e in load('SKILL_INDEX.json')}
    by={}
    def strings(t,k):
        xs=t.get(k,[])
        if not isinstance(xs,list) or any(not isinstance(x,str) or not x.strip() for x in xs) or len(xs)!=len(set(xs)): raise ValueError('invalid '+k)
        return set(xs)
    for t in tasks:
        if not isinstance(t,dict) or not isinstance(t.get('id'),str) or not t['id'].strip() or t['id'] in by: raise ValueError('invalid or duplicate task ID')
        if 'approved' in t and type(t['approved']) is not bool: raise ValueError('approved must be boolean')
        deps,reads,writes,skills=(strings(t,k) for k in ('depends_on','reads','writes','skills'))
        if not skills or not skills<=known: raise ValueError('missing/unknown skill for '+t['id'])
        if writes and not t.get('approved',False): raise ValueError('write scope not declared approved for '+t['id'])
        by[t['id']]=(deps,reads,writes)
    if any(not v[0]<=by.keys() for v in by.values()): raise ValueError('unknown dependency')
    # Resources are caller-provided canonical logical identifiers, not inferred filesystem paths.
    pending=set(by); done=set(); waves=[]
    while pending:
        ready=sorted(i for i in pending if by[i][0]<=done)
        if not ready: raise ValueError('dependency cycle')
        batch=[]; reads=set(); writes=set()
        for i in ready:
            _,r,w=by[i]
            if w&(reads|writes) or r&writes: continue
            batch.append(i);reads|=r;writes|=w
            if len(batch)==max_parallel: break
        waves.append(batch);pending.difference_update(batch);done.update(batch)
    return {'status':'PLANNED','waves':waves,'task_count':len(by),'max_parallel':max_parallel,'execution':'NOT RUN','scope':'exact logical resource IDs only; caller must canonicalize overlapping resources and validate real permissions'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['plan','select']);p.add_argument('input');p.add_argument('--max-parallel',type=int,default=4);p.add_argument('--limit',type=int,default=12);a=p.parse_args()
    try: out=plan(json.loads(Path(a.input).read_text(encoding='utf8')),a.max_parallel) if a.command=='plan' else select(a.input,a.limit)
    except (ValueError,OSError) as e: print(json.dumps({'status':'BLOCKED','error':str(e)}));return 1
    print(json.dumps(out,ensure_ascii=False,indent=2));return 0
if __name__=='__main__':sys.exit(main())
