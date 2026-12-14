"""Tests for calibration simulation + CSV loader (education only).

Ground truth is known by construction, so these are exact-direction tests:
no bias + no margin must calibrate; alpha<1 must overprice longshots.
"""
import csv
import tempfile
import unittest
from pathlib import Path

from calibration import (
    bookmaker_implied, load_matches_csv, simulate, true_probabilities,
)


class TestTrueProbabilities(unittest.TestCase):
    def test_sums_to_one_and_home_advantage(self):
        for d in (-3.0, -1.0, 0.0, 1.0, 3.0):
            p = true_probabilities(d)
            self.assertAlmostEqual(sum(p), 1.0, places=12)
            self.assertTrue(all(0.0 < x < 1.0 for x in p))
        home, draw, away = true_probabilities(0.0)
        self.assertGreater(home, away)          # home advantage at d=0
        self.assertGreater(draw, true_probabilities(3.0)[1])  # draws fade


class TestBookmakerImplied(unittest.TestCase):
    def test_no_bias_no_margin_is_identity(self):
        p = (0.5, 0.3, 0.2)
        self.assertEqual(bookmaker_implied(p, 1.0, 0.0), [0.5, 0.3, 0.2])

    def test_margin_is_overround(self):
        q = bookmaker_implied((0.5, 0.3, 0.2), 1.0, 0.05)
        self.assertAlmostEqual(sum(q), 1.05, places=12)

    def test_alpha_below_one_inflates_longshot(self):
        p = (0.80, 0.15, 0.05)
        q = bookmaker_implied(p, 0.90, 0.0)
        self.assertGreater(q[2], p[2])   # longshot overpriced
        self.assertLess(q[0], p[0])      # favourite underpriced

    def test_validation(self):
        with self.assertRaises(ValueError):
            bookmaker_implied((0.5, 0.5), 0.0, 0.05)
        with self.assertRaises(ValueError):
            bookmaker_implied((0.5, 0.5), 0.9, -0.01)


class TestSimulation(unittest.TestCase):
    def test_reproducible(self):
        a = simulate(2000, 0.90, 0.05, seed=42)
        b = simulate(2000, 0.90, 0.05, seed=42)
        self.assertEqual(a, b)

    def test_fair_book_calibrates(self):
        # alpha=1, margin=0: implied == truth, buckets on the diagonal
        # (seeded, so this is a fixed draw; tolerance is sampling noise).
        r = simulate(20000, 1.0, 0.0, seed=42)
        self.assertAlmostEqual(r.mean_overround, 0.0, delta=0.001)  # 0.99 cap truncates extremes
        for b in r.buckets_raw:
            if b.n >= 1000:
                self.assertAlmostEqual(b.realized, b.mean_pred, delta=0.02)
        self.assertAlmostEqual(r.roi_flat_all, 0.0, delta=0.02)

    def test_favourite_longshot_bias_direction(self):
        r = simulate(20000, 0.90, 0.05, seed=42)
        self.assertAlmostEqual(r.mean_overround, 0.05, delta=0.001)  # cap, see above
        fair = {round(b.lo, 2): b for b in r.buckets_fair}
        # Even after proportional margin removal: longshots happen LESS
        # often than priced, favourites MORE often than priced.
        self.assertLess(fair[0.0].realized, fair[0.0].mean_pred)
        self.assertLess(fair[0.05].realized, fair[0.05].mean_pred)
        self.assertGreater(fair[0.70].realized, fair[0.70].mean_pred)
        # Flat-stake ROI: longshots lose far more than favourites.
        self.assertLess(fair[0.0].roi_flat, -0.20)
        self.assertGreater(fair[0.70].roi_flat, fair[0.0].roi_flat)

    def test_bucket_counts_cover_all_rows(self):
        r = simulate(5000, 0.90, 0.05, seed=7)
        self.assertEqual(sum(b.n for b in r.buckets_raw), 15000)
        self.assertEqual(sum(b.n for b in r.buckets_fair), 15000)
        # Exactly one winner per match: realized counts sum to n_matches.
        wins = sum(b.n * b.realized for b in r.buckets_raw)
        self.assertAlmostEqual(wins, 5000, places=6)


class TestCsvLoader(unittest.TestCase):
    def _write(self, rows, header=("odds_home", "odds_draw", "odds_away", "result")):
        fh = tempfile.NamedTemporaryFile(
            "w", suffix=".csv", newline="", delete=False)
        with fh:
            w = csv.writer(fh)
            w.writerow(header)
            w.writerows(rows)
        self.addCleanup(Path(fh.name).unlink)
        return fh.name

    def test_synthetic_csv_exact_numbers(self):
        # Synthetic fixture (not real data): 4 identical matches, home wins 2.
        path = self._write([(2.0, 4.0, 4.0, "H"), (2.0, 4.0, 4.0, "H"),
                            (2.0, 4.0, 4.0, "D"), (2.0, 4.0, 4.0, "A")])
        r = load_matches_csv(path)
        self.assertEqual(r.n_matches, 4)
        self.assertAlmostEqual(r.mean_overround, 0.0, places=12)  # .5+.25+.25
        home_bucket = [b for b in r.buckets_raw if b.lo == 0.50][0]
        self.assertEqual(home_bucket.n, 4)
        self.assertAlmostEqual(home_bucket.realized, 0.5, places=12)
        self.assertAlmostEqual(home_bucket.roi_flat, 0.0, places=12)

    def test_skips_bad_rows_and_rejects_bad_header(self):
        path = self._write([(2.0, 4.0, 4.0, "H"), ("", "", "", "H"),
                            (1.0, 4.0, 4.0, "D"), (2.0, 4.0, 4.0, "X")])
        self.assertEqual(load_matches_csv(path).n_matches, 1)
        bad = self._write([(2.0, "H")], header=("odds", "result"))
        with self.assertRaises(ValueError):
            load_matches_csv(bad)


if __name__ == "__main__":
    unittest.main()
