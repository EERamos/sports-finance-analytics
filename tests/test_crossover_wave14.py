"""Ola 14: viaje/husos (anclas reales + supuesto), parlay cópula
gaussiana (simulación), tabla de canje draft (curva real, canje
hipotético), Elo-Markov (simulación), catálogo 117, glosario 77.
Integración: finanzas ola 12 y deporte ola 13 con títulos reales;
finanzas 13 y deporte 15 genéricas (en curso, sin inventar)."""
import json
import os
import unittest

from crossover import draft_trade, elo_markov, parlay, travel_edge

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestTravelEdge(unittest.TestCase):
    def test_default_headlines(self):
        a = travel_edge.analyze()
        self.assertAlmostEqual(a["shift"], -29.7, places=9)
        self.assertAlmostEqual(a["p"], 0.4574, places=4)
        self.assertAlmostEqual(a["delta_bp"], -426, delta=1)
        self.assertAlmostEqual(a["fair_odds"], 2.19, places=2)
        mirror = travel_edge.analyze(home=1, rest_diff=3, tz_hours=0)
        self.assertAlmostEqual(mirror["shift"], 45.1, places=9)
        self.assertAlmostEqual(mirror["p"], 0.5645, places=4)

    def test_identities(self):
        # Sin calendario: precio neutral exacto.
        neutral = travel_edge.analyze(home=0, rest_diff=0, tz_hours=0)
        self.assertEqual(neutral["p"], 0.5)
        self.assertEqual(neutral["delta_bp"], 0.0)
        # Solo localía reproduce el ancla de la ola 12 (53,9 %).
        home = travel_edge.analyze(home=1, rest_diff=0, tz_hours=0)
        self.assertAlmostEqual(home["p"], 0.5394, places=4)
        # Precio de huso 0 elimina el viaje; el supuesto es del lector.
        free = travel_edge.analyze(elo_per_tz_hour=0)
        self.assertEqual(free["travel_shift"], 0.0)
        with self.assertRaises(ValueError):
            travel_edge.analyze(home=2)
        with self.assertRaises(ValueError):
            travel_edge.analyze(tz_hours=-1)


class TestParlay(unittest.TestCase):
    def test_default_headlines(self):
        a = parlay.analyze()
        self.assertAlmostEqual(a["joint"], 0.3671, places=4)
        self.assertAlmostEqual(a["independent"], 0.3025, places=9)
        self.assertAlmostEqual(a["fair_odds"], 2.72, places=2)
        self.assertAlmostEqual(a["product_fair_odds"], 3.31, places=2)
        self.assertAlmostEqual(a["offered_naive"], 2.98, places=2)
        self.assertAlmostEqual(a["ev_naive"], 0.0953, places=4)
        self.assertAlmostEqual(a["uplift_pct"], 21.4, delta=0.1)

    def test_identities(self):
        # rho=0: la cópula es el producto; EV = -margen compuesto.
        ind = parlay.analyze(rho=0.0)
        self.assertAlmostEqual(ind["joint"], ind["independent"],
                               places=12)
        self.assertAlmostEqual(ind["ev_naive"], 0.95 ** 2 - 1,
                               places=9)
        # rho negativo: conjunta bajo el producto, EV muy negativo.
        neg = parlay.analyze(rho=-0.4)
        self.assertAlmostEqual(neg["joint"], 0.2383, places=4)
        self.assertLess(neg["ev_naive"], -0.28)
        # Monotonía en rho y simetría de patas.
        joints = [parlay.joint_prob(rho=r)
                  for r in (-0.8, -0.4, 0.0, 0.4, 0.8)]
        self.assertEqual(joints, sorted(joints))
        self.assertAlmostEqual(parlay.joint_prob(0.6, 0.4, 0.3),
                               parlay.joint_prob(0.4, 0.6, 0.3),
                               places=9)
        # Fréchet: la conjunta vive entre max(0,p1+p2-1) y min(p1,p2).
        self.assertLessEqual(parlay.joint_prob(rho=0.9), 0.55)
        with self.assertRaises(ValueError):
            parlay.joint_prob(rho=1.0)


