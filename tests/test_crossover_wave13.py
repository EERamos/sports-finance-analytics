"""Ola 13: descanso como precio (NFL real), Kelly correlacionado
ilustrativo, diseño de premios (DP exacto, hipotético), RD Glicko
ilustrativo, catálogo 117, glosario 77."""
import json
import math
import os
import unittest

from crossover import (kelly_correlated, payout_design,
                       rating_uncertainty, rest_edge)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestRestEdge(unittest.TestCase):
    def test_real_nfl_anchor(self):
        r = rest_edge.REAL_NFL_REST
        self.assertEqual(r["games_with_rest"], 1256)
        self.assertEqual((r["more_rest_n"], r["big_diff_n"]),
                         (493, 293))
        self.assertAlmostEqual(r["more_rest_win_pct"], 0.501,
                               places=3)
        self.assertAlmostEqual(r["big_diff_win_pct"], 0.5427,
                               places=4)
        # Pendiente no significativa: |t| < 2, declarado en el sitio.
        self.assertLess(abs(r["slope_pp_per_day"]
                            / r["slope_se_pp"]), 2.0)
        self.assertEqual(sum(b["n"] for b in r["buckets"]), 1256)
        with open(os.path.join(DOCS, "data", "nfl_rest.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)["nfl_rest"]
        self.assertEqual(exported, r)

    def test_converter_headlines_and_identities(self):
        a = rest_edge.analyze()
        self.assertAlmostEqual(a["p_rest"], 0.5259, places=4)
        self.assertAlmostEqual(a["delta_bp"], 259, delta=1)
        self.assertAlmostEqual(a["fair_odds_rest"], 1.90, places=2)
        self.assertEqual(rest_edge.analyze(0)["delta_bp"], 0.0)
        self.assertAlmostEqual(rest_edge.analyze(7)["p_rest"],
                               0.5602, places=4)
        # Signo simétrico y desplazamiento menor con favorito claro.
        self.assertAlmostEqual(rest_edge.analyze(-3)["delta_bp"],
                               -a["delta_bp"], places=6)
        self.assertLess(rest_edge.analyze(3, 6, 200)["delta_pp"],
                        a["delta_pp"])
        with self.assertRaises(ValueError):
            rest_edge.analyze(elo_per_day=-1)


class TestKellyCorrelated(unittest.TestCase):
    def test_default_headlines(self):
        r = kelly_correlated.analyze()
        self.assertAlmostEqual(r["f_each"], 0.0664, places=4)
        self.assertAlmostEqual(r["f_total"], 0.1329, places=4)
        self.assertAlmostEqual(r["f_naive_each"], 0.10, places=9)
        self.assertAlmostEqual(r["growth_optimal"], 0.0067,
                               places=4)
        self.assertAlmostEqual(r["growth_naive"], 0.0049, places=4)
        self.assertAlmostEqual(r["shrink_pct"], 33.6, delta=0.1)

    def test_identities(self):
        # rho=1: una sola apuesta; el ingenuo destruye crecimiento.
        one = kelly_correlated.analyze(rho=1.0)
        self.assertAlmostEqual(one["f_total"], 0.10, places=6)
        self.assertLess(one["growth_naive"], 0)
        self.assertAlmostEqual(one["growth_optimal"],
                               one["growth_single"], places=9)
        # rho=0 simultáneo: algo menos que el Kelly secuencial.
        ind = kelly_correlated.analyze(rho=0.0)
        self.assertLess(ind["f_each"], 0.10)
        self.assertGreater(ind["f_each"], 0.098)
        # rho negativo: cobertura, se apuesta más que el ingenuo.
        hedge = kelly_correlated.analyze(rho=-0.5)
        self.assertGreater(hedge["f_each"], 0.10)
        # Probabilidades conjuntas suman 1 en todo el rango.
        for rho in (-0.5, 0, 0.5, 1.0):
            self.assertAlmostEqual(
                sum(kelly_correlated.joint_probs(0.55, rho)), 1.0,
                places=12)
        with self.assertRaises(ValueError):
            kelly_correlated.joint_probs(0.55, 1.5)


class TestPayoutDesign(unittest.TestCase):
    def test_default_headlines(self):
        r = payout_design.analyze()
        self.assertEqual(r["prizes"]["champion"], 40.0)
        self.assertAlmostEqual(r["ev_top"], 23.95, places=2)
        self.assertAlmostEqual(r["ev_bottom"], 6.02, places=2)
        self.assertAlmostEqual(r["ev_ratio"], 3.98, places=2)
        self.assertAlmostEqual(r["net_bottom"], -3.98, places=2)
        self.assertAlmostEqual(r["net_top"], 13.95, places=2)
        self.assertAlmostEqual(sum(r["evs"]), 100.0, places=9)

    def test_identities(self):
        # Campo igualado: todo EV es la bolsa entre 8, sea cual sea r.
        for ratio in (1.0, 2.0, 3.0):
            flat = payout_design.analyze(ratio=ratio, step=0)
            for ev in flat["evs"]:
                self.assertAlmostEqual(ev, 12.5, places=9)
        # Más convexidad: más campeón, peor débil, suma intacta.
        steep = payout_design.analyze(ratio=3.0)
        self.assertAlmostEqual(steep["prizes"]["champion"], 58.7,
                               places=1)
        self.assertAlmostEqual(steep["ev_ratio"], 9.08, places=2)
        self.assertAlmostEqual(sum(steep["evs"]), 100.0, places=9)
        # r=1 plano: todos cobran 12,5 pase lo que pase.
        plain = payout_design.analyze(ratio=1.0)
        self.assertEqual(set(plain["prizes"].values()), {12.5})
        with self.assertRaises(ValueError):
            payout_design.analyze(ratio=0.5)


class TestRatingUncertainty(unittest.TestCase):
    def test_default_headlines(self):
        r = rating_uncertainty.analyze()
        self.assertAlmostEqual(r["p_point"], 0.6401, places=4)
        self.assertAlmostEqual(r["p_glicko"], 0.6192, places=4)
        self.assertAlmostEqual(r["fair_odds_point"], 1.56, places=2)
        self.assertAlmostEqual(r["fair_odds_glicko"], 1.62, places=2)
        self.assertAlmostEqual(r["p_low"], 0.068, places=3)
        self.assertAlmostEqual(r["p_high"], 0.977, places=3)
        self.assertAlmostEqual(r["kelly_point"], 0.2445, places=4)
        self.assertAlmostEqual(r["kelly_glicko"], 0.2007, places=4)

    def test_identities(self):
        # RD=0 reproduce el Elo puntual y banda degenerada.
        exact = rating_uncertainty.analyze(rd=0)
        self.assertEqual(exact["p_glicko"], exact["p_point"])
        self.assertEqual(exact["band_width_pp"], 0.0)
        # Más RD: precio hacia 50 %, banda más ancha, Kelly menor.
        wide = rating_uncertainty.analyze(rd=350)
        self.assertAlmostEqual(wide["p_glicko"], 0.5951, places=4)
        self.assertLess(wide["kelly_glicko"],
                        rating_uncertainty.analyze()["kelly_glicko"])
        self.assertGreater(wide["band_width_pp"],
                           rating_uncertainty.analyze()
                           ["band_width_pp"])
        # g(RD) decrece de 1; diferencia 0 siempre cotiza 50 %.
        self.assertEqual(rating_uncertainty.glicko_g(0), 1.0)
        self.assertAlmostEqual(
            rating_uncertainty.analyze(diff=0, rd=350)["p_glicko"],
            0.5, places=12)
        with self.assertRaises(ValueError):
            rating_uncertainty.analyze(rd=-10)


class TestCatalogWave13(unittest.TestCase):
    def test_wave13_and_sports_wave12_titles(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        w13 = [e for e in catalog if e["w"] == 13]
        self.assertEqual(len(w13), 12)  # ola 16: finanzas 13 x4 reales
        self.assertEqual({e["r"] for e in w13},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w13:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        # Ola 12 deporte y finanzas: títulos reales (ola 14 integra).
        sports12 = [e for e in catalog
                    if e["w"] == 12 and e["r"] == "Deporte"]
        self.assertEqual(len(sports12), 4)
        titles = " ".join(e["t"] for e in sports12)
        for word in ("Transición", "Break points", "Pateadores",
                     "tercera vuelta"):
            self.assertIn(word, titles)
        fin12 = [e for e in catalog
                 if e["w"] == 12 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin12), 4)
        self.assertNotIn("en construcción",
                         " ".join(e["t"] for e in fin12))
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#descanso", "#kelly-correlacionado",
                       "#premios", "#incertidumbre-elo"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'),
                                    2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>13</option><option>14</option>",
                      html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
