"""Tests for implied probability / overround. Known values by hand."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kelly.odds import (  # noqa: E402
    bookmaker_margin, fair_odds, fair_probabilities_proportional,
    implied_probabilities, overround,
)


class TestOdds(unittest.TestCase):
    def test_fair_book_has_zero_overround(self):
        # 2.00 / 2.00 -> implied 50% + 50% = 100%
        self.assertAlmostEqual(overround([2.0, 2.0]), 0.0)
        self.assertAlmostEqual(bookmaker_margin([2.0, 2.0]), 0.0)
        self.assertEqual(fair_probabilities_proportional([2.0, 2.0]),
                         [0.5, 0.5])

    def test_typical_1x2_market(self):
        odds = [2.10, 3.30, 3.40]
        implied = implied_probabilities(odds)
        self.assertAlmostEqual(implied[0], 1 / 2.10)
        self.assertAlmostEqual(sum(implied), 1.0734, places=3)
        self.assertAlmostEqual(overround(odds), 0.0734, places=3)
        self.assertAlmostEqual(bookmaker_margin(odds),
                               overround(odds) / (1 + overround(odds)))
        fair = fair_probabilities_proportional(odds)
        self.assertAlmostEqual(sum(fair), 1.0)
        # fair odds are longer than book odds (margin removed)
        for fo, o in zip(fair_odds(odds), odds):
            self.assertGreater(fo, o)

    def test_margin_book_191(self):
        # Classic 1.91/1.91: implied sum = 2/1.91 = 104.71% -> ov 4.71%
        self.assertAlmostEqual(overround([1.91, 1.91]), 2 / 1.91 - 1)
        self.assertAlmostEqual(overround([1.91, 1.91]), 0.0471, places=3)

    def test_validation(self):
        with self.assertRaises(ValueError):
            overround([2.0])
        with self.assertRaises(ValueError):
            overround([1.0, 2.0])


if __name__ == "__main__":
    unittest.main()
