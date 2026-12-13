import unittest
from module4_heuristic_search import astar,hill_climb
G={'S':[('A',2),('B',1)],'A':[('G',8)],'B':[('C',2)],'C':[('G',3)],'G':[]}
class Module4Tests(unittest.TestCase):
 def test_astar_zero_heuristic(self): self.assertEqual(astar(G,'S','G',{})['cost'],6)
 def test_astar_no_path(self): self.assertIsNone(astar({'S':[],'G':[]},'S','G',{})['path'])
 def test_hill_climb_improves_objective(self):
  point,value=hill_climb(lambda x,y:x*x+y*y,(2.0,-1.0));self.assertLess(value,5.0)
if __name__=='__main__':unittest.main()
