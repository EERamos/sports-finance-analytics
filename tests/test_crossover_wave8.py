"""Ola 8: Elo vs mercado (educación, sin cuotas reales), diseño de
formatos (simulación sobre Elo real citado + comodines ilustrativos),
capital humano (VPN ilustrativo), catálogo 62."""
import json
import os
import unittest

from crossover import elo_market, human_capital, tournament_format
from crossover.bracket import bracket_probabilities, default_field

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloMarket(unittest.TestCase):
    def test_default_headlines(self):
        r = elo_market.analyze()
        self.assertAlmostEqual(r["p_model"], 0.640, places=3)
        self.assertAlmostEqual(r["p_market"], 0.582, places=3)
        self.assertAlmostEqual(r["roi_if_model_true"], 0.056, places=3)
        self.assertAlmostEqual(r["roi_if_market_true"], -0.039, places=3)
        self.assertAlmostEqual(r["w_star"], 0.412, places=3)
        # La mezcla con w* empata exactamente contra la cuota.
        mix = r["w_star"] * r["p_model"] + (1 - r["w_star"]) * r["p_market"]
        self.assertAlmostEqual(mix, r["breakeven"], places=12)

    def test_agreement_means_no_edge(self):
        # Cuotas justas para el Elo: p_mercado = p_modelo, ROI = -margen.
        r = elo_market.analyze(elo_diff=0, odds_a=1.91, odds_b=1.91)
        self.assertAlmostEqual(r["p_model"], 0.5)
        self.assertAlmostEqual(r["p_market"], 0.5)
        self.assertLess(r["roi_if_market_true"], 0)
        self.assertIsNone(r["w_star"])

    def test_brier_rewards_whoever_is_right(self):
        r = elo_market.analyze()
        self.assertLess(r["brier_model_if_model_true"],
                        r["brier_market_if_model_true"])
        self.assertLess(r["brier_market_if_market_true"],
                        r["brier_model_if_market_true"])


class TestTournamentFormat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = tournament_format.simulate()

    def test_format_headlines(self):
        self.assertAlmostEqual(self.r["single"]["p_best"], 0.532, places=3)
        self.assertAlmostEqual(self.r["best_of_3"]["p_best"], 0.646, places=3)
        self.assertAlmostEqual(self.r["groups"]["p_best"], 0.535, places=3)
        self.assertAlmostEqual(self.r["round_robin"]["p_best"], 0.699,
                               places=3)
        for v in self.r.values():
            self.assertAlmostEqual(sum(v["title_probs"]), 1.0, places=9)

    def test_single_matches_exact_dp(self):
        exact = bracket_probabilities(default_field())
        for sim_p, row in zip(self.r["single"]["title_probs"], exact):
            self.assertAlmostEqual(sim_p, row["title"], delta=0.01)

    def test_more_matches_more_merit(self):
        order = ["single", "groups", "best_of_3", "round_robin"]
        best = [self.r[k]["p_best"] for k in order]
        self.assertEqual(best, sorted(best))
        self.assertAlmostEqual(
            tournament_format.expected_matches_best_of_3(), 16.3, places=1)
        self.assertAlmostEqual(tournament_format.series_prob(0.5), 0.5)
        self.assertGreater(tournament_format.series_prob(0.64), 0.64)

    def test_compression_flattens(self):
        flat = tournament_format.simulate(compression=0.7)
        for k in self.r:
            self.assertLess(flat[k]["p_best"], self.r[k]["p_best"])


class TestHumanCapital(unittest.TestCase):
    def test_default_headlines(self):
        r = human_capital.analyze()
        self.assertAlmostEqual(r["pv_total"], 21.3, places=1)
        self.assertAlmostEqual(r["nominal_expected"], 31.4, places=1)
        self.assertAlmostEqual(r["hazard_cost"], 3.6, places=1)
        self.assertAlmostEqual(r["share_first5"], 0.46, places=2)
        self.assertAlmostEqual(r["p_survive_career"], 0.694, places=3)
        self.assertAlmostEqual(r["duration"], 5.1, places=1)

    def test_identities(self):
        # g = r y sin riesgo: cada año vale el salario inicial en VP.
        r = human_capital.analyze(hazard=0.0)
        self.assertAlmostEqual(r["pv_no_hazard"], 24.0, places=9)
        self.assertAlmostEqual(r["pv_career"], 24.0, places=9)
        self.assertAlmostEqual(r["hazard_cost"], 0.0, places=9)
        worse = human_capital.analyze(hazard=0.10)
        self.assertLess(worse["pv_career"],
                        human_capital.analyze()["pv_career"])
        self.assertLess(worse["duration"],
                        human_capital.analyze()["duration"])


class TestCatalogWave8(unittest.TestCase):
    def test_wave8_entries_en_curso(self):
        with open(os.path.join(DOCS, "catalog.js"), encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)  # ola 27: 261
        w8 = [e for e in catalog if e["w"] == 8]
        self.assertEqual(len(w8), 5)
        self.assertEqual({e["r"] for e in w8},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w8:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"), encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#eficiencia", "#formato", "#capital-humano"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertIn(f'href="{anchor}"', html)  # TOC + ruta guiada
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        with open(os.path.join(DOCS, "glosario.html"), encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
