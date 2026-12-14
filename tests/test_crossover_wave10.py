"""Ola 10: torneo de predicción (simulación), patrocinio como opción
(ilustrativo), paridad NFL real derivada (nflverse), catálogo 72,
glosario 49."""
import json
import os
import unittest

from crossover import endorsement, league_parity, prediction_tournament

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestPredictionTournament(unittest.TestCase):
    def test_short_tournament_rewards_extremity(self):
        r10 = prediction_tournament.simulate(n_questions=10)
        # Peor score medio del campo, pero gana más que el hábil.
        self.assertGreater(r10["mean_score_extreme"],
                           r10["mean_score_skilled"])
        self.assertAlmostEqual(r10["p_win_extreme"], 0.101, places=3)
        self.assertAlmostEqual(r10["p_win_skilled"], 0.027, places=3)
        self.assertGreater(r10["p_win_extreme"], r10["p_win_skilled"])

    def test_long_tournament_rewards_skill(self):
        r100 = prediction_tournament.simulate(n_questions=100)
        self.assertAlmostEqual(r100["p_win_skilled"], 0.265, places=3)
        self.assertAlmostEqual(r100["p_win_extreme"], 0.011, places=3)
        total = (r100["p_win_skilled"] + r100["p_win_extreme"]
                 + 10 * r100["p_win_weak_each"])
        self.assertAlmostEqual(total, 1.0, places=9)

    def test_log_punishes_false_certainty_in_mean(self):
        brier = prediction_tournament.simulate(n_questions=30)
        log = prediction_tournament.simulate(n_questions=30, rule="log")
        gap_b = (brier["mean_score_extreme"]
                 - brier["mean_score_skilled"])
        gap_l = log["mean_score_extreme"] - log["mean_score_skilled"]
        self.assertGreater(gap_l, gap_b)
        with self.assertRaises(ValueError):
            prediction_tournament.simulate(rule="accuracy")


class TestEndorsement(unittest.TestCase):
    def test_default_headlines(self):
        r = endorsement.analyze()
        self.assertAlmostEqual(r["pv_total"], 6.53, places=2)
        self.assertAlmostEqual(r["pv_base"], 4.67, places=2)
        self.assertAlmostEqual(r["option_share"], 0.285, places=3)
        self.assertAlmostEqual(r["p_bonus_pays"], 0.418, places=3)
        self.assertEqual(r["breakeven_index"], 160.0)
        self.assertEqual(r["nominal_base"], 6.0)

    def test_volatility_and_hazard(self):
        lo = endorsement.analyze(vol=0.15)
        hi = endorsement.analyze(vol=0.60)
        self.assertLess(lo["pv_total"], hi["pv_total"])
        self.assertAlmostEqual(hi["pv_total"], 7.63, places=2)
        # Sin riesgo de corte ni descuento, la base es su nominal.
        clean = endorsement.analyze(hazard=0.0, discount=0.0)
        self.assertAlmostEqual(clean["pv_base"], 6.0, places=9)
        self.assertLess(endorsement.analyze(hazard=0.20)["pv_total"],
                        endorsement.analyze()["pv_total"])
        with self.assertRaises(ValueError):
            endorsement.analyze(vol=0)


class TestLeagueParity(unittest.TestCase):
    def test_real_seasons_match_exported_json(self):
        with open(os.path.join(DOCS, "data", "nfl_parity.json"),
                  encoding="utf-8") as f:
            payload = json.load(f)
        self.assertIn("nflverse", payload["source"])
        self.assertEqual(len(payload["seasons"]), 5)
        for real, row in zip(league_parity.REAL_SEASONS,
                             payload["seasons"]):
            self.assertEqual(real["season"], row["season"])
            self.assertEqual(real["games"], row["games"])
            self.assertEqual(real["ties"], row["ties"])
            self.assertAlmostEqual(real["noll_scully"],
                                   row["noll_scully"], places=3)
            self.assertAlmostEqual(real["gini_wins"], row["gini_wins"],
                                   places=3)
            self.assertEqual(len(row["win_totals"]), 32)
            self.assertAlmostEqual(sum(row["win_totals"].values()),
                                   row["games"], places=9)

    def test_metrics_identities(self):
        # Todos iguales: SD 0, Gini 0, NS 0.
        eq = league_parity.parity_metrics([8.5] * 32, [17] * 32)
        self.assertEqual(eq["sd_winpct"], 0.0)
        self.assertEqual(eq["gini_wins"], 0.0)
        self.assertAlmostEqual(eq["ideal_sd"], 0.5 / 17 ** 0.5, places=12)
        ns = [r["noll_scully"] for r in league_parity.REAL_SEASONS]
        self.assertAlmostEqual(min(ns), 1.312, places=3)
        self.assertAlmostEqual(max(ns), 1.770, places=3)


class TestCatalogWave10(unittest.TestCase):
    def test_wave10_entries_en_curso(self):
        with open(os.path.join(DOCS, "catalog.js"), encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        w10 = [e for e in catalog if e["w"] == 10]
        self.assertEqual(len(w10), 5)
        self.assertEqual({e["r"] for e in w10},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w10:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"), encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#torneo-prediccion", "#patrocinio", "#paridad"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>9</option><option>10</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
