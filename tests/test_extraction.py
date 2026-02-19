import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from extraction.rule_extractor import RuleExtractor  # type: ignore
from extraction.ner_model import NERModel  # type: ignore

from typing import ClassVar

class TestExtraction(unittest.TestCase):
    ner_model: ClassVar[NERModel]
    nlp: ClassVar[object]
    extractor: ClassVar[RuleExtractor]

    @classmethod
    def setUpClass(cls):
        # Load model once for speed
        cls.ner_model = NERModel()
        cls.nlp = cls.ner_model.get_nlp()
        cls.extractor = RuleExtractor(cls.nlp)

    def test_skill_extraction(self):
        text = "I have experience in Python and machine learning."
        skills = self.extractor.extract_skills(text)
        # Skills are normalized to lower case in matcher but returned as text, check logic
        # My implementation returns the span text. "Python" and "machine learning" should be found.
        self.assertIn("Python", skills)
        # "Machine Learning" might be matched case-insensitively but returned as found in text
        # If "machine learning" is in text, it should be extracted.
        
        # Checking if "machine learning" is in the skills list (case sensitive match from text)
        found = any(s.lower() == "machine learning" for s in skills)
        self.assertTrue(found)

if __name__ == "__main__":
    unittest.main()
