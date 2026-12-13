import unittest
from module5_game_playing import minimax,alpha_beta
class Module5Tests(unittest.TestCase):
 def test_same_value(self): self.assertEqual(minimax([[3,5],[2,9],[0,1]]),alpha_beta([[3,5],[2,9],[0,1]]))
 def test_terminal_value(self): self.assertEqual(minimax(7),7)
 def test_minimizing_level(self): self.assertEqual(minimax([[3,5],[2,9]],True),3)
if __name__=='__main__':unittest.main()
