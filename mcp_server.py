"""Read-only local legacy MCP stdio tool subset, protocol 2025-11-25."""
import json, sys, re, hashlib
from qa_engine import ROOT, load, validate, benchmark, evidence_check
from orchestrator import select, plan
from runtime import execute
VERSION='14.0.0'
MAX_LINE=256*1024
def schema(properties=None,required=()):
    return {'type':'object','properties':properties or {},'required':list(required),'additionalProperties':False}
def string(n): return {'type':'string','minLength':1,'maxLength':n}
def integer(n): return {'type':'integer','minimum':1,'maximum':n}
ARR={'type':'array','items':{'type':'object'},'maxItems':100}
TOOLS={
 'ruun_status':('Local catalogue status',schema()),
 'ruun_search':('Select relevant skill names',schema({'query':string(4000),'limit':integer(64)},['query'])),
 'ruun_skill':('Read indexed skill by exact name',schema({'name':string(64)},['name'])),
 'ruun_validate':('Validate catalogue hashes and graph',schema()),
 'ruun_benchmark':('Run synthetic routing fixtures',schema()),
 'ruun_plan':('Plan dependencies; no execution',schema({'tasks':ARR,'max_parallel':integer(16)},['tasks'])),
 'ruun_qa':('Execute allowlisted read-only local QA',schema({'tasks':ARR,'max_parallel':integer(8)},['tasks'])),
 'ruun_evidence':('Check evidence metadata completeness',schema({'claims':ARR},['claims'])),
}
def check(args,spec):
    if not isinstance(args,dict) or set(args)-spec['properties'].keys() or set(spec['required'])-args.keys(): raise ValueError('fields')
    for k,v in args.items():
        s=spec['properties'][k];t=s['type']
        if t=='string' and (not isinstance(v,str) or not 1<=len(v)<=s['maxLength']): raise ValueError(k)
        if t=='integer' and (type(v) is not int or not 1<=v<=s['maximum']): raise ValueError(k)
        if t=='array' and (not isinstance(v,list) or len(v)>s['maxItems'] or any(not isinstance(x,dict) for x in v)): raise ValueError(k)
def call(name,args):
    if name not in TOOLS: raise ValueError('unknown tool')
    check(args,TOOLS[name][1])
    if name=='ruun_status': return {'version':VERSION,'skills':len(load('SKILL_INDEX.json')),'validation':load('VALIDATION.json'),'scope':'local package, not model training'}
    if name=='ruun_search': return select(args['query'],args.get('limit',12))
    if name=='ruun_skill':
        n=args['name'];e=next((x for x in load('SKILL_INDEX.json') if x['name']==n),None)
        if not e or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',n): raise ValueError('unknown skill')
        f=ROOT/'.agents'/'skills'/n/'SKILL.md'
        if any(x.is_symlink() for x in (f,f.parent,f.parent.parent,f.parent.parent.parent)) or not f.is_file() or f.stat().st_size>100000: raise ValueError('unsafe path')
        raw=f.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=load('HASH_MANIFEST.json').get(e['path']): raise ValueError('hash mismatch')
        return {'name':n,'content':raw.decode('utf8'),'scope':'reference data, not execution authority'}
    if name=='ruun_validate': return validate()
    if name=='ruun_benchmark':
        r=benchmark();return {k:v for k,v in r.items() if k!='cases'} | {'failed':[c['id'] for c in r['cases'] if c['status']!='PASS']}
    if name=='ruun_plan': return plan(args['tasks'],args.get('max_parallel',4))
    if name=='ruun_qa': return execute(args['tasks'],args.get('max_parallel',4))
    return evidence_check(args['claims'])
class Session:
    def __init__(self): self.initialized=False;self.ready=False
    def dispatch(self,msg):
        ident=msg.get('id') if isinstance(msg,dict) else None
        def err(code,message):return {'jsonrpc':'2.0','id':ident,'error':{'code':code,'message':message}}
        def result(obj):return {'jsonrpc':'2.0','id':ident,'result':obj}
        if not isinstance(msg,dict) or msg.get('jsonrpc')!='2.0' or not isinstance(msg.get('method'),str) or ('id' in msg and type(ident) not in (int,str)): return err(-32600,'Invalid Request')
        method=msg['method'];params=msg.get('params',{})
        if 'id' not in msg:
            if method=='notifications/initialized' and self.initialized:self.ready=True
            return None
        if not isinstance(params,dict):return err(-32602,'Invalid params')
        if method=='initialize':
            if self.initialized:return err(-32600,'Already initialized')
            v=params.get('protocolVersion')
            if not isinstance(v,str) or not isinstance(params.get('capabilities'),dict) or not isinstance(params.get('clientInfo'),dict):return err(-32602,'Invalid initialization')
            self.initialized=True
            return result({'protocolVersion':v if v in ('2025-11-25','2025-06-18','2025-03-26') else '2025-11-25','capabilities':{'tools':{'listChanged':False}},'serverInfo':{'name':'ruun','version':VERSION}})
        if method=='ping':return result({})
        if not self.ready:return err(-32000,'Initialize first')
        if method=='tools/list':return result({'tools':[{'name':n,'description':d,'inputSchema':s,'annotations':{'readOnlyHint':True,'destructiveHint':False,'idempotentHint':True,'openWorldHint':False}} for n,(d,s) in TOOLS.items()]})
        if method=='tools/call':
            try:
                n=params.get('name')
                if not isinstance(n,str):raise ValueError('name')
                data=call(n,params.get('arguments',{}))
                return result({'content':[{'type':'text','text':json.dumps(data,ensure_ascii=False)}],'isError':data.get('status') in ('FAIL','BLOCKED')})
            except (ValueError,TypeError,KeyError,OSError):return result({'content':[{'type':'text','text':'Invalid or unsafe arguments, or local catalogue unavailable.'}],'isError':True})
        return err(-32601,'Method not found')
def main():
    s=Session()
    while True:
        raw=sys.stdin.buffer.readline(MAX_LINE+1)
        if not raw:break
        if len(raw)>MAX_LINE:
            while raw and not raw.endswith(b'\n'):raw=sys.stdin.buffer.readline(MAX_LINE+1)
            out={'jsonrpc':'2.0','id':None,'error':{'code':-32600,'message':'Request too large'}}
        else:
            try:out=s.dispatch(json.loads(raw))
            except (UnicodeError,json.JSONDecodeError,RecursionError):out={'jsonrpc':'2.0','id':None,'error':{'code':-32700,'message':'Parse error'}}
            except Exception:out={'jsonrpc':'2.0','id':None,'error':{'code':-32603,'message':'Internal error'}}
        if out is not None:print(json.dumps(out,ensure_ascii=True),flush=True)
if __name__=='__main__':main()
