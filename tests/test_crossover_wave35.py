"""Ola 35: Bo3 por superficie (ATP real), Kelly ruina
horizonte finito (simulación), concesiones dinámicas y
traspaso en cuotas/add-ons (ilustrativos), catálogo 341,
glosario 197. Integración: deporte 39 con títulos reales
148-151; finanzas 24 y deporte 40 genéricas."""
import json
import os
import unittest

from crossover import (concession_dynamic, ensemble_bo3_surface,
                       kelly_ruin_horizon, transfer_installments)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBo3Surface(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bo3_surface.analyze()
        row = a["row"]
        self.assertEqual(row["surface"], "Grass")
        self.assertEqual(row["chosen_a"], 1.17)
        self.assertEqual(row["raw"]["n"], 669)
        self.assertAlmostEqual(row["surface_m"]["brier"],
                               0.222712, places=6)
        self.assertAlmostEqual(row["single"]["brier"],
                               0.222848, places=6)
        test, val = a["summaries"]
        self.assertEqual(a["chosen_a"],
                         {"Hard": 1.05, "Clay": 0.95,
                          "Grass": 1.17})
        self.assertEqual(test["raw"]["n"], 9245)
        self.assertAlmostEqual(test["raw"]["brier"],
                               0.220411, places=6)
        self.assertAlmostEqual(test["surface_m"]["brier"],
                               0.220410, places=6)
        self.assertAlmostEqual(test["single"]["brier"],
                               0.220410, places=6)
        self.assertAlmostEqual(test["surface_m"]["log_loss"],
                               0.630136, places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_bo3_surface.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_bo3_surface.REAL["rows"])
        self.assertEqual(exported["summaries"],
                         ensemble_bo3_surface.REAL["summaries"])

    def test_identities(self):
        rows = ensemble_bo3_surface.REAL["rows"]
        for period, total in (("test 2022-2026", 9245),
                              ("validación 2018-2021", 6711)):
            sel = [r for r in rows if r["period"] == period]
            self.assertEqual(len(sel), 3)
            self.assertEqual(
                sum(r["raw"]["n"] for r in sel), total)
        test, val = ensemble_bo3_surface.analyze()["summaries"]
        self.assertLess(val["surface_m"]["brier"],
                        val["single"]["brier"])
        self.assertGreater(test["surface_m"]["log_loss"],
                           test["single"]["log_loss"])
        self.assertLessEqual(test["surface_m"]["brier"],
                             test["raw"]["brier"])
        with self.assertRaises(ValueError):
            ensemble_bo3_surface.analyze(3)


class TestKellyRuinHorizon(unittest.TestCase):
    def test_headlines(self):
        a = kelly_ruin_horizon.analyze()
        self.assertAlmostEqual(a["ruin_full"], 0.025550,
                               places=6)
        self.assertAlmostEqual(a["ruin_half"], 0.000017,
                               places=6)
        self.assertAlmostEqual(a["ruin_double"], 0.404753,
                               places=6)
        self.assertAlmostEqual(a["growth_full"], 0.005008,
                               places=6)
        self.assertAlmostEqual(a["growth_half"], 0.003753,
                               places=6)
        ladder = {r["horizon"]: r for r in a["horizon_ladder"]}
        self.assertAlmostEqual(ladder[50]["ruin_full"],
                               0.000245, places=6)
        self.assertAlmostEqual(ladder[500]["ruin_full"],
                               0.065653, places=6)

    def test_identities(self):
        k = kelly_ruin_horizon
        self.assertEqual(k.ruin_probability(0.0, 200), 0.0)
        self.assertEqual(k.ruin_probability(0.10, 0), 0.0)
        ruins = [r["ruin"] for r in k.analyze()["ladder"]]
        self.assertEqual(ruins, sorted(ruins))
        horizons = [k.ruin_probability(0.10, n)
                    for n in (50, 100, 200, 500)]
        self.assertEqual(horizons, sorted(horizons))
        self.assertLess(k.growth(0.20), 0.0)
        self.assertGreater(k.growth(0.05) / k.growth(0.10), 0.74)
        with self.assertRaises(ValueError):
            k.analyze(-1.0)


class TestConcessionDynamic(unittest.TestCase):
    def test_headlines(self):
        a = concession_dynamic.analyze()
        prices = [r["price"] for r in a["rows"]]
        self.assertAlmostEqual(prices[0], 5.966711, places=6)
        self.assertAlmostEqual(prices[1], 19.527416, places=6)
        self.assertAlmostEqual(prices[2], 9.763708, places=6)
        self.assertAlmostEqual(a["profit_dynamic"],
                               201935.533388, places=6)
        self.assertAlmostEqual(a["profit_static"],
                               182442.218745, places=6)
        self.assertAlmostEqual(a["static_price"], 9.081407,
                               places=6)
        self.assertAlmostEqual(a["gain_pct"], 0.106847,
                               places=6)
        self.assertAlmostEqual(a["lambda"], 0.254569, places=6)

    def test_identities(self):
        c = concession_dynamic
        a = c.analyze()
        self.assertAlmostEqual(a["total_quantity"], 30000.0,
                               places=6)
        self.assertGreater(a["profit_dynamic"],
                           a["profit_static"])
        # Inventario holgado: lambda 0 y precios sin restricción.
        big = c.analyze(60000.0)
        self.assertEqual(big["lambda"], 0.0)
        self.assertAlmostEqual(big["rows"][1]["price"], 18.0,
                               places=9)
        profits = [r["profit"] for r in a["ladder"]]
        self.assertEqual(profits, sorted(profits))
        with self.assertRaises(ValueError):
            c.analyze(0.0)


class TestTransferInstallments(unittest.TestCase):
    def test_headlines(self):
        a = transfer_installments.analyze()
        self.assertAlmostEqual(a["pv_installments"],
                               27.832647, places=6)
        self.assertAlmostEqual(a["pv_addons"], 1.754115,
                               places=6)
        self.assertAlmostEqual(a["pv_total"], 29.586763,
                               places=6)
        self.assertAlmostEqual(a["breakeven_rate"], 0.162592,
                               places=6)
        self.assertAlmostEqual(a["addon_scale_to_headline"],
                               1.235582, places=6)
        self.assertEqual(a["headline_with_addons"], 35.0)

    def test_identities(self):
        t = transfer_installments
        self.assertAlmostEqual(t.pv_installments(0.0), 30.0,
                               places=9)
        self.assertAlmostEqual(
            t.pv_installments(t.breakeven_rate()), 26.0,
            places=6)
        pvs = [r["pv_total"] for r in t.analyze()["ladder"]]
        self.assertEqual(pvs, sorted(pvs, reverse=True))
        self.assertLess(t.analyze()["pv_total"], 30.0)
        self.assertGreater(t.analyze()["pv_installments"], 26.0)
        with self.assertRaises(ValueError):
            t.analyze(-0.1)


class TestCatalogWave35(unittest.TestCase):
    def test_integration_and_wave35(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 39 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("148", "4.233", "0,0324", "0,0552",
                      "149", "24", "21,7", "150", "0,193",
                      "no observable", "151", "0,425", "6,86"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w35 = [e for e in catalog
               if e["w"] == 35 and e["r"] == "Cruces"]
        self.assertEqual(len(w35), 4)
        for e in w35:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#bo3-superficie", "#kelly-ruina",
                       "#concesiones-dinamicas",
                       "#traspaso-cuotas"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>39</option><option>40</option>"
                      "<option>41</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
