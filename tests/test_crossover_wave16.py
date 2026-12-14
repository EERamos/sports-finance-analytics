"""Ola 16: leverage WP (NFL real + modelo martingala), Kelly en
longshots (simulación), decaimiento del rating (ATP real fuera de
muestra), portafolio de equipos (ilustrativo), catálogo 130,
glosario 83. Integración: finanzas 13 y deporte 15 con títulos
reales; finanzas 14 y deporte 16/17 genéricas (sin inventar)."""
import json
import os
import unittest

from crossover import (kelly_longshot, rating_decay, team_portfolio,
                       wp_leverage)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestWpLeverage(unittest.TestCase):
    def test_real_table_and_export(self):
        r = wp_leverage.REAL
        self.assertEqual(r["plays"], 243657)
        self.assertEqual(r["cutoff"], "2026-02-08")
        self.assertAlmostEqual(r["mean_abs_wpa"], 0.02203, places=5)
        self.assertAlmostEqual(r["top1_share"], 0.101, places=3)
        self.assertAlmostEqual(r["top5_share"], 0.2874, places=4)
        by_label = {b["label"]: b for b in r["buckets"]}
        self.assertAlmostEqual(by_label["Q4, diferencia <=7"]["li"],
                               2.00, places=2)
        self.assertAlmostEqual(by_label["Q4, diferencia >14"]["li"],
                               0.08, places=2)
        self.assertAlmostEqual(by_label["Tiempo extra"]["li"], 3.20,
                               places=2)
        # Celda Q4/OT x WP cerrado: la de mayor leverage.
        self.assertAlmostEqual(r["cells"][2][2]["li"], 2.38, places=2)
        with open(os.path.join(DOCS, "data", "wp_leverage.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["plays"], r["plays"])
        self.assertEqual(exported["buckets"], r["buckets"])
        self.assertEqual(exported["cells"], r["cells"])

    def test_model_identities(self):
        a = wp_leverage.analyze()
        self.assertAlmostEqual(a["e_abs_delta"], 0.05150, places=5)
        self.assertAlmostEqual(a["li_model"], 2.34, delta=0.01)
        self.assertAlmostEqual(a["p_abs_over_10pp"], 0.1213,
                               delta=0.001)
        # wp extremo o más jugadas: menos leverage.
        self.assertLess(wp_leverage.analyze(wp=0.9)["li_model"],
                        a["li_model"])
        self.assertLess(wp_leverage.analyze(plays_left=170)
                        ["li_model"], a["li_model"])
        # Simetría wp <-> 1-wp exacta.
        self.assertAlmostEqual(wp_leverage.analyze(wp=0.3)
                               ["e_abs_delta"],
                               wp_leverage.analyze(wp=0.7)
                               ["e_abs_delta"], places=12)
        with self.assertRaises(ValueError):
            wp_leverage.analyze(wp=1.0)


class TestKellyLongshot(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_longshot.analyze()
        self.assertAlmostEqual(a["p_true"], 0.073, places=3)
        self.assertAlmostEqual(a["ev"], -0.27, places=2)
        self.assertEqual(a["kelly"], 0.0)
        self.assertAlmostEqual(a["favorite_ev"], -0.06, places=2)
        asym = {r["odds"]: r for r in a["asymmetry"]}
        self.assertAlmostEqual(asym[1.25]["kelly"], 0.20, places=3)
        self.assertAlmostEqual(asym[10.0]["kelly"], 0.0056,
                               delta=0.0001)
        self.assertAlmostEqual(asym[10.0]["p_no_win_50"], 0.0039,
                               delta=0.0005)
        self.assertAlmostEqual(asym[20.0]["p_no_win_50"], 0.0674,
                               delta=0.001)

    def test_identities(self):
        # Sin sesgo: EV cero y Kelly cero a cualquier cuota.
        for odds in (1.25, 2.0, 10.0, 50.0):
            a = kelly_longshot.analyze(odds=odds, bias=0.0)
            self.assertAlmostEqual(a["ev"], 0.0, places=12)
            self.assertEqual(a["kelly"], 0.0)
        # Mismo ROI: Kelly cae con la cuota, crecimiento también.
        rows = kelly_longshot.analyze()["asymmetry"]
        kellys = [r["kelly"] for r in rows]
        self.assertEqual(kellys, sorted(kellys, reverse=True))
        with self.assertRaises(ValueError):
            kelly_longshot.analyze(odds=1.0)
        with self.assertRaises(ValueError):
            kelly_longshot.analyze(bias=1.0)


class TestRatingDecay(unittest.TestCase):
    def test_real_table_and_export(self):
        a = rating_decay.analyze()
        self.assertEqual(a["best_validation"]["half_life_years"], 8)
        self.assertAlmostEqual(a["row"]["val_brier"], 0.21810,
                               places=5)
        self.assertAlmostEqual(a["row"]["test_brier"], 0.21771,
                               places=5)
        self.assertAlmostEqual(a["no_decay"]["test_brier"], 0.21855,
                               places=5)
        self.assertAlmostEqual(a["test_gain_vs_no_decay"], 0.00084,
                               places=5)
        self.assertEqual(a["best_test"]["half_life_years"], 5)
        with open(os.path.join(DOCS, "data", "rating_decay.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"], rating_decay.REAL["rows"])
        self.assertEqual(exported["sensitivity"],
                         rating_decay.REAL["sensitivity"])

    def test_curve_shape(self):
        by_hl = {r["half_life_years"]: r
                 for r in rating_decay.REAL["rows"]}
        # Decaer despacio ayuda; decaer rápido castiga.
        self.assertLess(by_hl[8]["test_brier"],
                        by_hl[None]["test_brier"])
        self.assertGreater(by_hl[1]["test_brier"],
                           by_hl[None]["test_brier"])
        self.assertAlmostEqual(by_hl[1]["test_brier"], 0.22089,
                               places=5)
        with self.assertRaises(ValueError):
            rating_decay.analyze(half_life=7)


class TestTeamPortfolio(unittest.TestCase):
    def test_default_headlines(self):
        a = team_portfolio.analyze()
        self.assertAlmostEqual(a["sigma_ratio"], 0.384, delta=0.001)
        self.assertAlmostEqual(a["effective_bets"], 6.8, delta=0.1)
        self.assertAlmostEqual(a["one_league_sigma_ratio"], 0.579,
                               delta=0.001)
        self.assertAlmostEqual(a["one_league_effective"], 3.0,
                               delta=0.1)
        self.assertAlmostEqual(a["floor_sigma_ratio"], 0.224,
                               delta=0.001)

    def test_identities(self):
        # Una liga = el caso "una liga" exacto.
        a = team_portfolio.analyze(leagues=1)
        self.assertAlmostEqual(a["sigma_ratio"],
                               a["one_league_sigma_ratio"], places=12)
        # rho=0 en todo: independencia exacta, N efectivas.
        b = team_portfolio.analyze(rho_same=0.0, rho_cross=0.0)
        self.assertAlmostEqual(b["effective_bets"], 20.0, places=9)
        # Más ligas nunca empeora con rho_entre <= rho_dentro.
        sigmas = [team_portfolio.analyze(leagues=l)["sigma_ratio"]
                  for l in (1, 2, 4, 5)]
        self.assertEqual(sigmas, sorted(sigmas, reverse=True))
        with self.assertRaises(ValueError):
            team_portfolio.analyze(rho_same=0.1, rho_cross=0.2)


class TestCatalogWave16(unittest.TestCase):
    def test_integration_and_wave16(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        # Finanzas ola 13: 4 títulos reales con sus titulares.
        fin13 = [e for e in catalog
                 if e["w"] == 13 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin13), 4)
        notes = " ".join(e["n"] for e in fin13)
        for token in ("80,7 %", "93,7", "0,81", "3 de 6", "−0,78",
                      "−24 %", "2014", "6,0", "no predictivo"):
            self.assertIn(token, notes)
        # Deporte ola 15: 4 títulos reales con sus titulares.
        sp15 = [e for e in catalog
                if e["w"] == 15 and e["r"] == "Deporte"]
        self.assertEqual(len(sp15), 4)
        notes = " ".join(e["n"] for e in sp15)
        for token in ("0,174", "0,037", "19,7 %", "6,2 %",
                      "−0,234 EPA", "0,384"):
            self.assertIn(token, notes)
        # En curso sin inventar: finanzas 14, deporte 16 y 17.
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w16 = [e for e in catalog if e["w"] == 16]
        self.assertEqual(len(w16), 12)  # ola 22: finanzas 16 x4 reales
        for e in w16:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#leverage-wp", "#kelly-longshot",
                       "#decaimiento-elo", "#portafolio-equipos"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>16</option><option>17</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
