import unittest
from module4_heuristic_search import astar, hill_climb
from module5_game_playing import minimax, alpha_beta
from module6_classical_ai import eliza, solve_linear
from module7_neural_network import train_xor
from module8_nlp import vectors, cosine
from module9_decision_support import recommend

class ExtendedArtifactTests(unittest.TestCase):
    def test_astar_route(self):
        g={"S":[("A",2),("B",1)],"A":[("G",8)],"B":[("C",2)],"C":[("G",3)],"G":[]}
        self.assertEqual(astar(g,"S","G",{"S":0,"A":0,"B":0,"C":0,"G":0})["cost"],6)
    def test_astar_no_path(self):
        self.assertIsNone(astar({"S":[],"G":[]},"S","G",{})["path"])
    def test_minimax_matches_pruning(self):
        tree=[[3,5],[2,9],[0,1]]
        self.assertEqual(minimax(tree),alpha_beta(tree))
    def test_eliza_fallback(self):
        self.assertIn("do not recognize",eliza("blue umbrella"))
    def test_linear_equation(self):
        self.assertEqual(solve_linear("2x+4=10"),3)
    def test_neural_network_runs(self):
        result=train_xor(epochs=20)
        self.assertGreaterEqual(result["accuracy"],0)
        self.assertLessEqual(result["accuracy"],1)
    def test_cosine_zero_vector(self):
        self.assertEqual(cosine([0,0],[1,1]),0)
    def test_tfidf_and_bow(self):
        vocab,rows=vectors(["data data AI","data ML"],"tfidf")
        self.assertEqual(len(rows),2); self.assertIn("data",vocab)
    def test_uncertain_recommendation(self):
        self.assertEqual(recommend(30,70,25,40)["status"],"human review required")

if __name__=="__main__": unittest.main()
