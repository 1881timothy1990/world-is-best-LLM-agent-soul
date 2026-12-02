import unittest
from orchestrator import plan,select
S='ruun-v12-multitask-dag'
def task(id,dep=(),r=(),w=(),approved=True):return dict(id=id,depends_on=list(dep),reads=list(r),writes=list(w),skills=[S],approved=approved)
class TestPlanner(unittest.TestCase):
    def test_parallel(self):self.assertEqual(plan([task('b'),task('a')])['waves'],[['a','b']])
    def test_dependency(self):self.assertEqual(plan([task('b',['a']),task('a')])['waves'],[['a'],['b']])
    def test_conflicting_writes(self):self.assertEqual(plan([task('a',w=['repo']),task('b',w=['repo'])])['waves'],[['a'],['b']])
    def test_read_write(self):self.assertEqual(plan([task('a',r=['repo']),task('b',w=['repo'])])['waves'],[['a'],['b']])
    def test_shared_reads(self):self.assertEqual(plan([task('a',r=['repo']),task('b',r=['repo'])])['waves'],[['a','b']])
    def test_cycle(self):
        with self.assertRaises(ValueError):plan([task('a',['b']),task('b',['a'])])
    def test_missing_dep(self):
        with self.assertRaises(ValueError):plan([task('a',['b'])])
    def test_duplicate(self):
        with self.assertRaises(ValueError):plan([task('a'),task('a')])
    def test_unknown_skill(self):
        with self.assertRaises(ValueError):plan([dict(id='a',skills=['missing'])])
    def test_no_approval(self):
        with self.assertRaises(ValueError):plan([task('a',w=['repo'],approved=False)])
    def test_parallel_limit(self):self.assertEqual(plan([task('a'),task('b'),task('c')],2)['waves'],[['a','b'],['c']])
    def test_select(self):
        q=select('C# Rust Android After Effects Premiere Pro');self.assertTrue({'ruun-v12-csharp-dotnet','ruun-v12-rust-systems','ruun-v12-android-native','ruun-v12-ae-motion','ruun-v12-pp-edit'}<=set(q['skills']))
    def test_unmatched(self):self.assertEqual(select('unclassified hello')['status'],'NEEDS_REVIEW')
    def test_never_executed(self):self.assertEqual(plan([task('a')])['execution'],'NOT RUN')
if __name__=='__main__':unittest.main()
