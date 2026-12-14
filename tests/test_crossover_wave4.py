import json
import math
import os
import unittest

from crossover import elo_price, insurance, scoring

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestScoring(unittest.TestCase):
    def test_known_values(self):
        self.assertEqual(scoring.brier(0.5, 1), 0.25)
        self.assertAlmostEqual(scoring.log_loss(0.99, 0), -math.log(0.01))
        self.assertAlmostEqual(scoring.log_loss(0.5, 1), math.log(2))

    def test_properness_minimum_at_truth(self):
        for q in (0.2, 0.5, 0.65, 0.9):
            for p in (0.05, 0.3, 0.5, 0.85, 0.99):
                self.assertLessEqual(scoring.expected_brier(q, q),
                                     scoring.expected_brier(q, p) + 1e-12)
                self.assertLessEqual(scoring.expected_log_loss(q, q),
                                     scoring.expected_log_loss(q, p) + 1e-12)

    def test_overconfidence_costs_more_than_under(self):
        q = 0.65
        over = scoring.expected_log_loss(q, 0.85) - scoring.expected_log_loss(q, q)
        under = scoring.expected_log_loss(q, 0.45) - scoring.expected_log_loss(q, q)
        self.assertGreater(over, under)

    def test_tennis_validation_beats_coin_flip(self):
        v = scoring.TENNIS_VALIDATION
        self.assertLess(v["brier"], 0.25)
        self.assertLess(v["log_loss"], math.log(2))
        self.assertGreater(v["favorite_accuracy"],
                           v["ranking_baseline_accuracy"])


class TestEloPrice(unittest.TestCase):
    def test_known_probs(self):
        self.assertAlmostEqual(elo_price.win_prob(1500, 1500), 0.5)
        self.assertAlmostEqual(elo_price.win_prob(1900, 1500), 10 / 11)
        self.assertAlmostEqual(elo_price.win_prob(2249.6, 2171.7), 0.6103, places=3)

    def test_update_asymmetry(self):
        p = elo_price.win_prob(1700, 1500)
        win = elo_price.update(1700, p, 1) - 1700
        loss = elo_price.update(1700, p, 0) - 1700
        self.assertGreater(abs(loss), win)
        self.assertAlmostEqual(win - loss, 32.0)

    def test_exported_volatility_matches_site_json(self):
        with open(os.path.join(ROOT, "docs/data/elo_volatility.json")) as f:
            data = json.load(f)
        self.assertIn("CC BY-NC-SA", data["license"])
        by_name = {p["name"]: p for p in data["players"]}
        self.assertEqual(by_name["Jannik Sinner"]["current"], 2249.6)
        self.assertEqual(by_name["Jannik Sinner"]["sd_monthly_change"], 31.4)
        self.assertEqual(by_name["Novak Djokovic"]["max_drawdown_monthly"], 245.1)
        for p in data["players"]:
            self.assertGreater(p["sd_monthly_change"], 0)
            self.assertGreaterEqual(p["max_drawdown_monthly"], p["below_peak"])


class TestInsurance(unittest.TestCase):
    def test_ruin_prob_compounds(self):
        self.assertAlmostEqual(insurance.career_ruin_prob(0.03, 12),
                               1 - 0.97 ** 12)
        self.assertAlmostEqual(insurance.career_ruin_prob(0.03, 12), 0.306, places=3)
        self.assertEqual(insurance.career_ruin_prob(0.0, 12), 0.0)

    def test_defaults_headline(self):
        r = insurance.analyze(0.03, 12, 50.0, 0.8, 0.75, 0.3, 2.0, base_wealth=5.0)
        self.assertAlmostEqual(r["fair_premium"], 9.18, places=2)
        self.assertAlmostEqual(r["premium"], 11.94, places=2)
        self.assertGreater(r["ce_gain"], 0)
        self.assertGreater(r["max_premium"], r["premium"])

    def test_risk_neutral_never_pays_loading(self):
        r = insurance.analyze(0.03, 12, 50.0, 0.8, 0.75, 0.3, 0.0, base_wealth=5.0)
        self.assertLess(r["ce_gain"], 0)
        self.assertAlmostEqual(r["max_premium"], r["fair_premium"], places=4)

    def test_more_outside_wealth_less_value(self):
        poor = insurance.analyze(0.03, 12, 50.0, 0.8, 0.75, 0.3, 2.0, base_wealth=0.0)
        rich = insurance.analyze(0.03, 12, 50.0, 0.8, 0.75, 0.3, 2.0, base_wealth=100.0)
        self.assertGreater(poor["ce_gain"], rich["ce_gain"])


if __name__ == "__main__":
    unittest.main()
