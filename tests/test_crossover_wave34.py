"""Ola 34: Bo5 por brecha (ATP real), Kelly CVaR
(simulación), elasticidad de renovación y sell-on
(ilustrativos), catálogo 333, glosario 191. Integración:
finanzas 23 con títulos reales XCIX-CII; deporte 38 con
144-147; finanzas 24 y deporte 39 genéricas."""
import json
import os
import unittest

from crossover import (ensemble_bo5_gap, kelly_cvar,
                       player_sell_on, renewal_elasticity)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBo5Gap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bo5_gap.analyze()
        row = a["row"]
        self.assertEqual(row["bin"], "200+")
        self.assertEqual(row["chosen_a"], 1.6)
        self.assertEqual(row["gap"]["n"], 524)
        self.assertAlmostEqual(row["gap"]["brier"], 0.090598,
                               places=6)
        self.assertAlmostEqual(row["single"]["brier"],
                               0.090365, places=6)
        test, val = a["summaries"]
        self.assertEqual(a["chosen_a"],
                         {"0–100": 1.5, "100–200": 1.36,
                          "200+": 1.6})
        self.assertEqual(test["raw"]["n"], 2042)
        self.assertAlmostEqual(test["raw"]["brier"],
                               0.184139, places=6)
        self.assertAlmostEqual(test["gap"]["brier"],
                               0.179955, places=6)
        self.assertAlmostEqual(test["single"]["brier"],
                               0.179632, places=6)
        self.assertAlmostEqual(test["gap"]["log_loss"],
                               0.535493, places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_bo5_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_bo5_gap.REAL["rows"])
        self.assertEqual(exported["summaries"],
                         ensemble_bo5_gap.REAL["summaries"])

    def test_identities(self):
        # Celdas Bo5 cubren ambos periodos; en validación
        # partir gana por construcción, en test pierde
        # contra la a única en Brier y log-loss agrupados.
        rows = ensemble_bo5_gap.REAL["rows"]
        for period, total in (("test 2022-2026", 2042),
                              ("validación 2018-2021", 1734)):
            sel = [r for r in rows if r["period"] == period]
            self.assertEqual(len(sel), 3)
            self.assertEqual(
                sum(r["raw"]["n"] for r in sel), total)
        test, val = ensemble_bo5_gap.analyze()["summaries"]
        self.assertLess(val["gap"]["brier"],
                        val["single"]["brier"])
        self.assertGreater(test["gap"]["brier"],
                           test["single"]["brier"])
        self.assertGreater(test["gap"]["log_loss"],
                           test["single"]["log_loss"])
        self.assertLess(test["gap"]["brier"],
                        test["raw"]["brier"])
        with self.assertRaises(ValueError):
            ensemble_bo5_gap.analyze(3)


class TestKellyCvar(unittest.TestCase):
    def test_headlines(self):
        a = kelly_cvar.analyze()
        self.assertAlmostEqual(a["f_kelly"], 2.0, places=9)
        self.assertAlmostEqual(a["f_star"], 0.902140,
                               places=6)
        self.assertAlmostEqual(a["growth_star"], 0.055894,
                               places=6)
        self.assertAlmostEqual(a["growth_kelly"], 0.08,
                               places=9)
        self.assertAlmostEqual(a["cvar_star"], 0.30,
                               places=9)
        self.assertAlmostEqual(a["cvar_kelly"], 0.665085,
                               places=6)
        self.assertAlmostEqual(a["var_star"], 0.224606,
                               places=6)
        self.assertAlmostEqual(a["p_loss30_kelly"], 0.125072,
                               places=6)

    def test_identities(self):
        k = kelly_cvar
        # Límite holgado devuelve Kelly pleno; límite 0
        # apaga; f* crece con el límite; CVaR lineal en f
        # y mayor que VaR al mismo f.
        self.assertAlmostEqual(k.optimal_f(10.0), 2.0,
                               places=9)
        self.assertEqual(k.optimal_f(0.0), 0.0)
        fs = [r["f_star"] for r in k.analyze()["ladder"]]
        self.assertEqual(fs, sorted(fs))
        self.assertAlmostEqual(k.cvar95(1.0) * 2,
                               k.cvar95(2.0), places=12)
        self.assertGreater(k.cvar95(1.0), k.var95(1.0))
        self.assertLess(k.prob_loss_over(0.9),
                        k.prob_loss_over(2.0))
        with self.assertRaises(ValueError):
            k.analyze(-0.1)


