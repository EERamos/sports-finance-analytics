"""Ola 33: Bo5 contra Bo3 (ATP real), Kelly rebalanceo
(simulación), reventa PSL y calendario parachute
(ilustrativos), catálogo 321, glosario 185. Integración:
deporte 37 con títulos reales 140-143; finanzas 23 y
deporte 38 genéricas."""
import json
import math
import os
import unittest

from crossover import (ensemble_format_gap, kelly_rebalancing,
                       parachute_schedule, psl_resale_fee)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestFormatGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_format_gap.analyze()
        row = a["row"]
        self.assertEqual((row["label"], row["bin"]),
                         ("Bo5", "200+"))
        self.assertEqual(row["n"], 524)
        self.assertAlmostEqual(row["gain_brier"], -0.002623,
                               places=6)
        bo3, bo5 = a["summaries"][0], a["summaries"][1]
        self.assertEqual((bo3["chosen_a"], bo5["chosen_a"]),
                         (1.03, 1.52))
        self.assertEqual((bo3["before"]["n"],
                          bo5["before"]["n"]), (9245, 2042))
        self.assertAlmostEqual(bo5["before"]["brier"],
                               0.184139, places=6)
        self.assertAlmostEqual(bo5["after"]["brier"],
                               0.179632, places=6)
        self.assertAlmostEqual(bo5["after"]["log_loss"],
                               0.534534, places=6)
        self.assertAlmostEqual(bo3["after"]["brier"],
                               0.220410, places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_format_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_format_gap.REAL["rows"])
        self.assertEqual(exported["summaries"],
                         ensemble_format_gap.REAL["summaries"])

    def test_identities(self):
        # Celdas cubren ambos periodos; Bo3 gana en sus tres
        # tramos en ambos, Bo5 100-200 y 200+ pierden en
        # ambos; recalibrar conserva el signo y a=1 es
        # identidad; la a por formato vence a la global en
        # Bo5 test y la global empeora Bo3 test.
        rows = ensemble_format_gap.REAL["rows"]
        for period, total in (("test 2022-2026", 11287),
                              ("validación 2018-2021", 8445)):
            sel = [r for r in rows if r["period"] == period]
            self.assertEqual(len(sel), 6)
            self.assertEqual(sum(r["n"] for r in sel), total)
            by = {(r["label"], r["bin"]): r for r in sel}
            for b in ("0–100", "100–200", "200+"):
                self.assertGreater(
                    by[("Bo3", b)]["gain_brier"], 0)
            for b in ("100–200", "200+"):
                self.assertLess(
                    by[("Bo5", b)]["gain_brier"], 0)
        m = ensemble_format_gap
        self.assertAlmostEqual(m.recalibrate(0.7, 1.0), 0.7,
                               places=12)
        self.assertAlmostEqual(
            m.recalibrate(0.7, 1.52)
            + m.recalibrate(0.3, 1.52), 1.0, places=12)
        bo3, bo5 = m.analyze()["summaries"][:2]
        self.assertLess(bo5["after"]["brier"],
                        bo5["global_a"]["brier"])
        self.assertGreater(bo3["global_a"]["brier"],
                           bo3["before"]["brier"])
        with self.assertRaises(ValueError):
            m.analyze(6)


class TestKellyRebalancing(unittest.TestCase):
    def test_headlines(self):
        a = kelly_rebalancing.analyze()
        self.assertAlmostEqual(a["f_naive"], 2.0, places=9)
        self.assertAlmostEqual(a["f_star"], 1.642, places=9)
        self.assertAlmostEqual(a["growth_star"], 0.072671,
                               places=6)
        self.assertAlmostEqual(a["growth_naive"], 0.067805,
                               places=6)
        self.assertAlmostEqual(a["growth_frictionless"], 0.08,
                               places=9)
        ladder = {r["label"]: r for r in a["ladder"]}
        self.assertAlmostEqual(
            ladder["semanal supuesto"]["growth_star"],
            0.070948, places=6)
        self.assertAlmostEqual(
            ladder["trimestral supuesto"]["growth_star"],
            0.071007, places=6)

    def test_identities(self):
        k = kelly_rebalancing
        # Sin costo ni deriva (tau->0, kappa=0) se recupera
        # Merton; costo cae con tau, deriva crece con tau;
        # f* cae al subir kappa; tau* minimiza fricción.
        self.assertAlmostEqual(
            k.growth(2.0, 0.0, 1e-9), 0.08, delta=1e-6)
        self.assertGreater(k.cost_drag(1.6, 0.005, 1 / 52),
                           k.cost_drag(1.6, 0.005, 0.25))
        self.assertLess(k.drift_penalty(1.6, 1 / 52),
                        k.drift_penalty(1.6, 0.25))
        fs = [k.optimal_f(x, 1 / 12)
              for x in (0.0, 0.005, 0.02)]
        self.assertEqual(fs, sorted(fs, reverse=True))
        tau = k.optimal_tau(1.642, 0.005)
        fric = lambda t: (k.cost_drag(1.642, 0.005, t)
                          + k.drift_penalty(1.642, t))
        self.assertLess(fric(tau), fric(tau / 2))
        self.assertLess(fric(tau), fric(tau * 2))
        with self.assertRaises(ValueError):
            k.analyze(0.005, 0.5)


