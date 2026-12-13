import unittest
from module3_search import search
G={'S':[('A',2),('B',1)],'A':[('G',8)],'B':[('C',2)],'C':[('G',3)],'G':[]}
class Module3Tests(unittest.TestCase):
 def test_ucs_minimum_cost(self): self.assertEqual(search(G,'S','G','UCS')[0],(['S','B','C','G'],6))
 def test_bfs_fewest_edges(self): self.assertEqual(search(G,'S','G','BFS')[0][0],['S','A','G'])
 def test_unreachable_goal(self): self.assertIsNone(search({'S':[],'G':[]},'S','G','BFS')[0])
if __name__=='__main__':unittest.main()
