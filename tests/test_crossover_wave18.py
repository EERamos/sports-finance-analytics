"""Ola 18: Elo final apilado con superficie (ATP real fuera de
muestra), Kelly con shrinkage bayesiano (simulación), valor
del bye exacto (hipotético), deducible óptimo (ilustrativo),
catálogo 153, glosario 95. Integración: finanzas 14 y deporte
18 con títulos reales; finanzas 15 y deporte 19 genéricas."""
import json
import os
import unittest

from crossover import (deductible, elo_final, kelly_shrinkage,
                       playoff_bye)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloFinal(unittest.TestCase):
    def test_real_table_and_export(self):
        a = elo_final.analyze()
        self.assertEqual(a["best_validation"]["w"], 0.4)
        self.assertAlmostEqual(a["row"]["val_brier"], 0.21594,
                               places=5)
        self.assertAlmostEqual(a["row"]["test_brier"], 0.21559,
                               places=5)
        self.assertAlmostEqual(a["no_surface"]["test_brier"],
                               0.21717, places=5)
        self.assertAlmostEqual(a["test_gain_vs_no_surface"],
                               0.00158, places=5)
        self.assertAlmostEqual(a["ladder_total_gain"], 0.00368,
                               places=5)
        # w=0,3 empata de hecho en test; no se elige ahí.
        self.assertEqual(a["best_test"]["w"], 0.3)
        with open(os.path.join(DOCS, "data", "elo_final.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"], elo_final.REAL["rows"])
        self.assertEqual(exported["ladder"],
                         elo_final.REAL["ladder"])
        self.assertEqual(exported["sensitivity"],
                         elo_final.REAL["sensitivity"])

    def test_blend_and_ladder_shape(self):
        self.assertAlmostEqual(elo_final.blended_diff(100, 200, 0.4),
                               140.0, places=9)
        self.assertEqual(elo_final.blended_diff(100, 200, 0.0), 100)
        with self.assertRaises(ValueError):
            elo_final.blended_diff(0, 0, 1.5)
        with self.assertRaises(ValueError):
            elo_final.analyze(w=0.45)
        ladder = elo_final.REAL["ladder"]
        test = [r["test_brier"] for r in ladder]
        # Cada perilla suma en test, en orden de la escalera.
        self.assertEqual(test, sorted(test, reverse=True))
        by_w = {r["w"]: r for r in elo_final.REAL["rows"]}
        self.assertGreater(by_w[0.6]["test_brier"],
                           by_w[0.4]["test_brier"])


