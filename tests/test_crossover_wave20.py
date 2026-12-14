"""Ola 20: ensamble Elo+ranking (ATP real fuera de muestra),
Kelly tras impuestos/comisiones (simulación), descenso DP
(ilustrativo), piso dinámico de reventa (ilustrativo),
catálogo 173, glosario 107. Integración: finanzas 15 y
deporte 20 con títulos reales; finanzas 16 y deporte 21
genéricas."""
import json
import os
import unittest

from crossover import (elo_ensemble, kelly_tax, relegation,
                       resale_floor)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloEnsemble(unittest.TestCase):
    def test_real_table_and_export(self):
        a = elo_ensemble.analyze()
        self.assertEqual(a["best_validation"]["method"],
                         "ensamble w=0,15 (validación)")
        self.assertEqual(a["best_test"]["method"],
                         "ensamble w=0,15 (validación)")
        self.assertAlmostEqual(a["elo"]["test_brier"], 0.21555,
                               places=5)
        self.assertAlmostEqual(a["ensemble"]["test_brier"],
                               0.21513, places=5)
        self.assertAlmostEqual(a["test_gain"], 0.00042, places=5)
        self.assertEqual(a["beta"], 0.5)
        self.assertEqual(a["weight"], 0.15)
        self.assertAlmostEqual(a["p_correlation_test"], 0.8054,
                               places=4)
        with open(os.path.join(DOCS, "data",
                               "elo_ensemble.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         elo_ensemble.REAL["rows"])
        self.assertEqual(exported["weight_curve"],
                         elo_ensemble.REAL["weight_curve"])
        self.assertEqual(exported["validation"]["n"], 8445)
        self.assertEqual(exported["test"]["missing_rank"], 18)

    def test_rank_and_ensemble_identities(self):
        # Ranking igual: 50 %; simetría; w extremos recuperan cada p.
        self.assertAlmostEqual(elo_ensemble.rank_prob(10, 10),
                               0.5, places=12)
        self.assertAlmostEqual(
            elo_ensemble.rank_prob(1, 100)
            + elo_ensemble.rank_prob(100, 1), 1.0, places=12)
        self.assertGreater(elo_ensemble.rank_prob(1, 100), 0.9)
        self.assertAlmostEqual(
            elo_ensemble.ensemble_prob(0.7, 0.4, 0.0), 0.7,
            places=12)
        self.assertAlmostEqual(
            elo_ensemble.ensemble_prob(0.7, 0.4, 1.0), 0.4,
            places=12)
        curve = {r["w"]: r for r in elo_ensemble.REAL["weight_curve"]}
        self.assertLess(curve[0.15]["val_brier"],
                        curve[0.0]["val_brier"])
        self.assertLess(curve[0.2]["test_brier"],
                        curve[0.15]["test_brier"])  # óptimo ex post
        with self.assertRaises(ValueError):
            elo_ensemble.analyze(3)
        with self.assertRaises(ValueError):
            elo_ensemble.rank_prob(0, 10)


class TestKellyTax(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_tax.analyze()
        self.assertAlmostEqual(a["f_gross"], 0.10, places=9)
        self.assertAlmostEqual(a["f_net"], 0.04447, places=5)
        self.assertAlmostEqual(a["growth_ratio"], 0.1779, places=4)
        self.assertLess(a["growth_naive_after_drag"], 0.0)
        self.assertAlmostEqual(a["ev_net_per_stake"], 0.04,
                               places=9)
        self.assertAlmostEqual(a["tax_breakeven"], 0.1727,
                               places=4)

    def test_identities(self):
        # Sin impuesto ni comisión: Kelly bruto exacto.
        a = kelly_tax.analyze(tax=0.0, fee=0.0)
        self.assertAlmostEqual(a["f_net"], a["f_gross"], places=12)
        self.assertAlmostEqual(a["growth_ratio"], 1.0, places=12)
        # Impuesto sobre el equilibrio: no apostar.
        self.assertEqual(kelly_tax.analyze(tax=0.20)["f_net"], 0.0)
        self.assertEqual(kelly_tax.analyze(tax=0.30)["growth_net"],
                         0.0)
        # Escalera monótona decreciente en tau.
        fs = [r["f_net"] for r in kelly_tax.analyze()["ladder"]]
        self.assertEqual(fs, sorted(fs, reverse=True))
        with self.assertRaises(ValueError):
            kelly_tax.analyze(tax=1.0)


class TestRelegation(unittest.TestCase):
    def test_default_headlines(self):
        a = relegation.analyze()
        self.assertAlmostEqual(a["v_top"], 618.55, places=2)
        self.assertAlmostEqual(a["v_second"], 475.77, places=2)
        self.assertAlmostEqual(a["cliff"], 142.77, places=2)
        self.assertAlmostEqual(a["cliff_vs_rev_top"], 1.4277,
                               places=4)
        self.assertAlmostEqual(a["p_ever_relegated"], 0.8031,
                               places=4)
        self.assertAlmostEqual(a["expected_top_seasons"], 7.1818,
                               places=4)
        self.assertAlmostEqual(a["parachute_value_top"], 20.52,
                               places=2)

    def test_identities(self):
        # Parachute amortigua el primer año dólar a dólar.
        a = relegation.analyze()
        self.assertAlmostEqual(
            a["v_parachute_year"] - a["v_second"], 30.0, places=9)
        # Sin descenso posible ni parachute: anualidad pura.
        b = relegation.analyze(p_relegated=0.0, parachute=0.0)
        annuity = sum(100.0 * 0.92 ** t for t in range(10))
        self.assertAlmostEqual(b["v_top"], annuity, places=9)
        self.assertEqual(b["p_ever_relegated"], 0.0)
        # Ingresos iguales: no hay acantilado (sin parachute).
        c = relegation.analyze(rev_second=100.0, parachute=0.0)
        self.assertAlmostEqual(c["cliff"], 0.0, places=9)
        with self.assertRaises(ValueError):
            relegation.analyze(p_relegated=1.5)


class TestResaleFloor(unittest.TestCase):
    def test_default_headlines(self):
        a = resale_floor.analyze()
        self.assertAlmostEqual(a["clearing"], 41.8692, places=4)
        self.assertTrue(a["floor_binds"])
        self.assertAlmostEqual(a["sell_through"], 0.78, places=9)
        self.assertAlmostEqual(a["seller_net"], 33.15, places=9)
        self.assertAlmostEqual(a["dynamic_seller_net"], 35.5888,
                               places=4)
        self.assertAlmostEqual(a["dynamic_gain_pct"], 0.0736,
                               places=4)

    def test_identities(self):
        # Demanda normal: el piso no muerde y no hay ganancia.
        a = resale_floor.analyze(demand_multiplier=1.0)
        self.assertFalse(a["floor_binds"])
        self.assertAlmostEqual(a["clearing"], 60.3057, places=4)
        self.assertEqual(a["sell_through"], 1.0)
        self.assertAlmostEqual(a["dynamic_gain"], 0.0, places=9)
        # Piso bajo el clearing: irrelevante aunque haya debilidad.
        b = resale_floor.analyze(floor_pct=0.5)
        self.assertFalse(b["floor_binds"])
        self.assertEqual(b["sell_through"], 1.0)
        # Escalera: sell-through creciente en demanda.
        sells = [r["sell_through"]
                 for r in resale_floor.analyze()["ladder"]]
        self.assertEqual(sells, sorted(sells))
        with self.assertRaises(ValueError):
            resale_floor.analyze(platform_fee=1.0)


class TestCatalogWave20(unittest.TestCase):
    def test_integration_and_wave20(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin15 = [e for e in catalog
                 if e["w"] == 15 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin15), 4)
        notes = " ".join(e["n"] for e in fin15)
        for token in ("121,19 %", "21,79 %", "−921,7", "0,174",
                      "2,497×", "0,426×", "+0,636", "−0,303"):
            self.assertIn(token, notes)
        sp20 = [e for e in catalog
                if e["w"] == 20 and e["r"] == "Deporte"]
        self.assertEqual(len(sp20), 4)
        notes = " ".join(e["n"] for e in sp20)
        for token in ("0,0265", "proxy", "65,0 vs 64,0", "0,05",
                      "28 %", "0,006", "0,034", "0,373", "90-93",
                      "0,338", "99+"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w20 = [e for e in catalog if e["w"] == 20]
        self.assertEqual(len(w20), 12)  # ola 28: finanzas 20 x4 reales
        for e in w20:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#ensamble-elo", "#kelly-impuestos",
                       "#descenso", "#piso-reventa"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>20</option><option>21</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
