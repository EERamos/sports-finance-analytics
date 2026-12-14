"""Ola 6: diversificación Elo (real derivado), EV de premio (ilustrativo),
cobertura de equipos (ilustrativo), índice maestro y glosario."""
import json
import os
import unittest

from crossover import elo_portfolio, prize_ev, team_hedge

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloPortfolio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(DOCS, "data", "elo_correlation.json")) as f:
            cls.data = json.load(f)

    def test_exported_headlines(self):
        d = self.data
        self.assertEqual(len(d["players"]), 6)
        self.assertEqual(len(d["pairs"]), 15)
        self.assertAlmostEqual(d["mean_corr"], -0.039, places=3)
        self.assertAlmostEqual(d["median_corr"], -0.021, places=3)
        self.assertAlmostEqual(d["avg_individual_sd"], 36.3, places=1)
        self.assertAlmostEqual(d["basket_sd_pairwise"], 13.6, places=1)
        self.assertLess(d["basket_sd_pairwise"], d["avg_individual_sd"] / 2)

    def test_pair_ns_declared_and_bounded(self):
        ns = [p["n"] for p in self.data["pairs"]]
        self.assertEqual(min(ns), 14)
        self.assertEqual(max(ns), 52)
        for p in self.data["pairs"]:
            self.assertGreaterEqual(p["corr"], -1)
            self.assertLessEqual(p["corr"], 1)

    def test_monthly_changes_skip_gaps(self):
        pts = [["2024-01", 1500], ["2024-02", 1520], ["2024-04", 1600]]
        self.assertEqual(elo_portfolio.monthly_changes(pts), {"2024-02": 20})
        pts2 = [["2024-12", 1500], ["2025-01", 1490]]
        self.assertEqual(elo_portfolio.monthly_changes(pts2), {"2025-01": -10})

    def test_symmetric_basket_limits(self):
        self.assertAlmostEqual(
            elo_portfolio.symmetric_basket_sd(36, 6, 1.0), 36.0)
        self.assertAlmostEqual(
            elo_portfolio.symmetric_basket_sd(36, 4, 0.0), 18.0)
        self.assertLess(elo_portfolio.symmetric_basket_sd(36, 30, 0.0),
                        elo_portfolio.symmetric_basket_sd(36, 6, 0.0))


class TestPrizeEv(unittest.TestCase):
    def test_ev_sums_to_pool(self):
        for pool, champ in ((100, 0.40), (250, 0.60), (10, 0.15)):
            rows = prize_ev.analyze(pool=pool, champion_share=champ)
            self.assertAlmostEqual(sum(r["ev"] for r in rows), pool, places=9)

    def test_default_headlines(self):
        rows = prize_ev.analyze()
        self.assertAlmostEqual(rows[0]["ev"], 28.23, places=2)   # Sinner
        self.assertAlmostEqual(rows[1]["ev"], 22.54, places=2)   # Alcaraz
        self.assertAlmostEqual(rows[0]["sd"], 13.27, places=2)
        evs = [r["ev"] for r in rows]
        self.assertEqual(evs, sorted(evs, reverse=True))

    def test_winner_take_all_and_equal_split(self):
        rows = prize_ev.analyze(champion_share=1.0)
        self.assertAlmostEqual(rows[0]["ev"], 100 * rows[0]["title"], places=9)
        flat = prize_ev.prize_ev(
            [{"name": "x", "title": .5, "final": .8, "semifinal": .9}],
            pool=80, split={k: 0.125 for k in
                            ("champion", "finalist", "semifinalist",
                             "quarterfinalist")})
        self.assertAlmostEqual(flat[0]["ev"], 10.0)
        self.assertAlmostEqual(flat[0]["sd"], 0.0)

    def test_compression_flattens_ev(self):
        base = prize_ev.analyze()
        comp = prize_ev.analyze(compression=0.6)
        self.assertLess(comp[0]["ev"], base[0]["ev"])
        self.assertGreater(comp[-1]["ev"], base[-1]["ev"])


class TestTeamHedge(unittest.TestCase):
    def test_default_headlines(self):
        r = team_hedge.analyze(0.35, 40, 30, 0.85, 0.10, 0.25,
                               base_revenue=200)
        self.assertAlmostEqual(r["sd_unhedged"], 19.08, places=2)
        self.assertAlmostEqual(r["sd_hedged"], 12.75, places=2)
        self.assertAlmostEqual(r["premium"], 13.59, places=2)
        self.assertAlmostEqual(r["expected_cost"], 2.72, places=2)
        self.assertAlmostEqual(r["h_star"], 29.53, places=2)

    def test_perfect_hedge_kills_variance(self):
        r = team_hedge.analyze(0.35, 40, 40, 1.0, 0.0, 0.25,
                               base_revenue=200)
        self.assertAlmostEqual(r["sd_hedged"], 0.0, places=9)
        self.assertAlmostEqual(r["h_star"], 40.0)
        self.assertAlmostEqual(r["expected_cost"], 0.25 * 0.35 * 40)

    def test_useless_trigger_hedges_nothing(self):
        # Disparador independiente de la pérdida (a=b): H* = 0.
        r = team_hedge.analyze(0.35, 40, 30, 0.5, 0.5, 0.25,
                               base_revenue=200)
        self.assertAlmostEqual(r["h_star"], 0.0, places=9)
        self.assertGreater(r["sd_hedged"], r["sd_unhedged"])  # solo añade ruido

    def test_basis_risk_leaves_residual(self):
        perfect = team_hedge.analyze(0.35, 40, 40, 1.0, 0.0, 0.0, 200)
        basis = team_hedge.analyze(0.35, 40, 40, 0.85, 0.10, 0.0, 200)
        self.assertGreater(basis["sd_hedged"], perfect["sd_hedged"])
        self.assertAlmostEqual(basis["expected_cost"], 0.0)  # prima justa


class TestCatalogAndGlossary(unittest.TestCase):
    def test_catalog_covers_waves_1_to_10_honestly(self):
        with open(os.path.join(DOCS, "catalog.js"), encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)  # ola 27: 261
        self.assertEqual({e["w"] for e in catalog}, {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96})
        self.assertEqual({e["r"] for e in catalog},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in catalog:
            if e["w"] >= 3 and e["s"] not in ("Planeado", "Bloqueado"):
                self.assertIn("en curso", e["s"].lower(), e["t"])
            if e["w"] <= 2 and e["s"] not in ("Planeado", "Bloqueado"):
                self.assertTrue(e["s"].startswith("Publicado"), e["t"])

    def test_glossary_terms_and_links(self):
        with open(os.path.join(DOCS, "glosario.html"), encoding="utf-8") as f:
            html = f.read()
        self.assertGreaterEqual(html.count('class="gloss-item"'), 30)
        for term in ("Kelly", "Elo", "CLV", "riesgo de base", "xG"):
            self.assertIn(term, html)


if __name__ == "__main__":
    unittest.main()
