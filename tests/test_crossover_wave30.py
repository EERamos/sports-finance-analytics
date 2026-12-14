"""Ola 30: brecha Elo (ATP real), Kelly con deuda
(simulación), subasta naming y pool NIL (ilustrativos),
catálogo 297, glosario 167. Integración: finanzas 21,
deporte 34 y 35 con títulos reales; finanzas 22 y
deporte 36 genéricas."""
import json
import os
import unittest

from crossover import (ensemble_elo_gap, kelly_borrowing,
                       naming_auction, nil_pool)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_elo_gap.analyze()
        row = a["row"]
        self.assertEqual(row["bin"], "300+")
        self.assertEqual(row["n"], 721)
        self.assertAlmostEqual(row["gain_brier"], -0.001297,
                               places=6)
        self.assertAlmostEqual(row["gain_log_loss"], -0.006071,
                               places=6)
        self.assertAlmostEqual(row["fav_win_rate"], 0.8974,
                               places=4)
        self.assertAlmostEqual(row["mean_p_fav"], 0.8628,
                               places=4)
        self.assertAlmostEqual(a["rows"][0]["gain_brier"],
                               0.003619, places=6)
        self.assertAlmostEqual(a["rows"][2]["gain_brier"],
                               0.003575, places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_elo_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_elo_gap.REAL["rows"])
        self.assertEqual(exported["totals"],
                         ensemble_elo_gap.REAL["totals"])

    def test_identities(self):
        # Tramos cubren el test; ganancia positiva salvo 300+
        # en ambos periodos; brecha media creciente.
        rows = ensemble_elo_gap.REAL["rows"]
        for period, total in (("test 2022-2026", 11287),
                              ("validación 2018-2021", 8445)):
            sel = [r for r in rows if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in sel), total)
            self.assertTrue(all(r["gain_brier"] > 0
                                for r in sel[:-1]))
            self.assertLess(sel[-1]["gain_brier"], 0)
            gaps = [r["mean_gap"] for r in sel]
            self.assertEqual(gaps, sorted(gaps))
        self.assertAlmostEqual(ensemble_elo_gap.elo_gap(0.5), 0.0)
        self.assertAlmostEqual(
            ensemble_elo_gap.elo_gap(
                1.0 / (1.0 + 10.0 ** (-100.0 / 400.0))),
            100.0, places=9)
        with self.assertRaises(ValueError):
            ensemble_elo_gap.analyze(6)


class TestKellyBorrowing(unittest.TestCase):
    def test_headlines(self):
        a = kelly_borrowing.analyze()
        self.assertAlmostEqual(a["f_naive"], 2.0, places=9)
        self.assertAlmostEqual(a["f_star"], 1.5, places=9)
        self.assertAlmostEqual(a["growth_star"], 0.065, places=9)
        self.assertGreater(a["growth_star"], a["growth_naive"])
        self.assertAlmostEqual(a["drop_star"], 5.0 / 9.0, places=9)
        self.assertAlmostEqual(a["drop_naive"], 1.0 / 3.0, places=9)
        self.assertAlmostEqual(a["call_prob_star"], 0.002737,
                               places=6)
        self.assertAlmostEqual(a["call_prob_naive"], 0.047790,
                               places=6)

    def test_identities(self):
        k = kelly_borrowing
        # Sin spread, Merton puro; spread >= mu-sigma^2 deja
        # f*=1 (no endeudarse); sin apalancar no hay llamada.
        self.assertAlmostEqual(k.optimal_f(0.0), 2.0, places=9)
        self.assertAlmostEqual(k.optimal_f(0.04), 1.0, places=9)
        self.assertAlmostEqual(k.optimal_f(0.08), 1.0, places=9)
        self.assertEqual(k.margin_call_drop(1.0), 1.0)
        drops = [r["drop"] for r in k.analyze()["ladder"]]
        self.assertEqual(drops, sorted(drops))
        with self.assertRaises(ValueError):
            k.optimal_f(-0.01)


class TestNamingAuction(unittest.TestCase):
    def test_headlines(self):
        a = naming_auction.analyze()
        self.assertAlmostEqual(a["optimal_reserve"], 100.0)
        self.assertAlmostEqual(a["revenue_no_reserve"], 100.0,
                               places=6)
        self.assertAlmostEqual(a["revenue_optimal"], 106.25,
                               places=6)
        self.assertAlmostEqual(a["no_sale_prob"], 0.125)
        ladder = {r["n_bidders"]: r for r in a["ladder"]}
        self.assertAlmostEqual(
            ladder[5]["revenue_optimal"], 134.375, places=6)
        self.assertAlmostEqual(
            ladder[5]["no_sale_optimal"], 0.03125)

    def test_identities(self):
        n = naming_auction
        # Reserva óptima Vmax/2 para todo n; sin reserva el
        # ingreso es Vmax*(n-1)/(n+1); reserva >= Vmax no vende.
        for bidders in (2, 3, 5, 8):
            self.assertGreater(
                n.expected_revenue(bidders, 100.0),
                n.expected_revenue(bidders, 0.0))
            self.assertAlmostEqual(
                n.expected_revenue(bidders, 0.0),
                200.0 * (bidders - 1) / (bidders + 1), places=5)
        self.assertEqual(n.expected_revenue(3, 200.0), 0.0)
        self.assertEqual(n.no_sale_prob(3, 200.0), 1.0)
        with self.assertRaises(ValueError):
            n.expected_revenue(0, 100.0)


class TestNilPool(unittest.TestCase):
    def test_headlines(self):
        a = nil_pool.analyze()
        self.assertAlmostEqual(a["top1_share"], 0.262057, places=6)
        self.assertAlmostEqual(a["top5_share"], 0.598364, places=6)
        self.assertAlmostEqual(a["median_amount"], 0.201583,
                               places=6)
        self.assertAlmostEqual(a["equal_amount"], 0.4)
        self.assertAlmostEqual(a["gini"], 0.515885, places=6)

    def test_identities(self):
        # alpha=0: igualitario, Gini 0; shares suman 1 y la
        # concentración crece con alpha; el pool no cambia.
        self.assertAlmostEqual(sum(nil_pool.shares(1.0)), 1.0)
        self.assertAlmostEqual(nil_pool.analyze(0.0)["gini"], 0.0)
        ginis = [r["gini"] for r in nil_pool.analyze()["ladder"]]
        self.assertEqual(ginis, sorted(ginis))
        with self.assertRaises(ValueError):
            nil_pool.shares(-1.0)


class TestCatalogWave30(unittest.TestCase):
    def test_integration_and_wave30(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        checks = (
            (21, "Finanzas", ("5,52", "LXXXIX", "58,7", "3,3",
                              "XC", "−2,755", "2,90", "XCI",
                              "10,18", "8,67", "3,87", "XCII")),
            (34, "Deporte", ("25,8", "9,1", "128", "3,75",
                             "1,09", "129", "49,7", "9,69",
                             "130", "7,22", "4,08", "131")),
            (35, "Deporte", ("31,2", "49,2", "Courtois", "132",
                             "30,8", "24,5", "133", "0,018",
                             "0,005", "0,030", "134", "20,11",
                             "5,42", "5,54", "3,10", "135")))
        for wave, repo, tokens in checks:
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(rows), 4, (wave, repo))
            notes = " ".join(e["n"] + e["t"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w30 = [e for e in catalog if e["w"] == 30]
        self.assertEqual(len(w30), 12)
        for e in w30:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#brecha-elo", "#kelly-deuda",
                       "#subasta-naming", "#pool-nil"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>34</option><option>35</option>"
                      "<option>36</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
