import unittest
from core import *
class Tests(unittest.TestCase):
    def test_parallel(self): self.assertAlmostEqual(cosine([1,2],[2,4]),1)
    def test_orthogonal(self): self.assertEqual(cosine([1,0],[0,1]),0)
    def test_opposite(self): self.assertEqual(cosine([1,0],[-1,0]),-1)
    def test_zero(self):
        with self.assertRaises(ValueError): cosine([0,0],[1,2])
    def test_dimensions(self):
        with self.assertRaises(ValueError): cosine([1],[1,2])
    def test_keyword(self): self.assertEqual(keyword_search('running shoes',load_documents()),[])
    def test_case(self): self.assertTrue(keyword_search('JOGGING FOOTWEAR',load_documents()))
    def test_blank(self):
        with self.assertRaises(ValueError): keyword_search(' ',load_documents())
if __name__=='__main__': unittest.main()
