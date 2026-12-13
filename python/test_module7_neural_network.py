import unittest
from module7_neural_network import train_xor
class Module7Tests(unittest.TestCase):
 def test_training_returns_metrics(self):
  r=train_xor(epochs=20);self.assertIn('loss',r);self.assertIn('accuracy',r)
 def test_accuracy_is_bounded(self):
  r=train_xor(epochs=30);self.assertGreaterEqual(r['accuracy'],0);self.assertLessEqual(r['accuracy'],1)
 def test_invalid_learning_rate(self):
  with self.assertRaises(ValueError):train_xor(learning_rate=0)
if __name__=='__main__':unittest.main()
