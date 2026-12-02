import unittest, subprocess, sys, json
from mcp_server import Session, call, ROOT, MAX_LINE
class MCPTests(unittest.TestCase):
    def setUp(self):self.s=Session()
    def send(self,method,params=None):
        return self.s.dispatch({'jsonrpc':'2.0','id':1,'method':method,'params':params or {}})
    def ready(self):
        r=self.send('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'fixture','version':'1'}})
        self.assertEqual(r['result']['protocolVersion'],'2025-11-25')
        self.assertIsNone(self.s.dispatch({'jsonrpc':'2.0','method':'notifications/initialized'}))
    def test_before_init(self):self.assertIn('error',self.send('tools/list'))
    def test_list(self):self.ready();self.assertEqual(len(self.send('tools/list')['result']['tools']),9)
    def test_ping(self):self.assertEqual(self.send('ping')['result'],{})
    def test_unknown_method(self):self.ready();self.assertEqual(self.send('unknown')['error']['code'],-32601)
    def test_bad_init(self):self.assertIn('error',self.send('initialize'))
    def test_status(self):self.assertGreaterEqual(call('ruun_status',{})['skills'],1086)
    def test_search(self):self.assertTrue(call('ruun_search',{'query':'Windows tweak'})['skills'])
    def test_skill(self):self.assertIn('content',call('ruun_skill',{'name':'ruun-codebase-reconnaissance-codebase-mapping'}))
    def test_traversal(self):
        for n in ('../../etc/passwd','../SKILL.md','/etc/passwd'):
            with self.assertRaises(ValueError):call('ruun_skill',{'name':n})
    def test_unknown_tool(self):
        self.ready();self.assertTrue(self.send('tools/call',{'name':'shell','arguments':{'command':'whoami'}})['result']['isError'])
    def test_extra_args(self):
        with self.assertRaises(ValueError):call('ruun_validate',{'path':'/tmp'})
    def test_bad_limit(self):
        with self.assertRaises(ValueError):call('ruun_search',{'query':'a','limit':True})
    def test_qa(self):
        self.assertEqual(call('ruun_qa',{'tasks':[{'id':'a','operation':'validate','skills':['ruun-v13-read-only-execution']}]})['status'],'PASS')
    def test_evidence(self):self.assertEqual(call('ruun_evidence',{'claims':[{'id':'a','status':'VERIFIED'}]})['status'],'FAIL')
    def test_stdio(self):
        msgs=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'fixture','version':'1'}}},{'jsonrpc':'2.0','method':'notifications/initialized'},{'jsonrpc':'2.0','id':2,'method':'tools/list'},{'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'ruun_status','arguments':{}}}]
        inp='\n'.join(json.dumps(x) for x in msgs)+'\n'
        r=subprocess.run([sys.executable,'-S',str(ROOT/'mcp_server.py')],input=inp,text=True,capture_output=True,timeout=20)
        self.assertEqual(r.returncode,0);self.assertEqual(r.stderr,'')
        replies=[json.loads(x) for x in r.stdout.splitlines()];self.assertEqual([x['id'] for x in replies],[1,2,3]);self.assertFalse(replies[2]['result']['isError'])
    def test_oversize(self):
        r=subprocess.run([sys.executable,'-S',str(ROOT/'mcp_server.py')],input=b'x'*(MAX_LINE+10)+b'\n'+b'{"jsonrpc":"2.0","id":7,"method":"ping"}\n',capture_output=True,timeout=20)
        replies=[json.loads(x) for x in r.stdout.splitlines()];self.assertIn('error',replies[0]);self.assertEqual(replies[1]['id'],7)
if __name__=='__main__':unittest.main()
