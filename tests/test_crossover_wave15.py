"""Ola 15: xG-Poisson Dixon-Coles (hipotético), seguro de drawdown
(simulación), factor K óptimo (ATP real fuera de muestra),
presupuesto de subasta (ilustrativo), catálogo 117, glosario 77.
Integración: deporte ola 14 con títulos reales; finanzas 13 y
deporte 15 genéricas (en curso, sin inventar)."""
import json
import os
import unittest

from crossover import (auction_budget, drawdown_insurance, k_factor,
                       xg_poisson)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestXgPoisson(unittest.TestCase):
    def test_default_headlines(self):
        a = xg_poisson.analyze()
        self.assertAlmostEqual(a["home"], 0.4777, places=4)
        self.assertAlmostEqual(a["draw"], 0.2726, places=4)
        self.assertAlmostEqual(a["away"], 0.2497, places=4)
        self.assertAlmostEqual(a["odds_home"], 2.09, places=2)
        self.assertAlmostEqual(a["odds_draw"], 3.67, places=2)
        self.assertAlmostEqual(a["odds_away"], 4.01, places=2)
        self.assertAlmostEqual(a["over25"], 0.5064, places=4)
        self.assertAlmostEqual(a["btts"], 0.5443, places=4)
        self.assertEqual(a["best_score"], (1, 1))
        self.assertAlmostEqual(a["draw_rho0"], 0.2489, places=4)
        self.assertAlmostEqual(a["draw_uplift_pp"], 2.37, delta=0.01)

    def test_identities(self):
        grid = xg_poisson.score_grid()
        self.assertAlmostEqual(sum(grid.values()), 1.0, places=12)
        a = xg_poisson.analyze()
        self.assertAlmostEqual(a["home"] + a["draw"] + a["away"], 1.0,
                               places=12)
        # Equipos iguales: simetría 1 = 2 exacta.
        even = xg_poisson.analyze(1.3, 1.3, -0.10)
        self.assertAlmostEqual(even["home"], even["away"], places=12)
        # rho negativo infla el empate; rho=0 lo deja en Poisson puro.
        self.assertGreater(a["draw"], a["draw_rho0"])
        self.assertAlmostEqual(
            xg_poisson.analyze(rho=0.0)["draw_uplift_pp"], 0.0,
            places=9)
        # Más xG local: sube P(1), baja la cuota.
        hot = xg_poisson.analyze(lh=2.2)
        self.assertGreater(hot["home"], a["home"])
        self.assertLess(hot["odds_home"], a["odds_home"])
        with self.assertRaises(ValueError):
            xg_poisson.analyze(lh=0)
        with self.assertRaises(ValueError):
            xg_poisson.analyze(rho=-0.5)


class TestDrawdownInsurance(unittest.TestCase):
    def test_default_headlines(self):
        a = drawdown_insurance.analyze()
        self.assertAlmostEqual(a["none"]["median_final"], 3.16,
                               delta=0.01)
        self.assertAlmostEqual(a["none"]["median_max_dd"], 0.750,
                               delta=0.005)
        self.assertAlmostEqual(a["none"]["p_dd50"], 0.968, places=3)
        self.assertAlmostEqual(a["trail"]["median_final"], 2.42,
                               delta=0.01)
        self.assertAlmostEqual(a["trail"]["median_max_dd"], 0.592,
                               delta=0.005)
        self.assertAlmostEqual(a["trail"]["growth_cost_pct"], -12.7,
                               delta=0.2)
        self.assertAlmostEqual(a["stop"]["median_final"], 0.69,
                               delta=0.01)
        self.assertAlmostEqual(a["stop"]["p_trigger"], 0.628, places=3)
        self.assertAlmostEqual(a["stop"]["growth_cost_pct"], -52.3,
                               delta=0.3)

    def test_identities(self):
        # Semilla reproducible: mismo resultado exacto.
        self.assertEqual(drawdown_insurance.analyze(paths=50),
                         drawdown_insurance.analyze(paths=50))
        # f=0: nadie se mueve, ninguna regla se dispara.
        flat = drawdown_insurance.analyze(f=0.0, paths=50)
        for rule in ("none", "stop", "trail"):
            self.assertEqual(flat[rule]["median_final"], 1.0)
            self.assertEqual(flat[rule]["median_max_dd"], 0.0)
        # Recorte x1: trailing = sin regla trayectoria a trayectoria.
        same = drawdown_insurance.analyze(cut=1.0, paths=200)
        self.assertEqual(same["trail"]["median_final"],
                         same["none"]["median_final"])
        self.assertEqual(same["trail"]["median_max_dd"],
                         same["none"]["median_max_dd"])
        with self.assertRaises(ValueError):
            drawdown_insurance.analyze(trigger=1.0)
        with self.assertRaises(ValueError):
            drawdown_insurance.analyze(f=1.0)


