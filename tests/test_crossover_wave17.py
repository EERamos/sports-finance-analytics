"""Ola 17: multiplicador por margen Elo (ATP real fuera de
muestra), cobertura escalonada de futuro (simulación),
descubrimiento de precio (simulación), suavizado del cap y
escrow (ilustrativo), catálogo 141, glosario 89. Integración:
deporte 16 y 17 con títulos reales; finanzas 14 y deporte 18
genéricas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (cap_smoothing, elo_mov, futures_hedge,
                       price_discovery)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloMov(unittest.TestCase):
    def test_real_table_and_export(self):
        a = elo_mov.analyze()
        self.assertEqual(a["best_validation"]["alpha"], 0.4)
        self.assertAlmostEqual(a["row"]["val_brier"], 0.21757,
                               places=5)
        self.assertAlmostEqual(a["row"]["test_brier"], 0.21717,
                               places=5)
        self.assertAlmostEqual(a["plain"]["test_brier"], 0.21771,
                               places=5)
        self.assertAlmostEqual(a["test_gain_vs_plain"], 0.00054,
                               places=5)
        self.assertAlmostEqual(a["multipliers"][1], 0.68, places=9)
        self.assertAlmostEqual(a["multipliers"][2], 1.08, places=9)
        self.assertAlmostEqual(a["multipliers"][3], 1.48, places=9)
        with open(os.path.join(DOCS, "data", "elo_mov.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["incomplete"], 952)
        self.assertEqual(exported["rows"], elo_mov.REAL["rows"])
        self.assertEqual(exported["sensitivity"],
                         elo_mov.REAL["sensitivity"])

    def test_margin_parsing_and_curve(self):
        self.assertEqual(elo_mov.set_margin("6-4 6-4"), 2)
        self.assertEqual(elo_mov.set_margin("6-4 3-6 7-6(5)"), 1)
        self.assertEqual(elo_mov.set_margin("6-4 6-4 6-4"), 3)
        self.assertIsNone(elo_mov.set_margin("6-4 0-0 RET"))
        self.assertIsNone(elo_mov.set_margin("4-1 RET"))
        # Incompleto: multiplicador neutro a cualquier alfa.
        self.assertEqual(elo_mov.multiplier(0.8, None), 1.0)
        by_alpha = {r["alpha"]: r for r in elo_mov.REAL["rows"]}
        # El margen ayuda; exagerarlo (alfa=0,8) devuelve la ganancia.
        self.assertLess(by_alpha[0.4]["test_brier"],
                        by_alpha[0.0]["test_brier"])
        self.assertGreater(by_alpha[0.8]["test_brier"],
                           by_alpha[0.4]["test_brier"])
        with self.assertRaises(ValueError):
            elo_mov.analyze(alpha=0.45)


class TestFuturesHedge(unittest.TestCase):
    def test_default_headlines(self):
        a = futures_hedge.analyze()
        self.assertAlmostEqual(a["locked_ladder"], 222.57, delta=0.01)
        self.assertAlmostEqual(a["total_hedge_staked"], 577.43,
                               delta=0.01)
        self.assertAlmostEqual(a["locked_first_round"], 18.19,
                               delta=0.01)
        self.assertAlmostEqual(a["locked_last_round"], 496.84,
                               delta=0.01)
        exits = [r["profit_if_out_here"] for r in a["rows"]]
        self.assertAlmostEqual(exits[0], -70.45, delta=0.01)
        self.assertAlmostEqual(exits[1], -17.19, delta=0.01)
        self.assertAlmostEqual(exits[2], 73.36, delta=0.01)

    def test_identities(self):
        a = futures_hedge.analyze()
        # Escalera completa: campeón y no campeón pagan lo mismo.
        self.assertAlmostEqual(a["profit_champion"],
                               a["profit_not_champion"], places=9)
        self.assertAlmostEqual(a["rows"][-1]["profit_if_out_here"],
                               a["locked_ladder"], places=9)
        # Sin margen se bloquea más; bloquear tarde > escalera >
        # bloquear en la primera ronda.
        self.assertGreater(
            futures_hedge.analyze(margin=0.0)["locked_ladder"],
            a["locked_ladder"])
        self.assertGreater(a["locked_last_round"],
                           a["locked_ladder"])
        self.assertGreater(a["locked_ladder"],
                           a["locked_first_round"])
        with self.assertRaises(ValueError):
            futures_hedge.analyze(odds0=1.0)
        with self.assertRaises(ValueError):
            futures_hedge.analyze(p_final=0.05)


class TestPriceDiscovery(unittest.TestCase):
    def test_default_headlines(self):
        a = price_discovery.analyze()
        self.assertAlmostEqual(a["ev_at_zero"], 0.2381, delta=0.0001)
        self.assertAlmostEqual(a["ev_one_half_life"], 0.0766,
                               delta=0.0001)
        self.assertAlmostEqual(a["t_breakeven_min"], 68.3, delta=0.1)
        self.assertAlmostEqual(a["lmsr_shares_to_mid"], 30.23,
                               delta=0.01)
        self.assertAlmostEqual(a["lmsr_cost_to_mid"], 16.25,
                               delta=0.01)

    def test_identities(self):
        a = price_discovery.analyze()
        # La brecha se parte a la mitad por vida media, exacta.
        gaps = [r["gap_pp"] for r in a["rows"]]
        self.assertAlmostEqual(gaps[0], 15.0, places=9)
        self.assertAlmostEqual(gaps[2], 7.5, places=9)
        self.assertAlmostEqual(gaps[3], 3.75, places=9)
        # EV estrictamente decreciente; en el breakeven, cero.
        evs = [r["ev"] for r in a["rows"]]
        self.assertEqual(evs, sorted(evs, reverse=True))
        # Sin margen nunca se agota; con margen enorme, ni en t=0.
        self.assertTrue(math.isinf(
            price_discovery.analyze(margin=0.0)["t_breakeven_min"]))
        self.assertEqual(
            price_discovery.analyze(margin=0.5)["t_breakeven_min"],
            0.0)
        # Doble b: doble flujo para el mismo movimiento LMSR.
        self.assertAlmostEqual(
            price_discovery.analyze(liquidity_b=200.0)
            ["lmsr_shares_to_mid"],
            2 * a["lmsr_shares_to_mid"], places=9)
        with self.assertRaises(ValueError):
            price_discovery.analyze(p0=0.65, p1=0.65)


class TestCapSmoothing(unittest.TestCase):
    def test_default_headlines(self):
        a = cap_smoothing.analyze()
        self.assertAlmostEqual(a["cap_year1"], 166.67, delta=0.01)
        self.assertAlmostEqual(a["pool_cap_year2"], 225.0, places=9)
        self.assertAlmostEqual(a["smoothed_cap_year2"], 183.33,
                               delta=0.01)
        self.assertAlmostEqual(a["escrow_peak"], 2.71, delta=0.01)
        self.assertEqual(a["escrow_peak_year"], 5)
        self.assertAlmostEqual(a["escrow_peak_pct_payroll"], 0.371,
                               delta=0.001)
        self.assertEqual(a["catch_up_year"], 6)
        self.assertFalse(a["withhold_covers_peak"])

    def test_identities(self):
        # Sin tope de crecimiento no hay escrow que acumular.
        a = cap_smoothing.analyze(max_growth=1.0)
        self.assertAlmostEqual(a["escrow_peak"], 0.0, places=9)
        # Salto negativo: el escrow queda negativo (adelanto).
        b = cap_smoothing.analyze(shock=-0.20)
        self.assertAlmostEqual(b["smoothed_cap_year2"], 150.0,
                               places=9)
        self.assertLess(b["escrow_final"], 0.0)
        # El cap suavizado nunca crece más del tope entre años.
        rows = cap_smoothing.analyze()["rows"]
        for prev, cur in zip(rows, rows[1:]):
            self.assertLessEqual(
                cur["smoothed_cap"],
                prev["smoothed_cap"] * 1.10 + 1e-9)
        with self.assertRaises(ValueError):
            cap_smoothing.analyze(share=1.0)


class TestCatalogWave17(unittest.TestCase):
    def test_integration_and_wave17(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        # Deporte ola 16: 4 títulos reales con sus titulares.
        sp16 = [e for e in catalog
                if e["w"] == 16 and e["r"] == "Deporte"]
        self.assertEqual(len(sp16), 4)
        notes = " ".join(e["n"] for e in sp16)
        for token in ("0,302", "0,414", "−0,09", "15,1 %",
                      "−0,056 EPA", "r=0,91"):
            self.assertIn(token, notes)
        # Deporte ola 17: 4 títulos reales con sus titulares.
        sp17 = [e for e in catalog
                if e["w"] == 17 and e["r"] == "Deporte"]
        self.assertEqual(len(sp17), 4)
        notes = " ".join(e["n"] for e in sp17)
        for token in ("0,0040 xT", "1,44", "64,3 %", "64,0 %",
                      "49,4 %", "58,5 %", "+0,049", "1,287",
                      "reconstruido"):
            self.assertIn(token, notes)
        # En curso sin inventar: finanzas 14 y deporte 18.
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w17 = [e for e in catalog if e["w"] == 17]
        self.assertEqual(len(w17), 12)  # ola 24: finanzas 17 real (4)
        for e in w17:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#margen-elo", "#cobertura-futuro",
                       "#descubrimiento-precio", "#suavizado-cap"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>17</option><option>18</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
