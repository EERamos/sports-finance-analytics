"""Ola 27: IC bootstrap de la recalibración (ATP real),
Kelly por tramos (simulación), cuota de expansión y
ventanas de TV (ilustrativos), catálogo 261, glosario 149.
Integración: deporte 30 y 31 con títulos reales; finanzas
20 y deporte 32 genéricas."""
import json
import os
import unittest

from crossover import (broadcast_window, expansion_fee,
                       ensemble_recalibration_ci,
                       kelly_bankroll_tiers)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestRecalibrationCi(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_recalibration_ci.analyze(0)
        row = a["row"]
        self.assertEqual(row["period"], "test 2022-2026")
        self.assertEqual(row["metric"], "brier")
        self.assertEqual(row["n"], 11287)
        self.assertAlmostEqual(row["gain"], 0.000187, places=6)
        self.assertAlmostEqual(row["ci95"][0], -0.000131,
                               places=6)
        self.assertAlmostEqual(row["ci95"][1], 0.000511,
                               places=6)
        self.assertAlmostEqual(row["p_gain_le_zero"], 0.1202,
                               places=4)
        self.assertFalse(a["excludes_zero_95"])
        ll = ensemble_recalibration_ci.analyze(1)["row"]
        self.assertAlmostEqual(ll["gain"], 0.000653, places=6)
        self.assertAlmostEqual(ll["p_gain_le_zero"], 0.0676,
                               places=4)
        self.assertLess(ll["ci95"][0], 0.0)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_recalibration_ci.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         ensemble_recalibration_ci.REAL["rows"])

    def test_validation_caveat_and_identities(self):
        # Validación log-loss excluye cero, pero ahí se
        # eligió a: optimista por construcción, declarado.
        val = ensemble_recalibration_ci.analyze(3)
        self.assertTrue(val["excludes_zero_95"])
        self.assertAlmostEqual(val["row"]["gain"], 0.001028,
                               places=6)
        for index in range(4):
            r = ensemble_recalibration_ci.analyze(index)["row"]
            self.assertLess(r["ci99"][0], r["ci95"][0])
            self.assertLess(r["ci95"][0], r["gain"])
            self.assertLess(r["gain"], r["ci95"][1])
            self.assertLess(r["ci95"][1], r["ci99"][1])
        # a=1: diferencia cero partido a partido.
        entries = [{"p": 0.7}, {"p": 0.55}]
        self.assertEqual(
            ensemble_recalibration_ci.diffs(entries, "brier",
                                           a=1.0),
            [0.0, 0.0])
        with self.assertRaises(ValueError):
            ensemble_recalibration_ci.analyze(4)
        with self.assertRaises(ValueError):
            ensemble_recalibration_ci.diffs(entries, "ece")


class TestKellyTiers(unittest.TestCase):
    def test_headlines(self):
        a = kelly_bankroll_tiers.analyze()
        self.assertAlmostEqual(a["main"]["lam"], 0.50, places=9)
        self.assertAlmostEqual(a["main"]["stake"], 125.0,
                               places=6)
        retained = [t["retained"] for t in a["tiers"]]
        self.assertAlmostEqual(retained[0], 0.4369, places=3)
        self.assertAlmostEqual(retained[1], 0.7493, places=3)
        self.assertAlmostEqual(retained[2], 0.9372, places=3)
        self.assertAlmostEqual(
            a["tiers"][0]["bets_to_double"], 316.8, places=0)
        cliff = a["cliffs"][0]
        self.assertAlmostEqual(cliff["stake_below"], 24.975,
                               places=3)
        self.assertAlmostEqual(cliff["stake_at"], 50.0, places=6)
        self.assertAlmostEqual(cliff["jump"], 1.002, places=3)
        self.assertAlmostEqual(a["cliffs"][1]["jump"], 0.500,
                               places=3)

    def test_smooth_and_validation(self):
        k = kelly_bankroll_tiers
        self.assertAlmostEqual(k.smooth_lambda(1000.0), 0.25,
                               places=9)
        self.assertAlmostEqual(k.smooth_lambda(50000.0), 0.75,
                               places=9)
        self.assertLess(k.smooth_lambda(2000.0),
                        k.smooth_lambda(10000.0))
        # Sin acantilado: lambda suave casi no salta en 1.000.
        self.assertLess(
            abs(k.smooth_lambda(1000.0)
                - k.smooth_lambda(999.0)), 0.001)
        with self.assertRaises(ValueError):
            k.analyze(bankroll=0)
        with self.assertRaises(ValueError):
            k.tier_lambda(-1)


