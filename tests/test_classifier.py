import sys
import unittest
sys.path.insert(0, "scripts")

from classify_commit import classify

class ClassifierTests(unittest.TestCase):
    def test_all_prefixes(self):
        cases = {
            "whack": "new feature",
            "unbreak": "fix bug",
            "polish": "button style",
            "brainwave": "tensorflow model",
            "experiment": "prototype experiment",
            "blueprint": "architecture refactor",
            "scribble": "readme documentation",
            "tune": "cache optimize",
            "checkpoint": "pytest assert"
        }
        for expected, change in cases.items():
            with self.subTest(prefix=expected):
                self.assertEqual(classify("", change), expected)

if __name__ == "__main__":
    unittest.main()
