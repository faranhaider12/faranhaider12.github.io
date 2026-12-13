import unittest
from module2_forward_chaining import Rule, forward_chain
class Module2Tests(unittest.TestCase):
 def test_chain_reaches_fixed_point(self):
  facts,trace=forward_chain({'rain','cold'},[Rule('r1',frozenset({'rain'}),'wet'),Rule('r2',frozenset({'wet','cold'}),'slippery')]);self.assertIn('slippery',facts);self.assertEqual(len(trace),2)
 def test_missing_premise_blocks_rule(self):
  facts,_=forward_chain({'rain'},[Rule('r',frozenset({'wet','cold'}),'slippery')]);self.assertNotIn('slippery',facts)
 def test_disabled_rule_does_not_fire(self):
  facts,_=forward_chain({'rain'},[Rule('r',frozenset({'rain'}),'wet',False)]);self.assertNotIn('wet',facts)
if __name__=='__main__':unittest.main()
