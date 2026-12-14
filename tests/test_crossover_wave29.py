"""Ola 29: walk-forward (ATP real), Kelly con ingresos
(simulación), piso salarial y regalías (ilustrativos),
catálogo 281, glosario 161. Integración: deporte 33 con
títulos reales; finanzas 21 y deporte 34 genéricas."""
import json
import os
import unittest

from crossover import (ensemble_walk_forward,
                       kelly_income_stream, merch_royalty,
                       salary_floor)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestWalkForward(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_walk_forward.analyze(0)
        row = a["row"]
        self.assertEqual(row["year"], 2019)
        self.assertEqual(row["train_n"], 2518)
        self.assertEqual(row["n"], 2398)
        self.assertAlmostEqual(row["gain_brier"], -0.000115,
                               places=6)
        self.assertEqual((a["wins"], a["ties"], a["losses"]),
                         (0, 5, 3))
        pooled = a["pooled"]
        self.assertEqual(pooled["n"], 17214)
        self.assertAlmostEqual(pooled["gain_brier"], -0.000029,
                               places=6)
        self.assertAlmostEqual(pooled["gain_log_loss"], -0.000041,
                               places=6)
        clean = a["pooled_clean"]
        self.assertEqual(clean["n"], 11287)
        self.assertAlmostEqual(clean["gain_brier"], -0.000015,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_walk_forward.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         ensemble_walk_forward.REAL["rows"])
        self.assertEqual(exported["pooled"],
                         ensemble_walk_forward.REAL["pooled"])
        self.assertEqual(exported["pooled_clean"],
                         ensemble_walk_forward.REAL["pooled_clean"])

    def test_identities(self):
        # Nunca gana un año; el triple expansivo solo difiere
        # del congelado en 2019, 2021 y 2023 (los que pierde);
        # entrenamiento estrictamente anterior y creciente.
        rows = ensemble_walk_forward.REAL["rows"]
        frozen = {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}
        for r in rows:
            self.assertLessEqual(r["gain_brier"], 0.0)
            w = r["weights"]
            self.assertAlmostEqual(
                w["elo"] + w["rank"] + w["serve_return"], 1.0)
            if w == frozen:
                self.assertEqual(r["gain_brier"], 0.0)
        diff = [r["year"] for r in rows if r["weights"] != frozen]
        self.assertEqual(diff, [2019, 2021, 2023])
        trains = [r["train_n"] for r in rows]
        self.assertEqual(trains, sorted(trains))
        self.assertEqual(trains[-1] + rows[-1]["n"], 19732)
        with self.assertRaises(ValueError):
            ensemble_walk_forward.analyze(8)


class TestKellyIncome(unittest.TestCase):
    def test_headlines(self):
        a = kelly_income_stream.analyze()
        self.assertAlmostEqual(a["f_naive"], 0.10, places=9)
        self.assertAlmostEqual(a["f_star"], 0.105, places=9)
        self.assertGreater(a["growth_star"], a["growth_naive"])
        self.assertAlmostEqual(a["f_of_liquid"], 0.20, places=9)
        self.assertAlmostEqual(a["human_ratio_full_liquid"], 9.0,
                               places=9)
        self.assertFalse(a["liquidity_binds"])

    def test_identities(self):
        k = kelly_income_stream
        # Identidad exacta f* = f_Kelly*(1+y); y=0 -> ingenuo.
        for y in (0.0, 0.05, 0.2, 0.5):
            self.assertAlmostEqual(k.optimal_f(y),
                                   0.10 * (1.0 + y), places=9)
        # H/B=9: todo el líquido; por encima, liquidez manda.
        self.assertTrue(k.analyze(human_ratio=10.0)
                        ["liquidity_binds"])
        self.assertAlmostEqual(
            k.analyze(human_ratio=10.0)["f_capped"], 1.0)
        with self.assertRaises(ValueError):
            k.optimal_f(-0.1)


class TestSalaryFloor(unittest.TestCase):
    def test_headlines(self):
        a = salary_floor.analyze()
        self.assertAlmostEqual(a["payroll"], 79.4, places=9)
        self.assertAlmostEqual(a["free_payroll"], 67.2, places=9)
        self.assertAlmostEqual(a["tanking_gain"], 2.065, places=3)
        self.assertAlmostEqual(a["penalty_threshold"], 0.165,
                               places=3)
        self.assertAlmostEqual(a["profit_at_floor"], 91.036,
                               places=3)
        self.assertAlmostEqual(a["profit_tank60_penalty1"],
                               62.818, places=3)

    def test_identities(self):
        s = salary_floor
        # Sobre el umbral el óptimo es exactamente el piso;
        # penalización $1 por $1: costo efectivo = max(P, piso).
        for pen in (0.25, 1.0, 1.5):
            self.assertAlmostEqual(s.analyze(pen)["payroll"], 90.0)
        self.assertAlmostEqual(
            s.profit(60.0, 1.0),
            s.revenue(60.0) + s.draft_value(60.0) - 90.0,
            places=9)
        pays = [r["payroll"] for r in s.analyze()["ladder"]]
        self.assertEqual(pays, sorted(pays))
        with self.assertRaises(ValueError):
            s.profit(-10.0)


class TestMerchRoyalty(unittest.TestCase):
    def test_headlines(self):
        a = merch_royalty.analyze()
        self.assertAlmostEqual(a["royalty"], 2_000_000.0)
        self.assertTrue(a["guarantee_binds"])
        self.assertAlmostEqual(a["effective_rate"], 0.125)
        self.assertAlmostEqual(a["breakeven_units"], 250_000.0)
        self.assertAlmostEqual(a["licensee_profit"], 7_000_000.0)
        self.assertAlmostEqual(a["royalty_per_unit"], 8.0)

    def test_identities(self):
        m = merch_royalty
        # En el equilibrio garantía y variable coinciden; por
        # encima manda la variable y la tasa vuelve al 10 %.
        self.assertAlmostEqual(m.royalty(250_000), 2_000_000.0)
        a = m.analyze(400_000)
        self.assertFalse(a["guarantee_binds"])
        self.assertAlmostEqual(a["effective_rate"], 0.10)
        self.assertAlmostEqual(m.analyze(100_000)
                               ["effective_rate"], 0.25)
        with self.assertRaises(ValueError):
            m.royalty(-1)


class TestCatalogWave29(unittest.TestCase):
    def test_integration_and_wave29(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 33 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("75,4", "124", "bagels", "U", "125",
                      "ECE 1,83", "Vegas", "126", "XBH",
                      "47,12", "127"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w29 = [e for e in catalog if e["w"] == 29]
        self.assertEqual(len(w29), 12)
        for e in w29:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#walk-forward", "#kelly-ingresos",
                       "#piso-salarial", "#regalias-merch"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>32</option><option>33</option>"
                      "<option>34</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