class TestKFactor(unittest.TestCase):
    def test_real_table_and_export(self):
        a = k_factor.analyze()
        self.assertEqual(a["best_validation"]["k"], 24)
        self.assertAlmostEqual(a["row"]["val_brier"], 0.21848,
                               places=5)
        self.assertAlmostEqual(a["row"]["test_brier"], 0.21855,
                               places=5)
        self.assertAlmostEqual(a["k32"]["test_brier"], 0.21927,
                               places=5)
        self.assertAlmostEqual(a["test_gain_vs_k32"], 0.00072,
                               places=5)
        self.assertEqual(a["best_test"]["k"], 20)  # ex post, declarado
        with open(os.path.join(DOCS, "data", "k_factor.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["validation"]["n"], 8465)
        self.assertEqual(exported["test"]["n"], 11305)
        self.assertEqual(exported["rows"], k_factor.REAL["rows"])

    def test_curve_shape(self):
        rows = k_factor.REAL["rows"]
        by_k = {r["k"]: r for r in rows}
        # Plano en el centro, castiga en los extremos.
        self.assertLess(by_k[24]["test_brier"], by_k[8]["test_brier"])
        self.assertLess(by_k[24]["test_brier"], by_k[64]["test_brier"])
        self.assertAlmostEqual(by_k[64]["test_brier"], 0.22413,
                               places=5)
        with self.assertRaises(ValueError):
            k_factor.analyze(k=30)


class TestAuctionBudget(unittest.TestCase):
    def test_default_headlines(self):
        a = auction_budget.analyze()
        spends = {r["position"]: r["spend"] for r in a["rows"]}
        self.assertAlmostEqual(spends["QB"], 61.4, delta=0.1)
        self.assertAlmostEqual(spends["RB"], 51.8, delta=0.1)
        self.assertAlmostEqual(spends["WR"], 54.9, delta=0.1)
        self.assertAlmostEqual(spends["TE"], 31.8, delta=0.1)
        self.assertAlmostEqual(a["total_value"], 188.7, delta=0.1)
        self.assertAlmostEqual(a["equal_value"], 186.2, delta=0.1)
        self.assertAlmostEqual(a["gain_pct"], 1.4, delta=0.1)
        self.assertAlmostEqual(a["lambda"], 0.21, delta=0.01)
        scarce = auction_budget.analyze(qb_scarcity=1.5)
        self.assertAlmostEqual(scarce["gain_pct"], 2.1, delta=0.1)

    def test_identities(self):
        a = auction_budget.analyze()
        # Presupuesto agotado y marginales iguales (water-filling).
        self.assertAlmostEqual(a["spent"], 200.0, places=6)
        for r in a["rows"]:
            self.assertAlmostEqual(r["marginal"], a["lambda"],
                                   places=9)
        # El óptimo nunca pierde contra el reparto igual.
        for budget in (50, 100, 400):
            b = auction_budget.analyze(budget=budget)
            self.assertGreaterEqual(b["total_value"],
                                    b["equal_value"])
            self.assertAlmostEqual(b["spent"], budget, places=6)
        with self.assertRaises(ValueError):
            auction_budget.analyze(budget=0)


class TestCatalogWave15(unittest.TestCase):
    def test_integration_and_wave15(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        # Deporte ola 14: 4 títulos reales con sus titulares.
        sp14 = [e for e in catalog
                if e["w"] == 14 and e["r"] == "Deporte"]
        self.assertEqual(len(sp14), 4)
        notes = " ".join(e["n"] for e in sp14)
        for token in ("0,0029", "0,0347", "r=0,005", "0,098 EP",
                      "solo 2026"):
            self.assertIn(token, notes)
        # En curso sin inventar: finanzas 14 y deporte 16/17 genéricas.
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w15 = [e for e in catalog if e["w"] == 15]
        self.assertEqual(len(w15), 12)  # ola 20: finanzas 15 x4 reales
        for e in w15:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#xg-poisson", "#drawdown", "#factor-k",
                       "#presupuesto-subasta"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>14</option><option>15</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
