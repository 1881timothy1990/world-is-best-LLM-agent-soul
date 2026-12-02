import tempfile,unittest,json,hashlib,threading
from pathlib import Path
from qa_engine import ROOT,load,validate,skill_file
from mcp_server import call
from knowledge_store import snapshot,approve,retrieve,record,fetch_candidate
from agent_runner import run
from training_prepare import prepare
class Unified(unittest.TestCase):
    def test_layout(self):
        idx=load('SKILL_INDEX.json');self.assertEqual(len(idx),1098);self.assertEqual(len(list((ROOT/'.agents/skills').iterdir())),54);self.assertEqual(sum(e['path'].startswith('library/') for e in idx),1044);self.assertEqual(validate()['status'],'PASS')
    def test_mcp_noncore(self):
        e=next(e for e in load('SKILL_INDEX.json') if e['path'].startswith('library/'));self.assertEqual(call('ruun_skill',{'name':e['name']})['content'],skill_file(e).read_text(encoding='utf8'))
    def test_path_tamper(self):
        e=load('SKILL_INDEX.json')[0]|{'path':'../outside'}
        with self.assertRaises(ValueError):skill_file(e)
    def test_source_review(self):
        with tempfile.TemporaryDirectory() as d:
            h=snapshot(d,'fixture','original fixture','quantum spin evidence');self.assertEqual(retrieve(d,'quantum'),[]);approve(d,h,'fixture-reviewer');self.assertEqual(retrieve(d,'quantum')[0]['sha256'],h);self.assertEqual(snapshot(d,'fixture','original fixture','quantum spin evidence'),h)
            h2=snapshot(d,'fixture','original fixture','new quantum result');self.assertNotEqual(h,h2);self.assertEqual(len(retrieve(d,'quantum')),1)
    def test_source_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            h=snapshot(d,'fixture','original','text');p=Path(d)/(h+'.json');x=json.loads(p.read_text());x['text']='changed';p.write_text(json.dumps(x));
            with self.assertRaises(ValueError):record(d,h)
    def test_source_url(self):
        with tempfile.TemporaryDirectory() as d:
            for url in ('http://docs.github.com','https://localhost/','https://user@docs.github.com'):
                with self.assertRaises(ValueError):fetch_candidate(d,{'url':url,'license_note':'x'})
    def test_parallel_model_fixture(self):
        barrier=threading.Barrier(2);roles=[]
        def fake(role,payload):
            roles.append(role)
            if role!='reviewer':barrier.wait(timeout=5);return role+' draft'
            self.assertEqual(set(payload['drafts']),{'analyst','specialist'});return 'reviewed fixture'
        r=run('quantum physics',fake);self.assertEqual(r['model_calls'],3);self.assertEqual(r['final'],'reviewed fixture');self.assertEqual(roles[-1],'reviewer')
    def test_worker_failure(self):
        def fake(role,payload):raise RuntimeError('fixture failure')
        with self.assertRaises(RuntimeError):run('test',fake)
    def test_training_split(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'out';r=prepare(ROOT/'training/EXAMPLE_APPROVED.jsonl',ROOT/'training/EXAMPLE_HOLDOUT.jsonl',out);self.assertEqual(r['training'],'NOT RUN');self.assertEqual(r['train'],1);self.assertTrue((out/'holdout.jsonl').exists())
    def test_training_leakage(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):prepare(ROOT/'training/EXAMPLE_APPROVED.jsonl',ROOT/'training/EXAMPLE_APPROVED.jsonl',Path(d)/'out')
    def test_lora_preview_data_gate(self):
        from train_local_lora import inspect
        with self.assertRaises(ValueError):inspect(ROOT/'training/EXAMPLE_APPROVED.jsonl',ROOT/'training/EXAMPLE_HOLDOUT.jsonl')
