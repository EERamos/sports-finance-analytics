"""Ola 21: ensamble Elo+saque/resto (ATP real fuera de
muestra), Kelly con line shopping (simulación), lotería del
draft DP exacto (ilustrativo), naming rights anualidad
(ilustrativo), catálogo 182, glosario 113. Integración:
deporte 21 con títulos reales; finanzas 16 y deporte 22/23
genéricas."""
import json
import os
import unittest

from crossover import (draft_lottery, line_shopping, naming_rights,
                       serve_return)
from crossover.media_rights import present_value

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestServeReturn(unittest.TestCase):
    def test_real_table_and_export(self):
        a = serve_return.analyze()
        self.assertEqual(a["best_validation"]["method"],
                         "ensamble w=0,45 (validación)")
        self.assertEqual(a["best_test"]["method"],
                         "ensamble w=0,45 (validación)")
        self.assertAlmostEqual(a["elo"]["test_brier"], 0.21559,
                               places=5)
        self.assertAlmostEqual(a["sr"]["test_brier"], 0.21727,
                               places=5)
        self.assertAlmostEqual(a["ensemble"]["test_brier"],
                               0.21395, places=5)
        self.assertAlmostEqual(a["test_gain"], 0.00164, places=5)
        self.assertEqual((a["k"], a["beta"], a["weight"]),
                         (0.4, 21.5, 0.45))
        self.assertAlmostEqual(a["p_correlation_test"], 0.8364,
                               places=4)
        self.assertEqual(a["missing_serve_stats"], 1424)
        with open(os.path.join(DOCS, "data", "serve_return.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"], serve_return.REAL["rows"])
        self.assertEqual(exported["weight_curve"],
                         serve_return.REAL["weight_curve"])
        self.assertEqual(exported["k_curve"],
                         serve_return.REAL["k_curve"])
        self.assertEqual(exported["validation"]["n"], 8465)
        self.assertEqual(exported["test"]["n"], 11305)

    def test_identities(self):
        # Ratings neutros: punto al saque = 64 % declarado.
        self.assertAlmostEqual(serve_return.serve_point_prob(0, 0),
                               0.64, places=12)
        # Simetría punto/partido y extremos del ensamble.
        self.assertAlmostEqual(serve_return.match_prob(0.5), 0.5,
                               places=12)
        self.assertAlmostEqual(
            serve_return.match_prob(0.52)
            + serve_return.match_prob(0.48), 1.0, places=12)
        self.assertGreater(serve_return.match_prob(0.52), 0.6)
        self.assertAlmostEqual(
            serve_return.ensemble_prob(0.7, 0.4, 0.0), 0.7,
            places=12)
        self.assertAlmostEqual(
            serve_return.ensemble_prob(0.7, 0.4, 1.0), 0.4,
            places=12)
        # k elegido es el mínimo de validación de la curva.
        curve = serve_return.REAL["k_curve"]
        self.assertEqual(min(curve,
                             key=lambda r: r["val_brier_ensemble"])
                         ["k"], 0.4)
        with self.assertRaises(ValueError):
            serve_return.analyze(3)
        with self.assertRaises(ValueError):
            serve_return.match_prob(1.0)


class TestLineShopping(unittest.TestCase):
    def test_default_headlines(self):
        a = line_shopping.analyze()
        self.assertAlmostEqual(a["expected_best"], 2.00322,
                               places=5)
        self.assertAlmostEqual(a["expected_one"], 1.945, places=9)
        self.assertAlmostEqual(a["ev"], 0.10177, places=5)
        self.assertAlmostEqual(a["ev_one"], 0.06975, places=5)
        self.assertAlmostEqual(a["p_top"], 0.40951, places=5)
        self.assertAlmostEqual(a["f_star"], 0.10137, places=5)
        self.assertAlmostEqual(a["f_one"], 0.07373, places=5)
        self.assertGreater(a["growth"], 1.9 * a["growth_one"])

    def test_identities(self):
        # Una casa recupera la distribución supuesta.
        d1 = line_shopping.best_distribution(1)
        self.assertEqual([o for o, _ in d1], [1.91, 1.98, 2.05])
        for (_, q), (_, q0) in zip(d1, line_shopping.QUOTES):
            self.assertAlmostEqual(q, q0, places=12)
        # Distribución suma 1 y mejor esperada crece con N,
        # acotada por la cuota tope.
        for n in (1, 2, 5, 10, 50):
            d = line_shopping.best_distribution(n)
            self.assertAlmostEqual(sum(q for _, q in d), 1.0,
                                   places=12)
        es = [r["expected_best"]
              for r in line_shopping.analyze()["ladder"]]
        self.assertEqual(es, sorted(es))
        self.assertLess(es[-1], 2.05)
        # P(ver el tope) = 1 - 0,9^N exacto.
        self.assertAlmostEqual(
            line_shopping.analyze(n_books=3)["p_top"],
            1.0 - 0.9 ** 3, places=12)
        # Sin ventaja ni con la mejor: Kelly cero.
        self.assertEqual(line_shopping.analyze(p=0.40)["f_star"],
                         0.0)
        with self.assertRaises(ValueError):
            line_shopping.analyze(n_books=0)


