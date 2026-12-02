import unittest, tempfile, shutil, json
from pathlib import Path
from unittest.mock import patch
from qa_engine import ROOT,load,skill_file
from efficient_search import search,pack,size,catalog,verified_skill
from orchestrator import select
from mcp_server import call
from agent_runner import run
class EfficiencyTests(unittest.TestCase):
    def test_extended_retrieval(self):
        for c in load('EFFICIENCY_CASES.json'):
            with self.subTest(query=c['query']):
                r=select(c['query'],8)
                if c['required']:self.assertIn(c['required'],r['skills'])
                else:self.assertEqual(r['status'],'NEEDS_REVIEW')
    def test_entire_catalog(self):self.assertEqual(len(catalog()[0]),1098)
    def test_exact_name(self):
        for e in load('SKILL_INDEX.json')[::100]:
            self.assertEqual(search(e['name'],1)['matches'][0]['name'],e['name'])
    def test_search_no_match(self):self.assertEqual(search('xylophonic quasarfoobar')['status'],'NEEDS_REVIEW')
    def test_cache_reuse(self):self.assertIs(catalog(),catalog())
    def test_cache_invalidation(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for name in ('CORE_SKILLS.json','SKILL_INDEX.json','HASH_MANIFEST.json'):shutil.copy(ROOT/name,root/name)
            first=catalog(root);p=root/'SKILL_INDEX.json';p.write_bytes(p.read_bytes()+b'\n');self.assertIsNot(first,catalog(root))
    def test_budget(self):
        q='Windows 11 registry tweak';n=select(q,8)['skills'];r=pack(q,n,4096);self.assertLessEqual(size(r),4096);self.assertEqual(set(n),{x['name'] for x in r['skills']}|set(r['omitted']));self.assertTrue(r['omitted'])
        for x in r['skills']:self.assertEqual(x['text'],verified_skill(x['name']))
    def test_no_duplicates(self):
        n='ruun-field-archaeology';r=pack('arkeoloji',[n,n],8192);self.assertEqual(len(r['skills']),1)
    def test_bad_budget(self):
        for b in (0,True,65537):
            with self.assertRaises(ValueError):pack('q',[],b)
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);e=load('SKILL_INDEX.json')[0]
            for name in ('CORE_SKILLS.json','SKILL_INDEX.json','HASH_MANIFEST.json'):shutil.copy(ROOT/name,root/name)
            p=root/e['path'];p.parent.mkdir(parents=True);p.write_bytes(skill_file(e).read_bytes()+b'changed')
            with self.assertRaises(ValueError):verified_skill(e['name'],root)
    def test_mcp_context(self):
        r=call('ruun_context',{'query':'tipografi','budget_bytes':4096});self.assertLessEqual(size(r),4096);self.assertEqual(r['skills'][0]['name'],'ruun-typography')
    def test_mcp_context_bad_args(self):
        with self.assertRaises(ValueError):call('ruun_context',{'query':'tipografi','budget_bytes':1})
    def test_direct_worker(self):
        roles=[]
        def fake(role,payload):roles.append(role);return 'fixture'
        r=run('tipografi',fake,mode='direct');self.assertEqual(roles,['direct']);self.assertEqual(r['model_calls'],1);self.assertTrue(r['input_payload_bytes']>0)
    def test_full_text_no_silent_truncation(self):
        q='quantum optics'; n=select(q,4)['skills'];r=pack(q,n,512);self.assertTrue(r['omitted']);self.assertLessEqual(size(r),512)
    def test_total_budget(self):
        def fake(role,payload):self.fail('model should not be called')
        with self.assertRaises(ValueError):run('q'*3000,fake,mode='direct',total_budget_bytes=2048)
    def test_reviewer_budget(self):
        roles=[]
        def fake(role,payload):roles.append(role);return 'draft '*2500
        with self.assertRaises(ValueError):run('tipografi',fake,mode='review',total_budget_bytes=4096)
        self.assertNotIn('reviewer',roles)
    def test_compact_status(self):self.assertNotIn('validation',call('ruun_status',{}))
if __name__=='__main__':unittest.main()
