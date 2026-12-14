"""Ola 37: deriva superficie x año (ATP real), Kelly
impuestos+costos combinados (simulacion), paquete
hospitality y buyback (ilustrativos), catalogo 365,
glosario 209. Integracion: finanzas 24 real CIV-CVII,
deporte 41 real 156-159, deporte 42 real 160-163;
finanzas 25 y deporte 43 genericas."""
import json
import os
import unittest

from crossover import (buyback_clause,
                       ensemble_drift_surface_year,
                       hospitality_package_pricing,
                       kelly_tax_costs_combined)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestDriftSurfaceYear(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_drift_surface_year.analyze(2)
        self.assertEqual(a["label"], "Hierba")
        self.assertAlmostEqual(
            a["drift"]["slope_pp_per_year"], 0.406812, places=6)
        self.assertAlmostEqual(a["drift"]["t"], 1.3035, places=4)
        self.assertEqual(a["drift"]["n_years"], 7)
        val, test = a["pooled"]
        self.assertEqual((val["n"], test["n"]), (856, 1113))
        self.assertAlmostEqual(val["gap"], 0.03, places=6)
        self.assertAlmostEqual(test["gap"], 0.0403, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_drift_surface_year.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_drift_surface_year.REAL["rows"])
        self.assertEqual(exported["drifts"],
                         ensemble_drift_surface_year.REAL["drifts"])

    def test_identities(self):
        e = ensemble_drift_surface_year
        rows = e.REAL["rows"]
        self.assertEqual(len(rows), 25)
        self.assertEqual(sum(r["n"] for r in rows), 19732)
        grass_years = [r["year"] for r in rows
                       if r["surface"] == "Grass"]
        self.assertNotIn(2020, grass_years)
        self.assertNotIn(2026, grass_years)
        self.assertLess(e.REAL["drifts"]["Hard"]
                        ["slope_pp_per_year"], 0)
        self.assertLess(e.REAL["drifts"]["Clay"]
                        ["slope_pp_per_year"], 0)
        self.assertGreater(e.REAL["drifts"]["Grass"]
                           ["slope_pp_per_year"], 0)
        pooled = {(r["surface"], r["period"]): r["gap"]
                  for r in e.REAL["pooled"]}
        self.assertGreater(pooled[("Grass", "test 2022-2026")],
                           pooled[("Grass",
                                   "validación 2018-2021")])
        self.assertLess(pooled[("Hard", "test 2022-2026")],
                        pooled[("Hard", "validación 2018-2021")])
        with self.assertRaises(ValueError):
            e.analyze(3)


class TestKellyTaxCostsCombined(unittest.TestCase):
    def test_headlines(self):
        a = kelly_tax_costs_combined.analyze()
        self.assertEqual(a["none"]["f_star"], 0.10)
        self.assertAlmostEqual(a["none"]["growth"],
                               0.005008, places=6)
        self.assertAlmostEqual(a["tax_only"]["growth"],
                               0.004442, places=6)
        self.assertEqual(a["costs_only"]["f_star"], 0.095)
        self.assertAlmostEqual(a["costs_only"]["growth"],
                               0.004321, places=6)
        self.assertEqual(a["both"]["f_star"], 0.095)
        self.assertAlmostEqual(a["both"]["growth"],
                               0.003789, places=6)
        self.assertAlmostEqual(a["interaction"],
                               -0.000035, places=6)
        self.assertEqual(a["f_per_bet_withholding"], 0.0)
        self.assertLess(a["ev_per_bet_withholding"], 0)

    def test_identities(self):
        k = kelly_tax_costs_combined
        a = k.analyze()
        self.assertLess(a["loss_both"],
                        a["loss_tax"] + a["loss_costs"])
        self.assertLess(a["both"]["growth"],
                        a["tax_only"]["growth"])
        self.assertLess(a["growth_naive_both"],
                        a["both"]["growth"])
        growths = [r["growth"] for r in a["ladder"]]
        self.assertEqual(growths, sorted(growths, reverse=True))
        # Sin impuesto ni costos se recupera Kelly clasico.
        self.assertAlmostEqual(
            k.analyze(tau=0.0, fee=0.0, fixed=0.0)
            ["both"]["growth"], a["none"]["growth"], places=12)
        with self.assertRaises(ValueError):
            k.analyze(tau=1.0)


class TestHospitalityPackage(unittest.TestCase):
    def test_headlines(self):
        a = hospitality_package_pricing.analyze()
        self.assertEqual(a["optimal"]["price"], 9000.0)
        self.assertEqual(a["optimal"]["sold"], 48.0)
        self.assertEqual(a["optimal"]["profit"], 208000.0)
        self.assertEqual(a["fill"]["price"], 8750.0)
        self.assertEqual(a["fill"]["profit"], 207500.0)
        self.assertEqual(a["parts"]["profit"], 190000.0)
        self.assertEqual(a["cannibalized"], 96000.0)
        self.assertEqual(a["incremental_profit"], 112000.0)
        self.assertAlmostEqual(a["bundle_discount"],
                               0.142857, places=6)

    def test_identities(self):
        h = hospitality_package_pricing
        a = h.analyze()
        self.assertGreater(a["optimal"]["profit"],
                           a["fill"]["profit"])
        self.assertGreater(a["optimal"]["profit"],
                           a["parts"]["profit"])
        self.assertLess(a["incremental_profit"],
                        a["optimal"]["profit"])
        prices = [r["price"] for r in a["ladder"]]
        self.assertEqual(prices, sorted(prices, reverse=True))
        # Capacidad holgada: el optimo no se mueve.
        self.assertEqual(h.analyze(60.0)["optimal"]["price"],
                         9000.0)
        with self.assertRaises(ValueError):
            h.analyze(0.0)


class TestBuybackClause(unittest.TestCase):
    def test_headlines(self):
        a = buyback_clause.analyze()
        self.assertEqual(a["option"]["expected_intrinsic"], 6.0)
        self.assertAlmostEqual(a["option"]["present_value"],
                               5.144033, places=6)
        self.assertEqual(a["option"]["exercise_prob"], 0.20)
        self.assertAlmostEqual(a["total_with_clause"],
                               22.144033, places=6)
        self.assertAlmostEqual(a["gain_vs_no_clause"],
                               2.144033, places=6)
        self.assertAlmostEqual(a["breakeven_star_prob"],
                               0.11664, places=6)

    def test_identities(self):
        b = buyback_clause
        a = b.analyze()
        self.assertGreater(a["fair_fee_cut"], a["fee_cut"])
        self.assertLess(a["breakeven_star_prob"], 0.20)
        pvs = [r["present_value"] for r in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs, reverse=True))
        exercised = [r["name"] for r in a["scenarios"]
                     if r["exercised"]]
        self.assertEqual(exercised, ["estrella"])
        # Recorte justo: ganancia cero contra sin clausula.
        fair = b.analyze(fee_cut=a["fair_fee_cut"])
        self.assertAlmostEqual(fair["gain_vs_no_clause"], 0.0,
                               places=9)
        with self.assertRaises(ValueError):
            b.analyze(strike=0.0)


class TestCatalogWave37(unittest.TestCase):
    def test_integration_and_wave37(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin = [e for e in catalog
               if e["w"] == 24 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin)
        for token in ("CIV", "112,42", "99,8", "CV", "16,21",
                      "48", "CVI", "SMH", "22,70", "SOXX",
                      "20,467", "1,514", "CVII", "DGRO",
                      "4,219", "VIG", "3,989"):
            self.assertIn(token, notes)
        for wave, tokens in (
                (41, ("156", "48,95", "0,0374", "157", "38,88",
                      "158", "25+", "0,012", "159", "0,361")),
                (42, ("160", "11,68", "161", "10,84", "162",
                      "14+", "9,1", "163", "spin"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == "Deporte"]
            self.assertEqual(len(rows), 4)
            notes = " ".join(e["n"] + e["t"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w37 = [e for e in catalog
               if e["w"] == 37 and e["r"] == "Cruces"]
        self.assertEqual(len(w37), 4)
        for e in w37:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#deriva-superficie-ano",
                       "#kelly-impuestos-costos",
                       "#paquete-hospitality",
                       "#clausula-recompra"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>41</option><option>42</option>"
                      "<option>43</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