class TestExpansionFee(unittest.TestCase):
    def test_headlines(self):
        a = expansion_fee.analyze()
        self.assertAlmostEqual(a["per_team_before"], 300.0,
                               places=9)
        self.assertAlmostEqual(a["per_team_after"], 281.25,
                               places=9)
        self.assertAlmostEqual(a["dilution_pct"], -0.0625,
                               places=9)
        self.assertAlmostEqual(a["pv_loss"], 375.0, places=9)
        self.assertAlmostEqual(a["fee_share"], 133.333,
                               places=3)
        self.assertAlmostEqual(a["net_pv"], -241.667, places=3)
        self.assertAlmostEqual(a["breakeven_fee"], 5625.0,
                               places=9)
        self.assertAlmostEqual(a["breakeven_pool_growth"],
                               0.06667, places=4)
        self.assertFalse(a["fee_covers"])

    def test_identities(self):
        # Cuota de equilibrio: neto cero. Fondo +6,67 %:
        # sin dilución. Sin equipos nuevos no hay análisis.
        a = expansion_fee.analyze(fee=5625.0)
        self.assertAlmostEqual(a["net_pv"], 0.0, places=9)
        self.assertTrue(a["fee_covers"])
        b = expansion_fee.analyze(pool_growth=1.0 / 15.0)
        self.assertAlmostEqual(b["per_team_after"], 300.0,
                               places=9)
        self.assertAlmostEqual(b["pv_loss"], 0.0, places=9)
        with self.assertRaises(ValueError):
            expansion_fee.analyze(new_teams=0)
        with self.assertRaises(ValueError):
            expansion_fee.analyze(discount=0.0)


class TestBroadcastWindow(unittest.TestCase):
    def test_headlines(self):
        a = broadcast_window.analyze()
        self.assertAlmostEqual(a["assortative"], 18.45,
                               places=9)
        self.assertAlmostEqual(a["random_expected"], 16.77,
                               places=9)
        self.assertAlmostEqual(a["reverse"], 15.09, places=9)
        self.assertAlmostEqual(a["value_gain"], 16.8, places=9)
        self.assertAlmostEqual(a["gain_pct_vs_random"], 0.1002,
                               places=4)
        self.assertAlmostEqual(a["full_range"], 3.36, places=9)

    def test_identities(self):
        # Prime a 1,00x con tarde también 1,00 no probado:
        # aquí prime=tarde no; identidad: asortativo >= azar
        # >= revés y la ganancia crece con el multiplicador.
        a = broadcast_window.analyze()
        self.assertGreater(a["assortative"],
                           a["random_expected"])
        self.assertGreater(a["random_expected"], a["reverse"])
        gains = [r["gain_vs_random"] for r in a["ladder"]]
        self.assertEqual(gains, sorted(gains))
        flat = broadcast_window.analyze(prime_multiplier=0.6)
        self.assertLess(flat["gain_vs_random"],
                        a["gain_vs_random"])
        with self.assertRaises(ValueError):
            broadcast_window.analyze(prime_multiplier=0)


class TestCatalogWave27(unittest.TestCase):
    def test_integration_and_wave27(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        for wave, repo, tokens in (
                (30, "Deporte", ("17", "10,64", "6,74",
                                 "21–28", "supervivencia",
                                 "−0,130", "+0,030", "0,917",
                                 "94,39")),
                (31, "Deporte", ("58,9", "54,5", "36,4",
                                 "37", "73,1", "0,98",
                                 "90,89"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(rows), 4)
            notes = " ".join(e["n"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w27 = [e for e in catalog if e["w"] == 27]
        self.assertEqual(len(w27), 12)
        for e in w27:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#ic-recalibracion", "#kelly-tramos",
                       "#cuota-expansion", "#ventanas-tv"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>30</option><option>31</option>"
                      "<option>32</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
