"""Ola 7: momentum/reversión Elo (real derivado), subastas (simulación
etiquetada), derechos de medios (metodología ilustrativa), catálogo."""
import json
import os
import unittest

from crossover import auction, elo_momentum, media_rights

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloMomentum(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(DOCS, "data", "elo_momentum.json")) as f:
            cls.data = json.load(f)

    def test_exported_headlines(self):
        w1, w3 = self.data["windows"]["1"], self.data["windows"]["3"]
        self.assertEqual((w1["n"], w3["n"]), (197, 75))
        self.assertAlmostEqual(w1["corr"], -0.017, places=3)   # ni momentum
        self.assertAlmostEqual(w3["corr"], -0.263, places=3)   # reversión
        self.assertAlmostEqual(w3["slope"], -0.261, places=3)
        b = self.data["buckets_k3"]
        self.assertAlmostEqual(b["past_gt_50"]["mean_next"], -10.0, places=1)
        self.assertAlmostEqual(b["past_lt_-50"]["mean_next"], 49.3, places=1)
        self.assertEqual(sum(v["n"] for v in b.values()), 75)

    def test_loo_stays_negative(self):
        loo = self.data["loo_k3_corr"]
        self.assertEqual(len(loo), 6)
        self.assertTrue(all(v < 0 for v in loo.values()))
        self.assertAlmostEqual(min(loo.values()), -0.497, places=3)
        self.assertAlmostEqual(max(loo.values()), -0.133, places=3)

    def test_window_pairs_skip_gaps(self):
        pts = [["2024-01", 1500], ["2024-02", 1520], ["2024-03", 1510],
               ["2024-05", 1600]]
        self.assertEqual(elo_momentum.window_pairs(pts, 1), [(20, -10)])

    def test_predict_line(self):
        w3 = {"intercept": 27.905, "slope": -0.261}
        self.assertAlmostEqual(elo_momentum.predict_next_3m(100, w3), 1.805,
                               places=3)
        self.assertGreater(elo_momentum.predict_next_3m(-100, w3),
                           elo_momentum.predict_next_3m(100, w3))


class TestAuction(unittest.TestCase):
    def test_equilibrium_bid_and_surplus(self):
        self.assertAlmostEqual(auction.optimal_bid(80, 8), 70.0)
        self.assertAlmostEqual(auction.optimal_bid(80, 2), 40.0)
        naive = auction.analyze_private(80, 8, 0.0)
        self.assertAlmostEqual(naive["expected_surplus"], 0.0, places=9)
        self.assertAlmostEqual(naive["p_win"], 0.534, places=3)
        opt = auction.analyze_private(80, 8, 0.125)
        self.assertAlmostEqual(opt["expected_surplus"], 2.097, places=3)
        self.assertGreater(opt["expected_surplus"],
                           naive["expected_surplus"])

    def test_more_bidders_less_shading(self):
        shades = [1 / n for n in (2, 4, 8, 20)]
        self.assertEqual(shades, sorted(shades, reverse=True))
        for n in (2, 8, 20):
            r = auction.analyze_private(60, n, 1 / n)
            self.assertAlmostEqual(r["bid"], r["optimal_bid"], places=9)

    def test_winners_curse_seeded(self):
        naive = auction.simulate_winners_curse(shade=0.0)
        self.assertAlmostEqual(naive["p_win"], 0.1282, places=4)
        self.assertAlmostEqual(naive["mean_profit_if_win"], -15.58, places=2)
        shaded = auction.simulate_winners_curse(shade=15.0)
        self.assertLess(shaded["p_win"], naive["p_win"])
        self.assertGreater(shaded["mean_profit_if_win"],
                           naive["mean_profit_if_win"])


class TestMediaRights(unittest.TestCase):
    def test_default_headlines(self):
        r = media_rights.analyze()
        self.assertAlmostEqual(r["pv_cycle"], 559.8, places=1)
        self.assertAlmostEqual(r["nominal_total"], 680.2, places=1)
        self.assertAlmostEqual(r["share_from_renewal"], 0.511, places=3)
        self.assertAlmostEqual(r["flat_equivalent"], 112.1, places=1)

    def test_identities(self):
        flat = media_rights.analyze(growth=0.0, discount=0.0)
        self.assertAlmostEqual(flat["pv_cycle"], 600.0)
        self.assertAlmostEqual(flat["flat_equivalent"], 100.0)
        down = media_rights.analyze(growth=-0.03)
        self.assertLess(down["pv_cycle"], media_rights.analyze()["pv_cycle"])
        # PV de la anualidad plana equivalente = PV del ciclo
        r = media_rights.analyze()
        self.assertAlmostEqual(
            media_rights.present_value(r["flat_equivalent"], 0.0, 0.08, 6),
            r["pv_cycle"], places=9)

    def test_implied_growth_inverts(self):
        price = media_rights.present_value(100, 0.05, 0.08, 6)
        self.assertAlmostEqual(
            media_rights.implied_growth(price, 100, 0.08, 6), 0.05, places=6)
        self.assertIsNone(media_rights.implied_growth(10**6, 100, 0.08, 6))


class TestCatalogWave7(unittest.TestCase):
    def test_wave7_entries_en_curso(self):
        with open(os.path.join(DOCS, "catalog.js"), encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)  # ola 27: 261
        w7 = [e for e in catalog if e["w"] == 7]
        self.assertEqual(len(w7), 5)
        self.assertEqual({e["r"] for e in w7},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w7:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"), encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#momentum", "#subasta", "#medios"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertIn(f'href="{anchor}"', html)  # TOC + ruta guiada
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)


if __name__ == "__main__":
    unittest.main()