class TestDraftTrade(unittest.TestCase):
    def test_real_curve_and_export(self):
        self.assertAlmostEqual(draft_trade.chart_points(1), 1000.0,
                               places=9)
        self.assertAlmostEqual(draft_trade.chart_points(10), 606,
                               delta=1)
        self.assertAlmostEqual(draft_trade.chart_points(32), 407,
                               delta=1)
        self.assertAlmostEqual(draft_trade.chart_points(256), 50,
                               delta=1)
        with open(os.path.join(DOCS, "data", "draft_trade.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["fit"]["a"], draft_trade.FIT["a"])
        self.assertEqual(exported["fit"]["b"], draft_trade.FIT["b"])
        self.assertEqual(exported["fit"]["n"], 9079)
        for pick, pts in exported["chart"].items():
            self.assertAlmostEqual(
                draft_trade.chart_points(int(pick)), pts, delta=1)

    def test_hypothetical_trade_headlines(self):
        a = draft_trade.analyze()
        self.assertAlmostEqual(a["give_value"], 46.8, delta=0.1)
        self.assertAlmostEqual(a["receive_value"], 66.1, delta=0.1)
        self.assertAlmostEqual(a["surplus"], 19.3, delta=0.1)
        self.assertAlmostEqual(a["surplus_pct"], 41.2, delta=0.1)
        self.assertAlmostEqual(a["give_stars"], 0.4722, places=4)
        self.assertAlmostEqual(a["receive_stars"], 0.576, places=3)
        # Canje 1x1 a pick peor: excedente negativo; sin B funciona.
        down = draft_trade.analyze(give=10, receive_a=20, receive_b=0)
        self.assertLess(down["surplus"], 0)
        self.assertEqual(down["received"], [20])
        with self.assertRaises(ValueError):
            draft_trade.analyze(receive_a=0, receive_b=0)
        with self.assertRaises(ValueError):
            draft_trade.pick_value(300)


class TestEloMarkov(unittest.TestCase):
    def test_default_headlines(self):
        a = elo_markov.analyze()
        self.assertAlmostEqual(a["mean"], 0.0, places=6)
        self.assertAlmostEqual(a["sd"], 99.2, delta=0.5)
        self.assertAlmostEqual(a["sd_formula"], 100.0, places=9)
        self.assertAlmostEqual(a["p_top200"], 0.0377, places=4)
        self.assertAlmostEqual(a["half_life"], 3.11, places=2)
        self.assertEqual(a["mixing"], 21)
        self.assertAlmostEqual(sum(a["stationary"]), 1.0, places=9)

    def test_identities(self):
        # Filas de transición suman 1; estacionaria es punto fijo.
        P = elo_markov.transition()
        for row in P:
            self.assertAlmostEqual(sum(row), 1.0, places=12)
        pi = elo_markov.stationary()
        nxt = [sum(pi[i] * P[i][j] for i in range(13))
               for j in range(13)]
        for x, y in zip(pi, nxt):
            self.assertAlmostEqual(x, y, places=9)
        # Menos reversión: pool más ancho y memoria más larga.
        slow = elo_markov.analyze(theta=0.05)
        self.assertAlmostEqual(slow["sd"], 149.7, delta=0.5)
        self.assertEqual(slow["mixing"], 55)
        self.assertGreater(slow["sd"], elo_markov.analyze()["sd"])
        with self.assertRaises(ValueError):
            elo_markov.analyze(theta=0)


class TestCatalogWave14(unittest.TestCase):
    def test_integration_and_wave14(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        # Finanzas ola 12: 4 títulos reales con sus titulares.
        fin12 = [e for e in catalog
                 if e["w"] == 12 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin12), 4)
        notes = " ".join(e["n"] for e in fin12)
        for token in ("+0,14 pp", "0,90 %", "1,075 %", "3,855 %",
                      "−44,7 %", "−51,9 %", "$84,21", "+3,03 %"):
            self.assertIn(token, notes)
        # Deporte ola 13: 4 títulos reales con sus titulares.
        sp13 = [e for e in catalog
                if e["w"] == 13 and e["r"] == "Deporte"]
        self.assertEqual(len(sp13), 4)
        notes = " ".join(e["n"] for e in sp13)
        for token in ("19,8 %", "+11,86", "−11,18", "0,964", "0,951",
                      "+0,017"):
            self.assertIn(token, notes)
        # En curso sin inventar: finanzas 14 y deporte 16/17
        # genéricas (ola 16 integra finanzas 13 y deporte 15).
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w14 = [e for e in catalog if e["w"] == 14]
        self.assertEqual(len(w14), 12)  # ola 18: finanzas 14 x4 reales
        for e in w14:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#viaje", "#parlay", "#canje-draft",
                       "#elo-markov"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>13</option><option>14</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
