"""Tests for the Kelly module. Run: python3 -m unittest discover -s tests -v"""
import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kelly.kelly import (  # noqa: E402
    Mulberry32, edge, estimation_error_table, fractional_kelly,
    growth_rate, implied_probability, kelly_fraction, kelly_fraction_raw,
    simulate, typical_bankroll_multiplier,
)


class TestKnownValues(unittest.TestCase):
    def test_headline_case(self):
        # p=0.55, odds=2.0 -> b=1, f* = (0.55 - 0.45)/1 = 0.10
        self.assertAlmostEqual(kelly_fraction(0.55, 2.0), 0.10, places=12)

    def test_fair_coin_no_bet(self):
        self.assertAlmostEqual(kelly_fraction(0.50, 2.0), 0.0, places=12)

    def test_negative_edge_no_bet(self):
        self.assertLess(kelly_fraction_raw(0.48, 2.0), 0.0)
        self.assertEqual(kelly_fraction(0.48, 2.0), 0.0)

    def test_favourite(self):
        # p=0.65, odds=1.70 -> b=0.70, f*=(0.455-0.35)/0.70=0.15
        self.assertAlmostEqual(kelly_fraction(0.65, 1.70), 0.15, places=12)

    def test_implied_and_edge(self):
        self.assertAlmostEqual(implied_probability(2.0), 0.5)
        self.assertAlmostEqual(implied_probability(1.70), 1 / 1.70)
        self.assertAlmostEqual(edge(0.55, 2.0), 0.10)
        self.assertAlmostEqual(edge(0.50, 2.0), 0.0)

    def test_fractional(self):
        self.assertAlmostEqual(fractional_kelly(0.55, 2.0, 0.5), 0.05)
        self.assertAlmostEqual(fractional_kelly(0.55, 2.0, 0.25), 0.025)
        self.assertEqual(fractional_kelly(0.48, 2.0, 1.0), 0.0)

    def test_growth_maximised_at_kelly(self):
        f_star = kelly_fraction(0.55, 2.0)
        g_star = growth_rate(f_star, 0.55, 2.0)
        for f in (0.0, 0.02, 0.05, 0.08, 0.12, 0.15, 0.20, 0.30):
            self.assertGreaterEqual(g_star, growth_rate(f, 0.55, 2.0))
        self.assertEqual(growth_rate(0.0, 0.55, 2.0), 0.0)
        # g(2 f*) = 0 for even odds: double Kelly grows at rate zero
        self.assertAlmostEqual(growth_rate(0.20, 0.55, 2.0),
                               0.55 * math.log(1.2) + 0.45 * math.log(0.8))
        self.assertEqual(growth_rate(1.0, 0.55, 2.0), -math.inf)

    def test_validation(self):
        for bad in [(0.0, 2.0), (1.0, 2.0), (0.55, 1.0), (0.55, 0.5)]:
            with self.assertRaises(ValueError):
                kelly_fraction(*bad)


class TestMonteCarlo(unittest.TestCase):
    def test_rng_reproducible_and_in_range(self):
        a = [Mulberry32(42).random() for _ in range(1)]
        r1, r2 = Mulberry32(42), Mulberry32(42)
        seq1 = [r1.random() for _ in range(1000)]
        seq2 = [r2.random() for _ in range(1000)]
        self.assertEqual(seq1, seq2)
        self.assertTrue(all(0.0 <= x < 1.0 for x in seq1))
        self.assertAlmostEqual(sum(seq1) / len(seq1), 0.5, delta=0.05)
        self.assertEqual(a[0], seq1[0])

    def test_seeded_simulation_reproducible(self):
        s1, _ = simulate(0.55, 2.0, 0.05, n_paths=200, seed=7)
        s2, _ = simulate(0.55, 2.0, 0.05, n_paths=200, seed=7)
        self.assertEqual(s1, s2)

    def test_zero_fraction_is_flat(self):
        s, paths = simulate(0.55, 2.0, 0.0, n_paths=50, keep_paths=1)
        self.assertEqual(s.median_final, 1000.0)
        self.assertEqual(s.ruin_probability, 0.0)
        self.assertTrue(all(x == 1000.0 for x in paths[0]))

    def test_median_ordering_full_vs_half_vs_double(self):
        # Theory: g(f*) > g(f*/2) > g(2f*) (=~0 at even odds here, so the
        # median path at double Kelly should barely grow / shrink).
        full, _ = simulate(0.55, 2.0, 0.10, n_paths=1000, seed=42)
        half, _ = simulate(0.55, 2.0, 0.05, n_paths=1000, seed=42)
        double, _ = simulate(0.55, 2.0, 0.20, n_paths=1000, seed=42)
        self.assertGreater(full.median_final, half.median_final)
        self.assertGreater(half.median_final, 1000.0)
        self.assertGreater(half.median_final, double.median_final)
        # ...but half Kelly has materially smaller drawdowns than full.
        self.assertLess(half.median_max_drawdown, full.median_max_drawdown)
        # Median tracks the theoretical typical multiplier exp(n g(f)).
        theory = 1000.0 * typical_bankroll_multiplier(0.05, 0.55, 2.0, 250)
        self.assertAlmostEqual(half.median_final / theory, 1.0, delta=0.35)

    def test_ruin_rises_with_fraction(self):
        half, _ = simulate(0.55, 2.0, 0.05, n_paths=1000, seed=42)
        double, _ = simulate(0.55, 2.0, 0.20, n_paths=1000, seed=42)
        self.assertGreater(double.ruin_probability, half.ruin_probability)

    def test_estimation_error_hurts(self):
        rows = estimation_error_table(0.55, 2.0)
        growth = [r["true_growth_rate"] for r in rows]
        self.assertEqual(growth, sorted(growth, reverse=True))
        # Believing 55% when truth is 52%: still positive edge, yet full
        # Kelly staking destroys growth (g < 0). The case for fractional.
        row52 = next(r for r in rows if abs(r["p_true"] - 0.52) < 1e-9)
        self.assertGreater(row52["true_edge"], 0)
        self.assertLess(row52["true_growth_rate"], 0)


if __name__ == "__main__":
    unittest.main()
