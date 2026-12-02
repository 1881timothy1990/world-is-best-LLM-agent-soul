"""Bounded, deterministic catalogue discovery and context packing. No network or model calls."""
import argparse, hashlib, json, math, re, unicodedata
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from qa_engine import ROOT, load, skill_file
STOP=set('ruun skill skills v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 and or the a an for of in to with ve ile bir için icin bu da de olan yap yapma nasıl nasil hakkında hakkinda'.split())
# Specific cross-language concepts; do not translate ambiguous one-letter languages.
ALIASES={'arkeoloji':'archaeology','aktüerya':'actuarial','hidroloji':'hydrology','tipografi':'typography','veterinerlik':'veterinary','müzikoloji':'musicology','muhasebe':'accounting','kuantum':'quantum','tersine mühendislik':'reverse engineering','işletim sistemi':'operating system','yapay zeka':'artificial intelligence','ağ':'network','veritabanı':'database','gıda':'food','güvenlik':'security','hata ayıklama':'debugging','machine learning':'ml foundations','makine öğrenmesi':'ml foundations','deep learning':'ml foundations','retrieval augmented generation':'rag','bilgi getirme':'retrieval','large language model':'llm'}
def normalize(s):
    s=s.casefold().replace('ı','i')
    return ''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
def tokens(s):
    return {w for w in re.findall(r'c\+\+|c#|\.net|[a-z0-9]+',normalize(s)) if w not in STOP and len(w)>1}
def expand(q):
    q=normalize(q)
    for a,b in ALIASES.items():
        a=normalize(a)
        if re.search(r'(?<!\w)'+re.escape(a)+r'(?!\w)',q): q+=' '+b
    return q

def stamp(root):
    # Invalidate cached metadata when ordinary file changes occur. QA separately checks integrity.
    return tuple((p.stat().st_mtime_ns,p.stat().st_size) for p in [root/'SKILL_INDEX.json',root/'HASH_MANIFEST.json',root/'CORE_SKILLS.json'])
@lru_cache(maxsize=4)
def _catalog(root,revision):
    rows=load('SKILL_INDEX.json',root); manifest=load('HASH_MANIFEST.json',root);core=set(load('CORE_SKILLS.json',root)); postings=defaultdict(dict)
    for e in rows:
        n=e['name']; title=e['title']; fields=[(tokens(n),3),(tokens(title),5),(tokens(e['category']),1)]
        for words,weight in fields:
            for w in words:postings[w][n]=postings[w].get(n,0)+weight
    return {e['name']:e for e in rows},dict(postings),manifest,core

def catalog(root=ROOT):
    root=Path(root).resolve();return _catalog(root,stamp(root))

def search(query,limit=8,root=ROOT):
    if not isinstance(query,str) or not query.strip() or len(query)>8000:raise ValueError('invalid query')
    if type(limit) is not int or not 1<=limit<=64:raise ValueError('invalid limit')
    rows,postings,_,_=catalog(root); q=expand(query); words=tokens(q); scores=defaultdict(float); matched=defaultdict(set)
    for w in words:
        hits=postings.get(w,{})
        idf=math.log(1+len(rows)/(1+len(hits)))
        for n,weight in hits.items():scores[n]+=weight*idf;matched[n].add(w)
    for n in scores:
        title=normalize(rows[n]['title'])
        if len(title)>=4 and re.search(r'(?<!\w)'+re.escape(title)+r'(?!\w)',q):scores[n]+=18
        if normalize(n)==normalize(query):scores[n]+=1000
        scores[n]+=3*len(matched[n])/max(1,len(words))
    ranked=sorted(scores,key=lambda n:(-scores[n],n))[:limit]
    return {'status':'MATCH' if ranked else 'NEEDS_REVIEW','matches':[{'name':n,'title':rows[n]['title'],'category':rows[n]['category'],'matched':sorted(matched[n]),'score':round(scores[n],3)} for n in ranked], 'scope':'metadata lexical retrieval; relevance is not proof of expertise'}

def verified_skill(name,root=ROOT):
    rows,_,manifest,core=catalog(root)
    if name not in rows:raise ValueError('unknown skill')
    e=rows[name]; f=skill_file(e,Path(root),core)
    raw=f.read_bytes()
    if len(raw)>100000 or hashlib.sha256(raw).hexdigest()!=manifest.get(e['path']):raise ValueError('skill integrity failure')
    return raw.decode('utf8')

def size(obj):return len(json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode('utf8'))
def pack(query,names,budget_bytes=8192,root=ROOT):
    if type(budget_bytes) is not int or not 512<=budget_bytes<=65536:raise ValueError('invalid budget_bytes')
    if not isinstance(query,str) or not query.strip() or len(query)>8000:raise ValueError('invalid query')
    if not isinstance(names,list) or len(names)>64 or any(not isinstance(n,str) for n in names):raise ValueError('invalid skill names')
    # Do not cut skill instructions mid-sentence or silently remove QA restrictions.
    result={'skills':[],'omitted':[],'scope':'full verified selected skill text; byte budget, not token count'}
    for n in dict.fromkeys(names):
        if n not in catalog(root)[0]:raise ValueError('unknown skill')
        result['omitted'].append(n)
    if size(result)>budget_bytes:raise ValueError('budget too small for metadata')
    for n in list(result['omitted']):
        text=verified_skill(n,root)
        candidate={**result,'skills':result['skills']+[{'name':n,'text':text}],'omitted':[x for x in result['omitted'] if x!=n]}
        if size(candidate)<=budget_bytes:result=candidate
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('query');p.add_argument('--limit',type=int,default=8);p.add_argument('--budget-bytes',type=int);a=p.parse_args()
    r=search(a.query,a.limit)
    if a.budget_bytes is not None:r=pack(a.query,[e['name'] for e in r['matches']],a.budget_bytes)
    print(json.dumps(r,ensure_ascii=True,indent=2))
if __name__=='__main__':main()
