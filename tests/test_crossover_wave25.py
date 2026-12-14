"""Ola 25: errores del gran ensamble por favorito (ATP
real), Kelly con apuesta mínima (simulación), reparto CBA
(ilustrativo), market maker en reventa (ilustrativo),
catálogo 261, glosario 149. Integración: finanzas 18 y
deporte 27-28 con títulos reales; finanzas 19 y deporte 29
genéricas."""
import json
import os
import unittest

from crossover import (cba_revenue_split, ensemble_errors,
                       kelly_min_bet, ticket_market_maker)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEnsembleErrors(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_errors.analyze(0)
        self.assertEqual(a["period"], "test 2022-2026")
        self.assertEqual(a["totals"]["n"], 11287)
        self.assertAlmostEqual(a["totals"]["brier_grand"],
                               0.21385, places=5)
        strong = a["strong_bin"]
        self.assertEqual(strong["n"], 830)
        self.assertAlmostEqual(strong["mean_p_fav"], 0.8409,
                               places=4)
        self.assertAlmostEqual(strong["fav_win_rate"], 0.8892,
                               places=4)
        self.assertAlmostEqual(strong["gap"], 0.0482, places=4)
        self.assertAlmostEqual(a["coin_bin"]["gap"], -0.0153,
                               places=4)
        self.assertEqual(a["worst_gap"]["bin"], "80–90 %")
        miss = a["biggest_miss"]
        self.assertAlmostEqual(miss["p_winner"], 0.0440,
                               places=4)
        self.assertEqual(miss["tourney"], "Roland Garros")
        with open(os.path.join(DOCS, "data",
                               "ensemble_errors.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         ensemble_errors.REAL["rows"])
        self.assertEqual(exported["misses"],
                         ensemble_errors.REAL["misses"])
        self.assertEqual(
            exported["totals"]["test 2022-2026"]["n"], 11287)

    def test_calibration_identities(self):
        for index in (0, 1):
            a = ensemble_errors.analyze(index)
            self.assertAlmostEqual(
                sum(r["share"] for r in a["rows"]), 1.0,
                places=3)
            self.assertAlmostEqual(
                sum(r["error_share"] for r in a["rows"]), 1.0,
                places=3)
            self.assertEqual(
                sum(r["n"] for r in a["rows"]),
                a["totals"]["n"])
            # Tímido arriba en ambos periodos; error difuso.
            self.assertGreater(a["strong_bin"]["gap"], 0.04)
            conc = a["concentration"]
            self.assertLess(conc["top1pct"]["error_share"], 0.05)
            self.assertLess(conc["top10"]["error_share"],
                            conc["top10pct"]["error_share"])
            ps = [m["p_winner"] for m in a["misses"]]
            self.assertEqual(ps, sorted(ps))
        with self.assertRaises(ValueError):
            ensemble_errors.analyze(2)


class TestKellyMinBet(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_min_bet.analyze()
        m = a["main"]
        self.assertAlmostEqual(m["f_kelly"], 0.10, places=12)
        self.assertAlmostEqual(m["stake_kelly"], 50.0, places=9)
        self.assertTrue(m["min_binds"])
        self.assertAlmostEqual(m["f_forced"], 0.20, places=12)
        self.assertAlmostEqual(m["multiple_of_kelly"], 2.0,
                               places=9)
        self.assertGreater(m["g_kelly"], 0.0)
        self.assertLess(m["g_forced"], 0.0)
        self.assertAlmostEqual(m["g_forced"], -0.000138,
                               places=6)
        self.assertTrue(a["skip_beats_forced"])
        self.assertAlmostEqual(a["breakeven_bankroll"], 1000.0,
                               places=6)

    def test_identities(self):
        # Sin mínimo (o bankroll grande) forzado = Kelly.
        a = kelly_min_bet.analyze(min_bet=0.0)
        self.assertFalse(a["main"]["min_binds"])
        self.assertAlmostEqual(a["main"]["g_forced"],
                               a["main"]["g_kelly"], places=12)
        big = kelly_min_bet.analyze(bankroll=5000.0)
        self.assertFalse(big["main"]["min_binds"])
        # Escalera: g forzado crece con el bankroll y se
        # aplana en el Kelly exacto.
        gs = [r["g_forced"] for r in a["ladder"]]
        self.assertEqual(gs, sorted(gs))
        self.assertAlmostEqual(gs[-1], gs[-2], places=12)
        with self.assertRaises(ValueError):
            kelly_min_bet.analyze(bankroll=0.0)


class TestCbaRevenueSplit(unittest.TestCase):
    def test_default_headlines(self):
        a = cba_revenue_split.analyze()
        self.assertAlmostEqual(a["main"]["pool"], 5000.0,
                               places=9)
        self.assertAlmostEqual(a["main"]["cap_per_team"],
                               166.6667, places=4)
        self.assertAlmostEqual(a["main"]["avg_per_player"],
                               11.1111, places=4)
        self.assertAlmostEqual(a["one_pp_value"], 100.0,
                               places=9)
        self.assertAlmostEqual(a["one_pp_cap"], 3.3333,
                               places=4)
        self.assertAlmostEqual(a["cumulative_pool"], 62889.46,
                               places=2)
        shocked = cba_revenue_split.analyze(shock=-0.20)
        self.assertAlmostEqual(shocked["shocked"]["cap_per_team"],
                               133.3333, places=4)
        self.assertAlmostEqual(shocked["fixed_cap_share"], 0.625,
                               places=12)

    def test_identities(self):
        # Fondo + dueños = ingresos; cap crece en la parte.
        for row in cba_revenue_split.analyze()["ladder"]:
            self.assertAlmostEqual(row["pool"] + row["owners"],
                                   row["revenue"], places=9)
        caps = [r["cap_per_team"]
                for r in cba_revenue_split.analyze()["ladder"]]
        self.assertEqual(caps, sorted(caps))
        # Sin shock, cap fijo y parte fija coinciden.
        a = cba_revenue_split.analyze(shock=0.0)
        self.assertAlmostEqual(a["fixed_cap_share"], a["share"],
                               places=12)
        with self.assertRaises(ValueError):
            cba_revenue_split.analyze(share=1.0)


class TestTicketMarketMaker(unittest.TestCase):
    def test_default_headlines(self):
        a = ticket_market_maker.analyze()
        m = a["main"]
        self.assertAlmostEqual(m["ask"], 125.0, places=9)
        self.assertAlmostEqual(m["bid"], 95.0, places=9)
        self.assertAlmostEqual(m["spread"], 30.0, places=9)
        self.assertAlmostEqual(m["fair"], 110.0, places=9)
        self.assertAlmostEqual(m["mid"], m["fair"], places=9)
        self.assertAlmostEqual(a["buyer_all_in"], 137.5,
                               places=9)
        self.assertAlmostEqual(a["seller_net"], 85.5, places=9)
        self.assertAlmostEqual(a["round_trip_cost"], 52.0,
                               places=9)

    def test_identities(self):
        # Sin informados no hay spread; crece con alfa.
        spreads = [r["spread"]
                   for r in ticket_market_maker.analyze()["ladder"]]
        self.assertAlmostEqual(spreads[0], 0.0, places=12)
        self.assertEqual(spreads, sorted(spreads))
        # Sin dispersión de valor tampoco hay spread.
        flat = ticket_market_maker.quotes(
            0.5, v_high=100.0, v_low=100.0)
        self.assertAlmostEqual(flat["spread"], 0.0, places=12)
        with self.assertRaises(ValueError):
            ticket_market_maker.analyze(alpha=1.5)


class TestCatalogWave25(unittest.TestCase):
    def test_integration_and_wave25(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        for wave, repo, tokens in (
                (18, "Finanzas", ("4,1", "8,6", "1,33", "19 %",
                                  "6,20", "−1,14")),
                (27, "Deporte", ("22 %", "92,9", "0,771",
                                 "1,482", "+0,048", "0,379")),
                (28, "Deporte", ("27 %", "4,84", "0,209",
                                 "9,62", "38,8", "38,93"))):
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
        w25 = [e for e in catalog if e["w"] == 25]
        self.assertEqual(len(w25), 12)
        for e in w25:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#errores-ensamble", "#kelly-minimo",
                       "#reparto-cba", "#reventa-market-maker"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'),
                                    2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>27</option><option>28</option>"
                      "<option>29</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
