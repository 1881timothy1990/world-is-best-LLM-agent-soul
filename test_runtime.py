import unittest, threading
from unittest.mock import patch
from runtime import execute, OPERATIONS
S='ruun-v13-read-only-execution'
def task(i,op='validate',deps=(),args=None):return dict(id=i,operation=op,depends_on=list(deps),skills=[S],args=args or {})
class RuntimeTests(unittest.TestCase):
    def test_actual_parallel(self):
        barrier=threading.Barrier(2)
        def f(args):barrier.wait(timeout=3);return {'status':'PASS'}
        with patch.dict(OPERATIONS,{'validate':f}): self.assertEqual(execute([task('a'),task('b')],2)['status'],'PASS')
    def test_dependency_block(self):
        r=execute([task('a','evidence',args={'claims':[{'id':'x','status':'VERIFIED'}]}),task('b',deps=['a'])]);self.assertEqual(r['results']['a']['status'],'FAIL');self.assertEqual(r['results']['b']['status'],'BLOCKED')
    def test_unknown_action(self):
        with self.assertRaises(ValueError):execute([task('a','shell')])
    def test_args(self):
        with self.assertRaises(ValueError):execute([task('a',args={'command':'x'})])
    def test_write_rejected(self):
        t=task('a');t['writes']=['repo'];self.assertRaises(ValueError,execute,[t])
    def test_bad_claims(self):self.assertRaises(ValueError,execute,[task('a','evidence',args={'claims':[1]})])
    def test_exception(self):
        def fail(args):raise RuntimeError('fixture')
        with patch.dict(OPERATIONS,{'validate':fail}):self.assertEqual(execute([task('a')])['results']['a']['status'],'FAIL')
    def test_order(self):self.assertEqual(list(execute([task('z','evidence',args={'claims':[]}),task('a','evidence',args={'claims':[]})])['results']),['a','z'])
    def test_cycle(self):self.assertRaises(ValueError,execute,[task('a',deps=['b']),task('b',deps=['a'])])
    def test_real_checks(self):self.assertEqual(execute([task('a'),task('b','benchmark')],2)['status'],'PASS')
if __name__=='__main__':unittest.main()