class TestRenewalElasticity(unittest.TestCase):
    def test_headlines(self):
        a = renewal_elasticity.analyze()
        self.assertAlmostEqual(a["renewal"], 0.802756,
                               places=6)
        self.assertAlmostEqual(a["revenue"], 883.031101,
                               places=6)
        self.assertAlmostEqual(a["revenue_change_pct"],
                               0.038860, places=6)
        self.assertAlmostEqual(a["breakeven_renewal"],
                               0.772727, places=6)
        ladder = {r["elasticity"]: r for r in a["ladder"]}
        self.assertAlmostEqual(ladder[1.0]["revenue"], 850.0,
                               places=9)
        self.assertAlmostEqual(ladder[1.4]["revenue"],
                               818.204477, places=6)

    def test_identities(self):
        r = renewal_elasticity
        # ε=1 empata a cualquier subida; ingreso cae con
        # ε; ε=0 no pierde renovados.
        for change in (-0.05, 0.10, 0.25):
            self.assertAlmostEqual(
                r.revenue_per_holder(1.0, change), 850.0,
                places=9)
        revs = [x["revenue"] for x in r.analyze()["ladder"]]
        self.assertEqual(revs, sorted(revs, reverse=True))
        self.assertAlmostEqual(r.renewal_rate(0.0), 0.85,
                               places=12)
        with self.assertRaises(ValueError):
            r.analyze(-0.1)


class TestPlayerSellOn(unittest.TestCase):
    def test_headlines(self):
        a = player_sell_on.analyze()
        self.assertAlmostEqual(a["clause_gross"], 6.0,
                               places=9)
        self.assertAlmostEqual(a["clause_profit"], 4.0,
                               places=9)
        self.assertAlmostEqual(a["total_gross"], 16.0,
                               places=9)
        self.assertAlmostEqual(a["total_profit"], 14.0,
                               places=9)
        self.assertAlmostEqual(a["difference"], 2.0,
                               places=9)
        self.assertAlmostEqual(a["breakeven_gross"], 15.0,
                               places=9)
        self.assertAlmostEqual(a["breakeven_profit"], 25.0,
                               places=9)
        self.assertAlmostEqual(a["pv_gross"], 4.762993,
                               places=6)
        self.assertAlmostEqual(a["pv_profit"], 3.175329,
                               places=6)

    def test_identities(self):
        s = player_sell_on
        # Sobre plusvalía no paga si la futura no supera
        # la inicial; la diferencia es pct x inicial
        # cuando hay plusvalía; en el equilibrio el total
        # empata la alternativa.
        self.assertEqual(s.clause_profit(8.0), 0.0)
        self.assertAlmostEqual(s.clause_gross(8.0), 1.6,
                               places=9)
        for fee in (10.0, 20.0, 50.0):
            self.assertAlmostEqual(
                s.clause_gross(fee) - s.clause_profit(fee),
                0.20 * 10.0, places=9)
        a = s.analyze()
        self.assertAlmostEqual(
            10.0 + s.clause_gross(a["breakeven_gross"]), 13.0,
            places=9)
        self.assertAlmostEqual(
            10.0 + s.clause_profit(a["breakeven_profit"]),
            13.0, places=9)
        with self.assertRaises(ValueError):
            s.analyze(-1.0)


class TestCatalogWave34(unittest.TestCase):
    def test_integration_and_wave34(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 23 and e["r"] == "Finanzas"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("XCIX", "NEWORDER", "14,27", "−0,009",
                      "C PPI", "12,79", "8,71", "CI ITA",
                      "9,262x", "XAR", "10,59x", "CII USMV",
                      "5,208x", "11,16", "−19,1", "2,82"):
            self.assertIn(token, notes)
        rows = [e for e in catalog
                if e["w"] == 38 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("144", "0,1229", "0,0447", "145",
                      "−3,42", "146", "40,7", "147", "7,24",
                      "6,88", "0,49"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w34 = [e for e in catalog
               if e["w"] == 34 and e["r"] == "Cruces"]
        self.assertEqual(len(w34), 4)
        for e in w34:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#bo5-brecha", "#kelly-cvar",
                       "#elasticidad-renovacion",
                       "#clausula-venta"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>37</option><option>38</option>"
                      "<option>39</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
