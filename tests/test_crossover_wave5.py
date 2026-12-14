"""Ola 5: cuadro (DP exacto, ratings reales citados), cap/impuesto
ilustrativo y CLV (simulación etiquetada)."""
import json
import os
import unittest

from crossover import bracket, cap_tax, clv

DOCS = os.path.join(os.path.dirname(__file__), "..", "docs")


class TestBracket(unittest.TestCase):
    def test_real_ratings_match_exported_elo_json(self):
        with open(os.path.join(DOCS, "data", "elo_volatility.json")) as f:
            players = {p["name"]: p["current"] for p in json.load(f)["players"]}
        for name, rating in bracket.REAL_RATINGS:
            self.assertEqual(rating, players[name], name)

    def test_round_probabilities_sum(self):
        rows = bracket.bracket_probabilities(bracket.default_field())
        for key, total in (("semifinal", 4), ("final", 2), ("title", 1)):
            self.assertAlmostEqual(sum(r[key] for r in rows), total, places=9)

    def test_headline_titles(self):
        rows = bracket.bracket_probabilities(bracket.default_field())
        self.assertAlmostEqual(rows[0]["title"], 0.5355, places=3)  # Sinner
        self.assertAlmostEqual(rows[1]["title"], 0.3188, places=3)  # Alcaraz
        self.assertGreater(rows[0]["title"], rows[1]["title"])
        self.assertGreater(rows[1]["title"], rows[2]["title"])

    def test_equal_ratings_equal_titles(self):
        field = [(f"P{i}", 2000.0) for i in range(8)]
        for r in bracket.bracket_probabilities(field):
            self.assertAlmostEqual(r["title"], 0.125, places=12)

    def test_compression_helps_the_field(self):
        base = bracket.bracket_probabilities(bracket.default_field())
        comp = bracket.bracket_probabilities(
            bracket.default_field(compression=0.7))
        self.assertLess(comp[0]["title"], base[0]["title"])
        self.assertGreater(comp[-1]["title"], base[-1]["title"])

    def test_monte_carlo_agrees_with_exact(self):
        rows = bracket.bracket_probabilities(bracket.default_field())
        mc = bracket.monte_carlo_titles(bracket.default_field(), n=20000)
        for r, m in zip(rows, mc):
            self.assertAlmostEqual(r["title"], m, delta=0.02)


class TestCapTax(unittest.TestCase):
    def test_no_tax_below_threshold(self):
        self.assertEqual(cap_tax.luxury_tax(160, 170, 1.5, 5, 0.5), 0.0)
        self.assertEqual(cap_tax.luxury_tax(170, 170, 1.5, 5, 0.5), 0.0)

    def test_default_headlines(self):
        r = cap_tax.analyze(190, 140, 170, 1.5, 5, 0.5, next_salary=10)
        self.assertEqual(r["tax"], 45.0)
        self.assertEqual(r["total_cost"], 235.0)
        self.assertEqual(r["next_total_cost"], 47.5)
        self.assertAlmostEqual(r["next_marginal_multiplier"], 4.75)

    def test_tax_is_convex_and_repeater_scales(self):
        sweep = cap_tax.sweep([170, 180, 190, 200], 170, 1.5, 5, 0.5)
        deltas = [b["tax"] - a["tax"] for a, b in zip(sweep, sweep[1:])]
        self.assertEqual(deltas, sorted(deltas))  # marginal creciente
        self.assertAlmostEqual(
            cap_tax.luxury_tax(190, 170, 1.5, 5, 0.5, 1.5), 67.5)


class TestClv(unittest.TestCase):
    def test_fair_prob_and_clv_known_values(self):
        self.assertAlmostEqual(clv.fair_prob(1.91, 1.91), 0.5)
        self.assertAlmostEqual(clv.clv(2.10, 0.5), 0.05)
        self.assertAlmostEqual(clv.clv(1.91, 0.5), -0.045)

    def test_positive_clv_still_often_loses_short_run(self):
        sim = clv.simulate_roi(2.10, 0.5, 200)
        self.assertAlmostEqual(sim["ev_per_bet"], 0.05)
        self.assertGreater(sim["p_negative_roi"], 0.20)
        self.assertLess(sim["p_negative_roi"], 0.35)
        self.assertAlmostEqual(sim["roi_median"], 0.05, delta=0.02)

    def test_more_bets_less_chance_of_negative_roi(self):
        p200 = clv.simulate_roi(2.10, 0.5, 200)["p_negative_roi"]
        p1000 = clv.simulate_roi(2.10, 0.5, 1000)["p_negative_roi"]
        self.assertLess(p1000, p200)


if __name__ == "__main__":
    unittest.main()