class TestDraftLottery(unittest.TestCase):
    def test_default_headlines(self):
        a = draft_lottery.analyze()
        self.assertAlmostEqual(a["p_first_worst"], 10 / 55,
                               places=12)
        self.assertAlmostEqual(a["rows"][0]["p_top_drawn"],
                               0.6408, places=4)
        self.assertAlmostEqual(a["expected_worst"], 3.3232,
                               places=4)
        self.assertAlmostEqual(a["flat_expected"], 4.0, places=9)
        self.assertAlmostEqual(a["tanking_premium_5_to_1"],
                               1.3488, places=4)

    def test_identities(self):
        # Cada pick y cada equipo suman 1 (DP exacto).
        probs = draft_lottery.pick_probabilities(1.0)
        for i in range(10):
            self.assertAlmostEqual(sum(probs[i]), 1.0, places=12)
        for j in range(10):
            self.assertAlmostEqual(
                sum(probs[i][j] for i in range(10)), 1.0,
                places=12)
        # Plano: P(pick 1) igual para todos; la prima de
        # tanking NO es cero (orden de reserva), declarado.
        flat = draft_lottery.analyze(alpha=0.0)
        self.assertAlmostEqual(flat["p_first_worst"], 0.1,
                               places=12)
        self.assertAlmostEqual(flat["tanking_premium_5_to_1"],
                               4 / 3, places=9)
        # Más inclinación: más P(1) al peor y prima creciente
        # desde alpha=1.
        ladder = draft_lottery.analyze()["ladder"]
        ps = [r["p_first_worst"] for r in ladder]
        self.assertEqual(ps, sorted(ps))
        self.assertGreater(ladder[-1]["tanking_premium_5_to_1"],
                           ladder[2]["tanking_premium_5_to_1"])
        with self.assertRaises(ValueError):
            draft_lottery.analyze(alpha=-1.0)


class TestNamingRights(unittest.TestCase):
    def test_default_headlines(self):
        a = naming_rights.analyze()
        self.assertAlmostEqual(a["pv"], 122.34, places=2)
        self.assertAlmostEqual(a["pv_no_hazard"], 132.30,
                               places=2)
        self.assertAlmostEqual(a["hazard_cost"], 9.96, places=2)
        self.assertAlmostEqual(a["nominal_total"], 268.70,
                               places=2)
        self.assertAlmostEqual(a["pv_share_nominal"], 0.4553,
                               places=4)

    def test_identities(self):
        # Sin hazard: anualidad de derechos de medios (ola 7).
        a = naming_rights.analyze(hazard=0.0)
        self.assertAlmostEqual(
            a["pv"], present_value(10.0, 0.03, 0.08, 20),
            places=12)
        self.assertEqual(a["hazard_cost"], 0.0)
        # g = r y sin hazard: cada pago vale el fee inicial.
        b = naming_rights.analyze(growth=0.08, discount=0.08,
                                  hazard=0.0)
        self.assertAlmostEqual(b["pv"], 200.0, places=9)
        # Plazo más largo: PV sube, PV por año baja.
        ladder = naming_rights.analyze()["ladder"]
        pvs = [r["pv"] for r in ladder]
        per = [r["pv_per_year"] for r in ladder]
        self.assertEqual(pvs, sorted(pvs))
        self.assertEqual(per, sorted(per, reverse=True))
        with self.assertRaises(ValueError):
            naming_rights.analyze(hazard=1.0)


class TestCatalogWave21(unittest.TestCase):
    def test_integration_and_wave21(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        sp21 = [e for e in catalog
                if e["w"] == 21 and e["r"] == "Deporte"]
        self.assertEqual(len(sp21), 4)
        notes = " ".join(e["n"] for e in sp21)
        for token in ("0,222", "0,152", "0,129", "+1,51",
                      "−3,00/100", "+0,318", "15-19", "0,824"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w21 = [e for e in catalog if e["w"] == 21]
        self.assertEqual(len(w21), 12)  # ola 30: finanzas 21 x4 reales
        for e in w21:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#saque-resto", "#line-shopping",
                       "#loteria-draft", "#naming-rights"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'),
                                    2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>21</option><option>22</option>"
                      "<option>23</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