class TestKellyShrinkage(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_shrinkage.analyze()
        self.assertAlmostEqual(a["p_post"], 0.5267, places=4)
        self.assertAlmostEqual(a["sd_post"], 0.0406, places=4)
        self.assertAlmostEqual(a["f_plugin"], 0.16, places=9)
        self.assertAlmostEqual(a["f_shrink"], 0.0533, places=4)
        self.assertLess(a["g_plugin_at_post"], 0)
        self.assertAlmostEqual(a["g_plugin_at_post"], -0.00436,
                               places=5)
        self.assertAlmostEqual(a["g_shrink_at_post"], 0.00142,
                               places=5)
        self.assertGreater(a["g_shrink_at_post"],
                           a["g_half_at_post"])

    def test_identities(self):
        # Sin prior no hay shrinkage: posterior = estimación.
        a = kelly_shrinkage.analyze(prior_strength=0)
        self.assertAlmostEqual(a["p_post"], 0.58, places=12)
        self.assertAlmostEqual(a["f_shrink"], a["f_plugin"],
                               places=12)
        # Más datos: menos shrinkage, stake mayor.
        b = kelly_shrinkage.analyze(n=500)
        self.assertGreater(b["p_post"], 0.5267)
        self.assertGreater(b["f_shrink"], 0.0533)
        # Ventaja débil con pocos datos: shrinkage casi anula el stake
        # (posterior 60,2/120 = 50,17 % -> f = 0,33 %, no cero exacto;
        # corregido en auditoría del coordinador, ola 18).
        c = kelly_shrinkage.analyze(p_hat=0.51, n=20)
        self.assertAlmostEqual(c["f_shrink"], 0.003333, places=6)
        self.assertLess(c["f_shrink"], c["f_plugin"] / 5)
        # Sin ventaja alguna, shrinkage sí manda cero.
        d = kelly_shrinkage.analyze(p_hat=0.50, n=20)
        self.assertEqual(d["f_shrink"], 0.0)
        with self.assertRaises(ValueError):
            kelly_shrinkage.analyze(odds=1.0)


class TestPlayoffBye(unittest.TestCase):
    def test_default_headlines(self):
        a = playoff_bye.analyze()
        self.assertAlmostEqual(a["rows"][0]["title_bye"], 0.4431,
                               places=4)
        self.assertAlmostEqual(a["rows"][0]["bye_value_pp"], 8.49,
                               places=2)
        self.assertAlmostEqual(a["rows"][1]["bye_value_pp"], 9.17,
                               places=2)
        self.assertAlmostEqual(sum(a["title"]), 1.0, places=12)
        self.assertAlmostEqual(a["top2_title_share"], 0.7522,
                               places=4)

    def test_identities(self):
        # Ratings iguales: bye = un volado menos, 25 % vs 12,5 %.
        a = playoff_bye.analyze(step=0)
        self.assertAlmostEqual(a["rows"][0]["title_bye"], 0.25,
                               places=12)
        self.assertAlmostEqual(a["rows"][0]["bye_value_pp"], 12.5,
                               places=9)
        # Favorito aplastante: el bye casi no protege nada.
        b = playoff_bye.analyze(step=100)
        self.assertLess(b["rows"][0]["bye_value_pp"],
                        playoff_bye.analyze()["rows"][0]
                        ["bye_value_pp"])
        self.assertAlmostEqual(b["rows"][0]["p_extra_round"],
                               0.9468, places=4)
        with self.assertRaises(ValueError):
            playoff_bye.analyze(step=-1)


class TestDeductible(unittest.TestCase):
    def test_default_headlines(self):
        a = deductible.analyze()
        self.assertEqual(a["best"]["deductible"], 30.0)
        self.assertAlmostEqual(a["best"]["premium"], 0.78,
                               places=9)
        self.assertAlmostEqual(a["full_coverage"]["premium"], 3.90,
                               places=9)
        self.assertAlmostEqual(
            a["best"]["certainty_equivalent"], 196.60, places=2)
        self.assertAlmostEqual(a["expected_loss"], 3.0, places=12)

    def test_identities(self):
        # Sin recargo, cobertura total; sin aversión, retener todo.
        self.assertEqual(
            deductible.analyze(loading=0.0)["best"]["deductible"],
            0.0)
        self.assertEqual(
            deductible.analyze(gamma=0.0)["best"]["deductible"],
            60.0)
        # Más recargo: deducible óptimo no baja.
        self.assertGreaterEqual(
            deductible.analyze(loading=0.6)["best"]["deductible"],
            30.0)
        # Prima decreciente en d; costo esperado = recargo + pérdida
        # solo en cobertura total.
        rows = deductible.analyze()["rows"]
        premiums = [r["premium"] for r in rows]
        self.assertEqual(premiums, sorted(premiums, reverse=True))
        with self.assertRaises(ValueError):
            deductible.analyze(wealth=50.0)


class TestCatalogWave18(unittest.TestCase):
    def test_integration_and_wave18(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin14 = [e for e in catalog
                 if e["w"] == 14 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin14), 4)
        notes = " ".join(e["n"] for e in fin14)
        for token in ("11,11 %", "58,4", "99,9", "+1,97 %",
                      "−0,05", "ISM", "2,69 pp", "0,57", "106",
                      "141"):
            self.assertIn(token, notes)
        sp18 = [e for e in catalog
                if e["w"] == 18 and e["r"] == "Deporte"]
        self.assertEqual(len(sp18), 4)
        notes = " ".join(e["n"] for e in sp18)
        for token in ("5×", "+4,25/100", "−2,33", "paciencia",
                      "3,68", "5,49"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w18 = [e for e in catalog if e["w"] == 18]
        self.assertEqual(len(w18), 12)  # ola 25: finanzas 18 real (4)
        for e in w18:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#elo-final", "#kelly-shrinkage",
                       "#bye-playoffs", "#deducible"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>20</option><option>21</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
