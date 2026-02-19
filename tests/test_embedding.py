import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from matching.embedding_matcher import EmbeddingMatcher  # type: ignore

class TestEmbedding(unittest.TestCase):
    def test_embedding(self):
        try:
            matcher = EmbeddingMatcher()
            score = matcher.compute_similarity("Python", "Python programming")
            self.assertGreater(score, 0.5)
            print(f"Similarity score: {score}")
        except Exception as e:
            self.fail(f"EmbeddingMatcher failed: {e}")

if __name__ == "__main__":
    unittest.main()
