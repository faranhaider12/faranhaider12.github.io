import unittest
from module6_classical_ai import eliza,solve_linear
class Module6Tests(unittest.TestCase):
 def test_eliza_supported_pattern(self): self.assertIn('Why do you feel worried',eliza('I feel worried'))
 def test_eliza_fallback(self): self.assertIn('do not recognize',eliza('blue umbrella'))
 def test_solve_linear(self): self.assertEqual(solve_linear('2x+4=10'),3)
if __name__=='__main__':unittest.main()
