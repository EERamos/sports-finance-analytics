"""Ola 28: pesos por año (ATP real), Kelly con shocks
(simulación), play-in y concesiones (ilustrativos),
catálogo 273, glosario 155. Integración: finanzas 20 y
deporte 32 con títulos reales; finanzas 21 y deporte 33
genéricas."""
import json
import os
import unittest

from crossover import (concession_pricing,
                       ensemble_weights_by_year,
                       kelly_correlated_shocks, playin_value)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestWeightsByYear(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_weights_by_year.analyze(8)
        row = a["row"]
        self.assertEqual(row["year"], 2026)
        self.assertEqual(row["n"], 1219)
        self.assertAlmostEqual(row["weights"]["rank"], 0.35)
        self.assertAlmostEqual(row["gain_in_sample"], 0.00109,
                               places=6)
        self.assertEqual(a["total_n"], 19732)
        s = a["stability"]
        self.assertAlmostEqual(s["elo"]["min"], 0.40)
        self.assertAlmostEqual(s["elo"]["max"], 0.60)
        self.assertAlmostEqual(s["elo"]["mean"], 0.4889,
                               places=4)
        self.assertAlmostEqual(s["rank"]["max"], 0.35)
        self.assertAlmostEqual(s["serve_return"]["min"], 0.20)
        with open(os.path.join(
                DOCS, "data", "ensemble_weights_by_year.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         ensemble_weights_by_year.REAL["rows"])
        self.assertEqual(exported["stability"],
                         ensemble_weights_by_year.REAL["stability"])

    def test_in_sample_identities(self):
        # Óptimo in-sample nunca pierde contra congelados;
        # 2021 reproduce el triple congelado; años completos
        # pierden como máximo 0,000255 con pesos congelados.
        rows = ensemble_weights_by_year.REAL["rows"]
        for r in rows:
            self.assertGreaterEqual(r["gain_in_sample"], 0.0)
            w = r["weights"]
            self.assertAlmostEqual(
                w["elo"] + w["rank"] + w["serve_return"], 1.0)
        full = [r for r in rows if r["year"] <= 2025]
        self.assertAlmostEqual(
            max(r["gain_in_sample"] for r in full), 0.000255,
            places=6)
        y2021 = [r for r in rows if r["year"] == 2021][0]
        self.assertEqual(y2021["weights"],
                         {"elo": 0.5, "rank": 0.05,
                          "serve_return": 0.45})
        self.assertEqual(y2021["gain_in_sample"], 0.0)
        with self.assertRaises(ValueError):
            ensemble_weights_by_year.analyze(9)
        with self.assertRaises(ValueError):
            ensemble_weights_by_year.year_row(2000, [])


class TestKellyShocks(unittest.TestCase):
    def test_headlines(self):
        a = kelly_correlated_shocks.analyze()
        self.assertAlmostEqual(a["naive_f"], 0.10, places=9)
        self.assertAlmostEqual(a["f_star"], 0.0755, places=3)
        self.assertAlmostEqual(a["growth_star"], -0.019282,
                               places=5)
        self.assertLess(a["growth_naive"], a["growth_star"])
        self.assertAlmostEqual(a["ladder"][0]["f_star"],
                               0.1191, places=3)
        self.assertAlmostEqual(a["ladder"][2]["f_star"],
                               0.0970, places=3)

    def test_identities(self):
        k = kelly_correlated_shocks
        for rho in k.LADDER_RHO:
            probs = [p for p, _, _ in k.joint_probs(rho)]
            self.assertAlmostEqual(sum(probs), 1.0, places=12)
            self.assertTrue(all(0.0 <= p <= 1.0 for p in probs))
        fs = [r["f_star"] for r in k.analyze()["ladder"]]
        self.assertEqual(fs, sorted(fs, reverse=True))
        # Sin shock: Kelly ingenuo exacto.
        self.assertAlmostEqual(
            k.optimal_f(0.0, shock_size=0.0), 0.10, places=6)
        with self.assertRaises(ValueError):
            k.joint_probs(0.9)


class TestPlayin(unittest.TestCase):
    def test_headlines(self):
        a = playin_value.analyze()
        rows = {r["seed"]: r for r in a["rows"]}
        self.assertAlmostEqual(rows[7]["p_qualify"], 0.8192,
                               places=3)
        self.assertAlmostEqual(rows[8]["p_qualify"], 0.7624,
                               places=3)
        self.assertAlmostEqual(rows[9]["p_qualify"], 0.2376,
                               places=3)
        self.assertAlmostEqual(rows[10]["p_qualify"], 0.1808,
                               places=3)
        self.assertAlmostEqual(rows[7]["ev"], 17.28, places=2)
        self.assertAlmostEqual(a["total_ev_playin"], 44.0,
                               places=9)
        self.assertAlmostEqual(a["total_ev_no_playin"], 44.0,
                               places=9)
        cliffs = {(c["from"], c["to"]): c for c in a["cliffs"]}
        self.assertAlmostEqual(cliffs[(8, 9)]["cliff"], 10.22,
                               places=2)
        self.assertAlmostEqual(cliffs[(10, 11)]["cliff"], 2.89,
                               places=2)
        self.assertAlmostEqual(cliffs[(6, 7)]["cliff"], 12.72,
                               places=2)

    def test_identities(self):
        # Ratings iguales: 7/8 clasifican 75 %, 9/10 25 %;
        # suma de destinos = 1 y total sigue cero-suma.
        a = playin_value.analyze(gap_scale=0.0)
        rows = {r["seed"]: r for r in a["rows"]}
        self.assertAlmostEqual(rows[7]["p_qualify"], 0.75)
        self.assertAlmostEqual(rows[9]["p_qualify"], 0.25)
        for r in a["rows"]:
            self.assertAlmostEqual(sum(r["probs"].values()),
                                   1.0, places=12)
        self.assertAlmostEqual(a["total_ev_playin"],
                               a["total_ev_no_playin"], places=9)
        with self.assertRaises(ValueError):
            playin_value.outcome_probs(5)


class TestConcessions(unittest.TestCase):
    def test_headlines(self):
        a = concession_pricing.analyze()
        self.assertAlmostEqual(a["p_star"], 6.75, places=9)
        self.assertAlmostEqual(a["q_star"], 40577, delta=1)
        self.assertAlmostEqual(a["p_feasible"], 8.834,
                               places=3)
        self.assertAlmostEqual(a["profit_feasible"], 145852,
                               delta=1)
        self.assertAlmostEqual(a["profit_current"], 140000,
                               places=9)
        self.assertGreater(a["q_star"], a["capacity"])

    def test_identities(self):
        c = concession_pricing
        # eps >= -1: sin óptimo interior (modelo roto).
        self.assertIsNone(c.optimal_price(-0.8))
        self.assertIsNone(c.analyze(-0.8)["p_feasible"])
        # eps=-1,2: subir a $18; capacidad llena exacto.
        a = c.analyze(-1.2)
        self.assertAlmostEqual(a["p_star"], 18.0, places=9)
        self.assertAlmostEqual(
            c.quantity(c.capacity_price(-1.8), -1.8), 25000,
            delta=1e-6)
        with self.assertRaises(ValueError):
            c.quantity(10, 0.5)


class TestCatalogWave28(unittest.TestCase):
    def test_integration_and_wave28(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        for wave, repo, tokens in (
                (20, "Finanzas", ("1,38", "4,7", "XLF/XLK",
                                  "22,51", "LXXXIV",
                                  "LXXXVII")),
                (32, "Deporte", ("56,8", "75+", "+2,5",
                                 "−1,74", "81,8", "61,2",
                                 "120", "123"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(rows), 4)
            notes = " ".join(e["n"] + e["t"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w28 = [e for e in catalog if e["w"] == 28]
        self.assertEqual(len(w28), 12)
        for e in w28:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#pesos-por-ano", "#kelly-shocks",
                       "#play-in", "#concesiones"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>31</option><option>32</option>"
                      "<option>33</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
