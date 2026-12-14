"""Ola 31: nivel x brecha (ATP real), Kelly vol estocástica
(simulación), derechos en paquete y cesión con opción
(ilustrativos), catálogo 305, glosario 173. Integración:
deporte 36 con títulos reales; finanzas 22 y deporte 37
genéricas."""
import json
import os
import unittest

from crossover import (broadcast_bundle, ensemble_level_gap,
                       kelly_stochastic_vol, player_loan_option)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestLevelGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_level_gap.analyze()
        row = a["row"]
        self.assertEqual((row["level"], row["bin"]), ("G", "200+"))
        self.assertEqual(row["n"], 524)
        self.assertAlmostEqual(row["gain_brier"], -0.002443,
                               places=6)
        self.assertAlmostEqual(row["fav_win_rate"], 0.8912,
                               places=4)
        self.assertAlmostEqual(row["mean_p_fav"], 0.8169,
                               places=4)
        masters = a["rows"][5]
        self.assertEqual((masters["level"], masters["n"]),
                         ("M", 648))
        self.assertAlmostEqual(masters["gain_brier"], 0.002939,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_level_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_level_gap.REAL["rows"])
        self.assertEqual(exported["totals"],
                         ensemble_level_gap.REAL["totals"])

    def test_identities(self):
        # Celdas cubren ambos periodos; G 200+ negativo y
        # M 200+ positivo en ambos; 0-100 positivo en G/M/A.
        rows = ensemble_level_gap.REAL["rows"]
        for period, total in (("test 2022-2026", 11287),
                              ("validación 2018-2021", 8445)):
            sel = [r for r in rows if r["period"] == period]
            self.assertEqual(len(sel), 12)
            self.assertEqual(sum(r["n"] for r in sel), total)
            by = {(r["level"], r["bin"]): r for r in sel}
            self.assertLess(by[("G", "200+")]["gain_brier"], 0)
            self.assertGreater(by[("M", "200+")]["gain_brier"], 0)
            for level in ("G", "M", "A"):
                self.assertGreater(
                    by[(level, "0–100")]["gain_brier"], 0)
        with self.assertRaises(ValueError):
            ensemble_level_gap.analyze(12)


class TestKellyStochasticVol(unittest.TestCase):
    def test_headlines(self):
        a = kelly_stochastic_vol.analyze()
        self.assertAlmostEqual(a["f_naive"], 2.0, places=9)
        self.assertAlmostEqual(a["f_star"], 1.557602, places=6)
        self.assertAlmostEqual(a["growth_star"], 0.062304,
                               places=6)
        self.assertAlmostEqual(a["growth_naive"], 0.057278,
                               places=6)
        self.assertAlmostEqual(a["prob_sigma_15x"], 0.144361,
                               places=6)
        self.assertLess(a["ladder"][-1]["growth_naive"], 0)

    def test_identities(self):
        k = kelly_stochastic_vol
        # xi=0: Merton puro; f* = 2*exp(-xi^2); g* = mu*f*/2.
        self.assertAlmostEqual(k.optimal_f(0.0), 2.0, places=9)
        for xi in (0.25, 0.5, 1.0):
            self.assertAlmostEqual(
                k.optimal_f(xi),
                2.0 * pow(2.718281828459045, -xi * xi), places=9)
            self.assertAlmostEqual(
                k.growth(k.optimal_f(xi), xi),
                0.5 * k.MU * k.optimal_f(xi), places=12)
        self.assertEqual(k.prob_sigma_above(1.5, 0.0), 0.0)
        with self.assertRaises(ValueError):
            k.optimal_f(-0.1)


class TestBroadcastBundle(unittest.TestCase):
    def test_headlines(self):
        a = broadcast_bundle.analyze()
        self.assertAlmostEqual(a["bundle"], 76.666667, places=5)
        self.assertAlmostEqual(a["unbundled"], 66.666667,
                               places=5)
        self.assertAlmostEqual(a["bundle_gain_pct"], 0.15,
                               places=6)
        ladder = {r["n_bidders"]: r for r in a["ladder"]}
        self.assertAlmostEqual(ladder[3]["bundle"], 100.0,
                               places=5)
        self.assertAlmostEqual(ladder[5]["bundle"], 121.230159,
                               places=5)
        self.assertAlmostEqual(ladder[5]["unbundled"], 133.333333,
                               places=5)

    def test_identities(self):
        b = broadcast_bundle
        # Empate exacto en n=3; paquete gana solo con n=2 y
        # la ventaja de desagregar crece con n en la escalera.
        gains = [r["bundle"] - r["unbundled"]
                 for r in b.analyze()["ladder"]]
        self.assertGreater(gains[0], 0)
        self.assertAlmostEqual(gains[1], 0.0, places=5)
        self.assertTrue(all(g < 0 for g in gains[2:]))
        self.assertEqual(gains[2:], sorted(gains[2:],
                                           reverse=True))
        with self.assertRaises(ValueError):
            b.expected_bundle(1)


class TestPlayerLoanOption(unittest.TestCase):
    def test_headlines(self):
        a = player_loan_option.analyze()
        self.assertAlmostEqual(a["option_value"], 20.0 / 3.0,
                               places=9)
        self.assertAlmostEqual(a["lender_pv"], 14.380952,
                               places=6)
        self.assertAlmostEqual(a["fair_fee"], 7.619048, places=6)
        self.assertAlmostEqual(a["borrower_ev"], 14.0 / 3.0,
                               places=9)
        self.assertAlmostEqual(a["breakeven_p"], 0.15, places=9)

    def test_identities(self):
        loan = player_loan_option
        # Cuota justa: ceder iguala vender hoy; cuota justa
        # cae con p; en p de equilibrio el cesionario empata.
        for p in (0.3, 0.5, 0.7):
            self.assertAlmostEqual(
                loan.lender_pv(p, fee=loan.fair_fee(p)),
                loan.VALUE_TODAY, places=9)
        fees = [r["fair_fee"] for r in loan.analyze()["ladder"]]
        self.assertEqual(fees, sorted(fees, reverse=True))
        self.assertAlmostEqual(loan.borrower_ev(0.15), 0.0,
                               places=9)
        with self.assertRaises(ValueError):
            loan.analyze(1.5)


class TestCatalogWave31(unittest.TestCase):
    def test_integration_and_wave31(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 36 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("46", "0,043", "0,089", "136", "80,3",
                      "55,5", "137", "0,013", "47,4", "0,005",
                      "−0,024", "138", "55,4", "38,1", "0,681",
                      "139"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w31 = [e for e in catalog if e["w"] == 31]
        self.assertEqual(len(w31), 12)
        for e in w31:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#nivel-brecha", "#kelly-vol",
                       "#derechos-paquete", "#cesion-opcion"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>35</option><option>36</option>"
                      "<option>37</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
