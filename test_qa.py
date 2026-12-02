import unittest, tempfile, shutil, json
from pathlib import Path
from qa_engine import ROOT, validate, route, benchmark, evidence_check
class TestQA(unittest.TestCase):
    def test_manifest(self): self.assertEqual(validate()['status'],'PASS')
    def test_router(self): self.assertEqual(benchmark()['status'],'PASS')
    def test_unknown(self): self.assertEqual(route('unclassified hello')['status'],'NEEDS_REVIEW')
    def test_route_casefold(self): self.assertEqual(route('WINDOWS TWEAK')['skills'],route('windows tweak')['skills'])
    def test_multidomain(self):
        result=route('windows registry tweak research source citation'); self.assertIn('ruun-v10-windows-tweak-regression',result['skills']);self.assertIn('ruun-v10-claim-evidence-audit',result['skills'])
    def test_missing_evidence(self): self.assertEqual(evidence_check([{'id':'1','status':'VERIFIED'}])['status'],'FAIL')
    def test_unknown_claim(self): self.assertEqual(evidence_check([{'id':'1','status':'UNKNOWN'}])['status'],'PASS')
    def test_complete_evidence(self): self.assertEqual(evidence_check([dict(id='1',status='VERIFIED',source='fixture',locator='line 1',checked_at='2026-12-02',evidence='test fixture')])['status'],'PASS')
    def test_invalid_status(self): self.assertEqual(evidence_check([{'id':'1','status':'MADE_UP'}])['status'],'FAIL')
    def test_tamper_and_graph(self):
        with tempfile.TemporaryDirectory() as d:
            dst=Path(d)/'copy'; shutil.copytree(ROOT,dst,ignore=shutil.ignore_patterns('__pycache__'))
            p=next((dst/'.agents/skills').glob('*/SKILL.md')); p.write_text(p.read_text(encoding='utf-8')+'\nmutation',encoding='utf-8')
            self.assertTrue(any('Hash mismatch' in x for x in validate(dst)['errors']))
            graph=dst/'KNOWLEDGE_GRAPH.json';g=json.loads(graph.read_text(encoding="utf-8"));g['edges'].append({'from':'unknown','to':'unknown','type':'invalid'});graph.write_text(json.dumps(g));self.assertIn('Dangling graph edge',validate(dst)['errors'])
if __name__=='__main__': unittest.main()
