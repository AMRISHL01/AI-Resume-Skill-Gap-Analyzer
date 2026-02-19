import unittest
import os
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from parser.txt_parser import TxtParser  # type: ignore
from preprocessing.cleaner import TextCleaner  # type: ignore

class TestParser(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_sample.txt"
        with open(self.test_file, "w", encoding="utf-8") as f:
            f.write("This is a sample resume.\n\tSkills: Python, Java.")

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_txt_parser(self):
        parser = TxtParser(file_path=self.test_file)
        text = parser.extract_text()
        self.assertIn("sample resume", text)

    def test_cleaner(self):
        raw_text = "Hello   World\n\t"
        cleaned = TextCleaner.clean_text(raw_text)
        self.assertEqual(cleaned, "Hello World")

if __name__ == "__main__":
    unittest.main()
