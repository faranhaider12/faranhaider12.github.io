import unittest
from python.module1_kbs import decide
class RuleSystemTests(unittest.TestCase):
    def test_reorder(self): self.assertEqual(decide(18,25).result,"Reorder")
    def test_no_reorder_at_equal_stock(self): self.assertEqual(decide(25,25).result,"Do not reorder")
    def test_disabled_rule(self): self.assertEqual(decide(18,25,False).result,"No decision: rule disabled")
if __name__ == "__main__": unittest.main()