class TestPslResaleFee(unittest.TestCase):
    def test_headlines(self):
        a = psl_resale_fee.analyze()
        self.assertAlmostEqual(a["seller_net"], 26500.0,
                               places=9)
        self.assertAlmostEqual(a["fee_total"], 3500.0, places=9)
        self.assertAlmostEqual(a["net_gain_pct"], 0.06,
                               places=9)
        self.assertAlmostEqual(a["breakeven_price"],
                               28333.333333, places=6)
        self.assertAlmostEqual(a["net_cagr"], 0.005844,
                               places=6)
        self.assertAlmostEqual(a["price_cagr"], 0.018399,
                               places=6)

    def test_identities(self):
        p = psl_resale_fee
        # En el equilibrio el neto es el original; cuota 0
        # solo deja el fijo; neto cae y equilibrio sube con
        # la cuota.
        for fee in p.LADDER_FEE:
            self.assertAlmostEqual(
                p.seller_net(p.breakeven_price(25000.0, fee),
                             fee), 25000.0, places=9)
        self.assertAlmostEqual(p.seller_net(30000.0, 0.0),
                               29500.0, places=9)
        nets = [r["seller_net"] for r in p.analyze()["ladder"]]
        self.assertEqual(nets, sorted(nets, reverse=True))
        with self.assertRaises(ValueError):
            p.analyze(1.0)


class TestParachuteSchedule(unittest.TestCase):
    def test_headlines(self):
        a = parachute_schedule.analyze()
        self.assertEqual([y["income"] for y in a["years"]],
                         [65.0, 55.0, 30.0])
        self.assertAlmostEqual(a["pv_parachute"], 105.382818,
                               places=6)
        self.assertEqual([y["advantage"] for y in a["years"]],
                         [6.5, 5.5, 3.0])
        self.assertAlmostEqual(a["years"][0]["wage_coverage"],
                               1.547619, places=6)
        self.assertAlmostEqual(a["year4_coverage"], 0.238095,
                               places=6)
        self.assertAlmostEqual(a["cliff_no_parachute_pct"],
                               -0.9, places=9)

    def test_identities(self):
        s = parachute_schedule
        # Escala 0: sin parachute, ingreso = segunda; PV
        # lineal en la escala; ingreso = segunda + parachute
        # cada año; cobertura cae año a año.
        zero = s.analyze(0.0)
        self.assertEqual(zero["pv_parachute"], 0.0)
        self.assertTrue(all(y["income"] == 10.0
                            for y in zero["years"]))
        self.assertAlmostEqual(s.analyze(0.5)["pv_parachute"],
                               s.analyze()["pv_parachute"] / 2,
                               places=9)
        a = s.analyze()
        for y in a["years"]:
            self.assertAlmostEqual(
                y["income"], 10.0 + y["parachute"], places=9)
        cov = [y["wage_coverage"] for y in a["years"]]
        self.assertEqual(cov, sorted(cov, reverse=True))
        with self.assertRaises(ValueError):
            s.analyze(-1)


class TestCatalogWave33(unittest.TestCase):
    def test_integration_and_wave33(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 37 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("140", "60,3", "38,1", "141", "107",
                      "7,1", "142", "67,5", "143", "166,7",
                      "0,724", "plate_x/z"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w33 = [e for e in catalog
               if e["w"] == 33 and e["r"] == "Cruces"]
        self.assertEqual(len(w33), 4)
        for e in w33:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-brecha", "#kelly-rebalanceo",
                       "#psl-reventa", "#parachute-calendario"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>36</option><option>37</option>"
                      "<option>38</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
