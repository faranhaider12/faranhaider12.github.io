import unittest
from module9_decision_support import recommend
class Module9Tests(unittest.TestCase):
 def test_capacity_caps_order(self): self.assertEqual(recommend(30,70,25,90)['proposal'],25)
 def test_low_confidence_requires_review(self): self.assertEqual(recommend(30,70,25,40)['status'],'human review required')
 def test_invalid_negative_input(self):
  with self.assertRaises(ValueError):recommend(-1,70,25,90)
if __name__=='__main__':unittest.main()
