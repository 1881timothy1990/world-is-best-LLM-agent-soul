"""Repeatable local release gate. Executes only the repository's reviewed tests."""
import json, sys, subprocess
from qa_engine import ROOT, validate, benchmark
from runtime import execute
def main():
    checks={}
    for name,fn in [('catalog',validate),('router',benchmark),('runtime',lambda:execute(json.loads((ROOT/'EXAMPLE_QA_TASKS.json').read_text(encoding='utf8'))))]:
        try:
            r=fn();checks[name]={'status':r['status']}
            if name=='router':checks[name].update(passed=r['passed'],total=r['total'])
        except Exception as e:checks[name]={'status':'FAIL','error':type(e).__name__}
    try:
        r=subprocess.run([sys.executable,'-m','unittest','discover','-v'],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf8',errors='replace',timeout=180)
        checks['unittest']={'status':'PASS' if r.returncode==0 else 'FAIL','log':r.stdout}
    except subprocess.TimeoutExpired:checks['unittest']={'status':'FAIL','reason':'timeout'}
    out={'status':'PASS' if all(x['status']=='PASS' for x in checks.values()) else 'FAIL','checks':checks,'scope':'local package QA, not live agent evaluation'}
    print(json.dumps(out,ensure_ascii=True,indent=2));return int(out['status']!='PASS')
if __name__=='__main__':sys.exit(main())
