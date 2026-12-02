"""Run only allowlisted, read-only local QA functions. No shell, LLM, network or arbitrary code execution."""
import argparse, concurrent.futures, json, sys
from pathlib import Path
from qa_engine import validate, benchmark, evidence_check
from orchestrator import plan

# Registry is maintained in source, never loaded from task data.
OPERATIONS = {'validate': lambda args: validate(), 'benchmark': lambda args: benchmark(),
              'evidence': lambda args: evidence_check(args['claims'])}

def execute(tasks, max_parallel=4):
    if not isinstance(tasks,list) or not tasks or len(tasks)>100: raise ValueError('1..100 tasks required')
    normalized=[]; by={}
    for t in tasks:
        if not isinstance(t,dict) or set(t)-{'id','operation','args','depends_on','skills'}: raise ValueError('unknown task fields')
        op=t.get('operation'); args=t.get('args',{})
        if op not in OPERATIONS or not isinstance(args,dict): raise ValueError('unknown operation or invalid arguments')
        if op=='evidence':
            if set(args)!={'claims'} or not isinstance(args['claims'],list) or len(args['claims'])>1000 or any(not isinstance(c,dict) for c in args['claims']): raise ValueError('invalid evidence claims')
        elif args: raise ValueError('unexpected arguments')
        normalized.append(dict(id=t.get('id'),depends_on=t.get('depends_on',[]),skills=t.get('skills',[]),reads=['local-qa-catalog']))
        by[t.get('id')]=t
    schedule=plan(normalized,max_parallel); results={}
    def run(t):
        try:
            data=OPERATIONS[t['operation']](t.get('args',{})); status=data.get('status')
            return {'status':status if status in ('PASS','FAIL') else 'FAIL','result':data}
        except Exception as e:
            return {'status':'FAIL','error':type(e).__name__+': '+str(e)}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_parallel) as pool:
        for wave in schedule['waves']:
            pending={}
            for i in wave:
                deps=by[i].get('depends_on',[])
                if any(results[d]['status']!='PASS' for d in deps): results[i]={'status':'BLOCKED','reason':'dependency did not pass'}
                else: pending[i]=pool.submit(run,by[i])
            for i,f in pending.items(): results[i]=f.result()
    return {'status':'PASS' if all(r['status']=='PASS' for r in results.values()) else 'FAIL','waves':schedule['waves'],'results':{i:results[i] for wave in schedule['waves'] for i in wave},'scope':'executed allowlisted local read-only QA; no agents or arbitrary code'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('--max-parallel',type=int,default=4);a=p.parse_args()
    try: out=execute(json.loads(a.input.read_text(encoding='utf8')),a.max_parallel)
    except (ValueError,TypeError,OSError) as e: out={'status':'BLOCKED','error':str(e)}
    print(json.dumps(out,ensure_ascii=False,indent=2));return int(out['status']!='PASS')
if __name__=='__main__':sys.exit(main())
