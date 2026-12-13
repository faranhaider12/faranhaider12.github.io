import unittest
from module1_kbs import reorder_decision
from module2_forward_chaining import Rule, forward_chain
from module3_search import search

class ArtifactTests(unittest.TestCase):
    def test_kbs_rule_and_disabled(self):
        self.assertEqual(reorder_decision(2, 5), "Reorder")
        self.assertEqual(reorder_decision(2, 5, False), "No decision: rule disabled")
    def test_kbs_rejects_negative(self):
        with self.assertRaises(ValueError): reorder_decision(-1, 2)
    def test_forward_chain(self):
        rules=[Rule("r1",frozenset({"rain"}),"wet"),Rule("r2",frozenset({"wet","cold"}),"slippery")]
        facts, trace=forward_chain({"rain","cold"},rules)
        self.assertIn("slippery",facts); self.assertEqual(len(trace),2)
    def test_missing_fact(self):
        facts,_=forward_chain({"rain"},[Rule("r2",frozenset({"wet","cold"}),"slippery")])
        self.assertNotIn("slippery",facts)
    def test_search(self):
        g={"S":[("A",2),("B",1)],"A":[("G",8)],"B":[("C",2)],"C":[("G",3)],"G":[]}
        result,_=search(g,"S","G","UCS")
        self.assertEqual(result, (["S","B","C","G"],6))
    def test_no_path(self):
        self.assertIsNone(search({"S":[],"G":[]},"S","G","BFS")[0])

if __name__ == "__main__": unittest.main()
