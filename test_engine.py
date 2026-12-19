import unittest
from engine import analyze


class PracticeTests(unittest.TestCase):
    def test_phrases(self):
        r = analyze([], "Cross-validation compares loss on training data with pruning.", "Machine learning")
        self.assertEqual(r['metrics']['Coverage'], '4/4')

    def test_ignore_substrings(self):
        self.assertEqual(analyze([], 'I reviewed disclosure notices yesterday', 'Machine learning')['metrics']['Coverage'], '0/4')

    def test_too_short(self):
        with self.assertRaises(ValueError):
            analyze([], '', 'Backend')
