import unittest, math, tempfile
from pathlib import Path
from science_lab import *
from taxonomy_ingest import ingest
class QuantumTests(unittest.TestCase):
    def test_bell(self):
        for a,b in zip(probabilities(bell_state()),[.5,0,0,.5]):self.assertAlmostEqual(a,b)
        for q in (0,1):self.assertAlmostEqual(marginal(bell_state(),q)[0],.5)
    def test_inverse(self):
        state=gate(gate((1,0),HADAMARD,0),HADAMARD,0)
        self.assertAlmostEqual(abs(state[0]),1);self.assertAlmostEqual(abs(state[1]),0)
    def test_invalid_state(self):
        for s in [(1,1),(1,0,0),(float('nan'),0),()]:
            with self.assertRaises(ValueError):probabilities(s)
    def test_invalid_gate(self):
        with self.assertRaises(ValueError):gate((1,0),((1,0),(0,0)),0)
        with self.assertRaises(ValueError):cnot((1,0,0,0),0,0)
    def test_entropy(self):
        self.assertEqual(binary_entropy(0),0);self.assertEqual(binary_entropy(.5),1)
        with self.assertRaises(ValueError):binary_entropy(-.1)
    def test_well(self):
        self.assertAlmostEqual(well_energy(2,1,1)/well_energy(1,1,1),4)
        with self.assertRaises(ValueError):well_energy(0,1,1)
    def test_relativity(self):
        self.assertAlmostEqual(lorentz_gamma(.6*C),1.25)
        with self.assertRaises(ValueError):lorentz_gamma(C)
    def test_cosmo(self):
        self.assertEqual(flat_lcdm_distance(0),0)
        # Pure Lambda case has constant H(z), an analytic reference.
        self.assertAlmostEqual(flat_lcdm_distance(1,70,0),(C/1000)/70,places=8)
        self.assertAlmostEqual(flat_lcdm_distance(1,steps=1000),flat_lcdm_distance(1,steps=2000),places=7)
class TaxonomyTests(unittest.TestCase):
    def run_csv(self,content):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'fixture.csv';p.write_text(content,encoding='utf-8');return ingest(p,'ISCO-08','synthetic fixture','https://example.org/fixture','fixture only')
    def test_import(self):
        r=self.run_csv('code,title,parent\nA,Parent,\nA1,Child,A\n');self.assertEqual(r['count'],2);self.assertEqual(r['axis'],'occupation')
    def test_duplicate(self):
        with self.assertRaises(ValueError):self.run_csv('code,title\nA,one\nA,two\n')
    def test_dangling(self):
        with self.assertRaises(ValueError):self.run_csv('code,title,parent\nA,one,B\n')
    def test_cycle(self):
        with self.assertRaises(ValueError):self.run_csv('code,title,parent\nA,one,B\nB,two,A\n')
    def test_missing_columns(self):
        with self.assertRaises(ValueError):self.run_csv('id,name\n1,one\n')
if __name__=='__main__':unittest.main()
