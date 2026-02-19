import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from matching.similarity_matrix import SimilarityMatrix  # type: ignore

class TestMatching(unittest.TestCase):
    def test_overall_score(self):
        match_results = [
            {"status": "Strong Match"},
            {"status": "Strong Match"},
            {"status": "Partial Match"},
            {"status": "Missing"}
        ]
        # Score computation:
        # Strong = 1.0, Partial = 0.5, Missing = 0.0
        # (1 + 1 + 0.5 + 0) / 4 = 2.5 / 4 = 0.625 -> 62.5%
        score = SimilarityMatrix.calculate_overall_score(match_results)
        self.assertEqual(score, 62.5)

    def test_categorization(self):
        match_results = [
            {"status": "Strong Match"},
            {"status": "Missing"}
        ]
        cats = SimilarityMatrix.categorize_matches(match_results)
        self.assertEqual(cats["Strong Match"], 1)
        self.assertEqual(cats["Missing"], 1)

if __name__ == "__main__":
    unittest.main()
