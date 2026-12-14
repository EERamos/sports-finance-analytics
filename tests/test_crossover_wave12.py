"""Ola 12: localía como precio (NFL real), LMSR ilustrativo, valor
de la siembra (DP exacto, ratings hipotéticos), reparto de ingresos
ilustrativo, catálogo 117, glosario 77."""
import json
import math
import os
import unittest

from crossover import home_advantage, lmsr, revenue_sharing, seeding

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHomeAdvantage(unittest.TestCase):
    def test_real_nfl_anchor(self):
        r = home_advantage.REAL_NFL_HOME
        self.assertEqual((r["games"], r["home_wins"], r["away_wins"],
                          r["ties"]), (1333, 717, 612, 4))
        self.assertAlmostEqual(
            (717 + 0.5 * 4) / 1333, r["p_home"], places=4)
        self.assertAlmostEqual(home_advantage.elo_equivalent(0.5394),
                               27.4, places=1)
        with open(os.path.join(DOCS, "data", "nfl_home.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)["nfl_home"]
        self.assertEqual(exported, r)

    def test_converter_headlines_and_identities(self):
        a = home_advantage.analyze()
        self.assertAlmostEqual(a["p_home"], 0.5388, places=4)
        self.assertAlmostEqual(a["delta_bp"], 388, delta=1)
        self.assertAlmostEqual(a["fair_odds_home"], 1.86, places=2)
        # Sin localía no hay desplazamiento; 100 pts = 64,0 %.
        self.assertEqual(home_advantage.analyze(0)["delta_bp"], 0.0)
        self.assertAlmostEqual(home_advantage.analyze(100)["p_home"],
                               0.6401, places=4)
        # El desplazamiento vale menos con favorito claro.
        self.assertLess(home_advantage.analyze(27, 200)["delta_pp"],
                        a["delta_pp"])
        with self.assertRaises(ValueError):
            home_advantage.analyze(-5)


class TestLmsr(unittest.TestCase):
    def test_default_headlines(self):
        r = lmsr.analyze()
        self.assertAlmostEqual(r["cost"], 28.09, places=2)
        self.assertAlmostEqual(r["avg_price"], 0.5619, places=4)
        self.assertAlmostEqual(r["marginal_after"], 0.6225, places=4)
        self.assertAlmostEqual(r["impact_pp"], 12.25, places=2)
        self.assertAlmostEqual(r["max_maker_loss"], 100 * math.log(2),
                               places=9)

    def test_identities(self):
        # Más liquidez = menos impacto, más subsidio máximo.
        deep = lmsr.analyze(liquidity=500)
        self.assertLess(deep["impact_pp"], lmsr.analyze()["impact_pp"])
        self.assertAlmostEqual(deep["max_maker_loss"],
                               5 * lmsr.analyze()["max_maker_loss"],
                               places=9)
        # Más resultados: precio inicial menor, subsidio b*ln(n).
        four = lmsr.analyze(n_outcomes=4)
        self.assertEqual(four["price_before"], 0.25)
        self.assertAlmostEqual(four["max_maker_loss"],
                               100 * math.log(4), places=9)
        # Precio medio entre el inicial y el marginal.
        r = lmsr.analyze()
        self.assertLess(r["price_before"], r["avg_price"])
        self.assertLess(r["avg_price"], r["marginal_after"])
        with self.assertRaises(ValueError):
            lmsr.analyze(liquidity=0)


class TestSeeding(unittest.TestCase):
    def test_default_headlines(self):
        r = seeding.analyze()
        self.assertEqual(r["permutations"], 40320)
        self.assertAlmostEqual(r["seeded"][0], 0.4059, places=4)
        self.assertAlmostEqual(r["random"][0], 0.3590, places=4)
        self.assertAlmostEqual(r["seed1_gain_pp"], 4.69, places=2)
        self.assertAlmostEqual(r["top2_final_seeded"], 0.3255,
                               places=4)
        self.assertAlmostEqual(r["top2_final_random"], 0.1638,
                               places=4)
        self.assertAlmostEqual(sum(r["seeded"]), 1.0, places=9)
        self.assertAlmostEqual(sum(r["random"]), 1.0, places=9)

    def test_identities(self):
        # Iguales: la siembra vale cero y todo es 1/8.
        flat = seeding.analyze(step=0)
        for p in flat["seeded"] + flat["random"]:
            self.assertAlmostEqual(p, 0.125, places=9)
        self.assertAlmostEqual(flat["seed1_gain_pp"], 0.0, places=9)
        # La mitad alta gana lo que pierde la baja.
        r = seeding.analyze()
        self.assertAlmostEqual(
            r["top_half_gain_pp"],
            -100.0 * sum(r["seeded"][i] - r["random"][i]
                         for i in range(4, 8)), places=9)
        self.assertLess(r["effective_seeded"], r["effective_random"])
        with self.assertRaises(ValueError):
            seeding.analyze(step=-1)


class TestRevenueSharing(unittest.TestCase):
    def test_default_headlines(self):
        r = revenue_sharing.analyze()
        self.assertAlmostEqual(r["gini_before"], 0.260, places=3)
        self.assertAlmostEqual(r["gini_after"], 0.122, places=3)
        self.assertAlmostEqual(r["ratio_before"], 4.21, places=2)
        self.assertAlmostEqual(r["ratio_after"], 1.92, places=2)
        self.assertEqual(r["pool"], 770.0)
        self.assertEqual(r["post"][0], 294.25)
        self.assertEqual(r["post"][7], 153.25)
        self.assertEqual(r["marginal_keep"], 0.65)

    def test_identities(self):
        # Suma cero siempre; sin palancas, nada cambia.
        for s, t in ((0, 0), (0.4, 0.2), (1, 0), (0, 0.6)):
            r = revenue_sharing.analyze(s, t)
            self.assertAlmostEqual(r["total_post"], r["total"],
                                   places=9)
        idle = revenue_sharing.analyze(0, 0)
        self.assertEqual(idle["post"], idle["revenues"])
        # Pool total = igualdad perfecta, incentivo 1/8.
        full = revenue_sharing.analyze(1, 0)
        self.assertAlmostEqual(full["gini_after"], 0.0, places=12)
        self.assertAlmostEqual(full["marginal_keep"], 0.125, places=12)
        with self.assertRaises(ValueError):
            revenue_sharing.analyze(pool_share=1.5)


class TestCatalogWave12(unittest.TestCase):
    def test_wave12_and_sports_wave11_titles(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        w12 = [e for e in catalog if e["w"] == 12]
        self.assertEqual(len(w12), 12)  # ola 14: deporte y finanzas x4 reales
        self.assertEqual({e["r"] for e in w12},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w12:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        # Ola 11 hermana: títulos reales en deporte y finanzas.
        sports11 = [e for e in catalog
                    if e["w"] == 11 and e["r"] == "Deporte"]
        self.assertEqual(len(sports11), 4)
        titles = " ".join(e["t"] for e in sports11)
        for word in ("Penales", "set decisivo", "tiempo extra",
                     "parque"):
            self.assertIn(word, titles)
        fin11 = [e for e in catalog
                 if e["w"] == 11 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin11), 4)
        ftitles = " ".join(e["t"] for e in fin11)
        for word in ("Sahm", "Vivienda", "Sentimiento", "FINRA"):
            self.assertIn(word, ftitles)
        for e in fin11:
            self.assertEqual(e["s"], "En curso · push en cola")
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#localia", "#lmsr", "#siembra", "#reparto"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>11</option><option>12</option><option>13</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
