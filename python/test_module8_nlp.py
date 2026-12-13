import unittest
from module8_nlp import tokenize,vectors,cosine
class Module8Tests(unittest.TestCase):
 def test_tokenization(self): self.assertEqual(tokenize('AI, Data!'),['ai','data'])
 def test_zero_vector_cosine(self): self.assertEqual(cosine([0,0],[1,1]),0)
 def test_tfidf_vectors(self):
  vocab,rows=vectors(['data AI','data ML'],'tfidf');self.assertIn('data',vocab);self.assertEqual(len(rows),2)
if __name__=='__main__':unittest.main()
