"""Ola 36: calibración por año/deriva (ATP real), Kelly
robusto al error de estimación (simulacion),
estacionamiento de evento y compensación de academia
(ilustrativos), catalogo 349, glosario 203. Integracion:
deporte 40 con titulos reales 152-155; finanzas 24 y
deporte 41 genericas."""
import json
import os
import unittest

from crossover import (academy_training_compensation,
                       ensemble_calibration_drift,
                       kelly_estimation_robustness,
                       parking_event_pricing)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestCalibrationDrift(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_calibration_drift.analyze()
        row = a["row"]
        self.assertEqual(row["year"], 2026)
        self.assertEqual(row["n"], 1219)
        self.assertAlmostEqual(row["gap"], 0.0095, places=6)
        self.assertAlmostEqual(row["brier"], 0.21502, places=6)
        drift = a["drift"]
        self.assertAlmostEqual(drift["slope_pp_per_year"],
                               -0.087619, places=6)
        self.assertAlmostEqual(drift["se_pp"], 0.152174,
                               places=6)
        self.assertAlmostEqual(drift["t"], -0.5758, places=4)
        self.assertEqual(a["a_range"], [1.05, 1.23])
        val, test = a["pooled"]
        self.assertEqual((val["n"], test["n"]), (8445, 11287))
        self.assertAlmostEqual(val["gap"], 0.0138, places=6)
        self.assertAlmostEqual(test["gap"], 0.0089, places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_calibration_drift.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_calibration_drift.REAL["rows"])
        self.assertEqual(exported["drift"],
                         ensemble_calibration_drift.REAL["drift"])

    def test_identities(self):
        rows = ensemble_calibration_drift.REAL["rows"]
        self.assertEqual([r["year"] for r in rows],
                         list(range(2018, 2027)))
        self.assertTrue(all(r["gap"] > 0 for r in rows))
        self.assertEqual(sum(r["n"] for r in rows), 19732)
        peak = max(rows, key=lambda r: r["gap"])
        self.assertEqual(peak["year"], 2020)
        self.assertAlmostEqual(peak["gap"], 0.0282, places=6)
        drift = ensemble_calibration_drift.drift(rows[:8])
        self.assertLess(abs(drift["t"]), 1.0)
        self.assertLess(
            abs(drift["weighted_slope_pp_per_year"]),
            abs(drift["slope_pp_per_year"]))
        with self.assertRaises(ValueError):
            ensemble_calibration_drift.analyze(9)


class TestKellyRobustness(unittest.TestCase):
    def test_headlines(self):
        a = kelly_estimation_robustness.analyze()
        self.assertAlmostEqual(a["full"]["expected_g"],
                               0.005008, places=6)
        self.assertAlmostEqual(a["full"]["p_negative"],
                               0.202722, places=6)
        self.assertAlmostEqual(a["full"]["q10_g"],
                               -0.002707, places=6)
        self.assertAlmostEqual(a["half"]["p_negative"],
                               0.105682, places=6)
        self.assertAlmostEqual(a["quarter"]["p_negative"],
                               0.072377, places=6)
        self.assertAlmostEqual(a["lambda_q10"], 0.231069,
                               places=6)
        ladder = {r["sigma"]: r for r in a["ladder"]}
        self.assertAlmostEqual(ladder[0.01]["lambda_q10"],
                               0.743690, places=6)
        self.assertEqual(ladder[0.04]["lambda_q10"], 0.0)

    def test_identities(self):
        k = kelly_estimation_robustness
        a = k.analyze()
        # E[g] lineal en p: no depende de sigma supuesta.
        self.assertAlmostEqual(
            k.analyze(0.01)["full"]["expected_g"],
            a["full"]["expected_g"], places=12)
        p_negs = [r["p_negative"] for r in a["rows"]]
        self.assertEqual(p_negs, sorted(p_negs, reverse=True))
        tols = [r["tolerance"] for r in a["rows"]]
        self.assertEqual(tols, sorted(tols))
        # lambda robusto = Kelly de la p pesimista supuesta.
        self.assertAlmostEqual(
            k.robust_lambda(0.03),
            k.kelly_full(a["p_pessimistic"]) / a["f_full"],
            places=12)
        self.assertGreater(a["q10_at_robust"],
                           a["quarter"]["q10_g"])
        with self.assertRaises(ValueError):
            k.analyze(-0.01)


class TestParkingPricing(unittest.TestCase):
    def test_headlines(self):
        a = parking_event_pricing.analyze()
        self.assertAlmostEqual(a["fill"]["price"], 23.333333,
                               places=6)
        self.assertAlmostEqual(a["fill"]["profit"], 38400.0,
                               places=6)
        self.assertAlmostEqual(a["profit_max"]["price"],
                               27.666667, places=6)
        self.assertAlmostEqual(a["profit_max"]["profit"],
                               39526.666667, places=6)
        self.assertAlmostEqual(a["social"]["price"], 31.666667,
                               places=6)
        self.assertAlmostEqual(a["social"]["occupancy"],
                               0.722222, places=6)
        self.assertEqual(a["cheap"]["turned_away"], 500.0)
        self.assertEqual(a["revenue_forgone_cheap"], 15000.0)

    def test_identities(self):
        p = parking_event_pricing
        a = p.analyze()
        self.assertLess(a["fill"]["price"],
                        a["profit_max"]["price"])
        self.assertLess(a["profit_max"]["price"],
                        a["social"]["price"])
        self.assertEqual(a["fill"]["sold"], a["capacity"])
        self.assertGreater(a["profit_max"]["profit"],
                           a["fill"]["profit"])
        prices = [r["price"] for r in a["ladder"]]
        self.assertEqual(prices, sorted(prices))
        occ = [r["occupancy"] for r in a["ladder"]]
        self.assertEqual(occ, sorted(occ, reverse=True))
        # Sin externalidad supuesta, social = beneficio.
        self.assertAlmostEqual(p.analyze(0.0)["social"]["price"],
                               a["profit_max"]["price"],
                               places=12)
        with self.assertRaises(ValueError):
            p.analyze(-1.0)


class TestAcademyCompensation(unittest.TestCase):
    def test_headlines(self):
        a = academy_training_compensation.analyze()
        self.assertEqual(a["fee"], 540000.0)
        self.assertAlmostEqual(a["capitalized_cost"],
                               661593.859174, places=6)
        self.assertEqual(a["cohort_cost"], 13500000.0)
        self.assertAlmostEqual(a["coverage"], 0.04, places=12)
        self.assertEqual(a["expected_fee_per_entrant"], 21600.0)
        self.assertEqual(a["solidarity_if_future_fee"], 500000.0)
        self.assertEqual(a["total_if_both"], 1040000.0)

    def test_identities(self):
        t = academy_training_compensation
        a = t.analyze()
        self.assertGreater(a["capitalized_cost"], a["fee"])
        self.assertAlmostEqual(
            t.capitalized_cost(rate=0.0), a["fee"], places=9)
        fees = [r["fee"] for r in a["ladder"]]
        self.assertEqual(fees, sorted(fees))
        # Cubrir la cohorte supuesta exige que todos lleguen.
        self.assertEqual(a["pros_to_break_even"], a["cohort"])
        self.assertAlmostEqual(
            t.analyze(pros=25)["coverage"], 1.0, places=12)
        with self.assertRaises(ValueError):
            t.analyze(years=0)


class TestCatalogWave36(unittest.TestCase):
    def test_integration_and_wave36(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 40 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("152", "1.486", "0,0581", "0,0304",
                      "153", "49,54", "52,40", "154", "25,59",
                      "0,461", "155", "0,362", "0,366",
                      "no observable"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w36 = [e for e in catalog
               if e["w"] == 36 and e["r"] == "Cruces"]
        self.assertEqual(len(w36), 4)
        for e in w36:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#calibracion-deriva", "#kelly-robustez",
                       "#estacionamiento-evento",
                       "#compensacion-academia"):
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
