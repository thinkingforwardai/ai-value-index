import itertools
import json
import unittest
from pathlib import Path
from ai_value_index import FIELDS, WEIGHTS, score


class IndexTests(unittest.TestCase):
    def test_published_method(self):
        method = json.loads(Path(__file__).with_name("method.json").read_text())
        self.assertEqual(list(FIELDS), method["fields"])
        self.assertEqual(list(WEIGHTS), method["weights"])
        self.assertEqual(sum(WEIGHTS), 100)

    def test_every_combination(self):
        for inputs in itertools.product((1, 2, 3), repeat=6):
            a, b, c, d, e, f = inputs
            expected = 50 + 15*(a-2) + 7.5*(c+d-b-e) + 5*(f-2)
            result = score(dict(zip(FIELDS, inputs)))
            self.assertEqual(result.score, expected)
            self.assertEqual(result.score, sum(result.contributions.values()))
            self.assertTrue(0 <= result.score <= 100)

    def test_invalid_ratings(self):
        row = dict.fromkeys(FIELDS, 2)
        for value in [False, 1.5, 0, 4, "3", None]:
            with self.assertRaises(ValueError):
                score({**row, FIELDS[0]: value})
        for invalid in [{}, {**row, "unknown": 2}]:
            with self.assertRaises(ValueError):
                score(invalid)
