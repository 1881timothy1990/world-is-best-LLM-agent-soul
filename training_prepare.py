"""Validate reviewed JSONL examples and build an offline supervised training dataset. Does not train or upload a model."""
import argparse,json,hashlib
from pathlib import Path
def load_rows(path):
    rows=[]; seen=set()
    for line in Path(path).read_text(encoding='utf8').splitlines():
        if not line.strip():continue
        d=json.loads(line)
        if set(d)!={'prompt','answer','reviewed_by','source','license'} or any(not isinstance(v,str) or not v.strip() for v in d.values()):raise ValueError('reviewed example with provenance required')
        if len(d['prompt'])>16000 or len(d['answer'])>16000:raise ValueError('example too large')
        h=hashlib.sha256(' '.join(d['prompt'].casefold().split()).encode()).hexdigest()
        if h in seen:raise ValueError('duplicate prompt')
        seen.add(h);rows.append({'messages':[{'role':'user','content':d['prompt']},{'role':'assistant','content':d['answer']}]})
    return rows,seen
def prepare(train,holdout,out):
    t,ts=load_rows(train);v,vs=load_rows(holdout)
    if not t or not v or ts&vs:raise ValueError('empty split or exact normalized prompt leakage')
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    for n,data in [('train.jsonl',t),('holdout.jsonl',v)]:
        with (out/n).open('x',encoding='utf8') as f:
            for x in data:f.write(json.dumps(x,ensure_ascii=False)+'\n')
    result={'status':'PREPARED','train':len(t),'holdout':len(v),'training':'NOT RUN','limitations':'exact duplicate checking only; independent expert review, semantic leakage checks, model licensing, compute and evaluation required'}
    (out/'manifest.json').write_text(json.dumps(result,indent=2),encoding='utf8');return result
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('train',type=Path);p.add_argument('holdout',type=Path);p.add_argument('output',type=Path);a=p.parse_args();print(json.dumps(prepare(a.train,a.holdout,a.output)))
if __name__=='__main__':main()
