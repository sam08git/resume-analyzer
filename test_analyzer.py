import unittest
from analyzer import analyze
class Tests(unittest.TestCase):
    def test_match(self): self.assertEqual(analyze('Python and C++',['python','C++','PCB'])['coverage_pct'],66.7)
    def test_boundary(self): self.assertEqual(analyze('scalable',['C'])['matched'],[])
    def test_empty(self): self.assertEqual(analyze('',[])['coverage_pct'],0)
