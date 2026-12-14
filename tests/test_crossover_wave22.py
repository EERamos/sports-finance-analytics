"""Ola 22: gran ensamble (ATP real fuera de muestra), Kelly
correlacionado con límites por casa (simulación), draft de
expansión exacto (ilustrativo), parche de camiseta a CPM
(ilustrativo), catálogo 197, glosario 119. Integración:
finanzas 16 y deporte 22/23 con títulos reales; finanzas 17
y deporte 24 genéricas."""
import json
import os
import unittest

from crossover import (expansion_draft, grand_ensemble,
                       jersey_patch, kelly_book_limits)
from crossover.kelly_correlated import analyze as correlated

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestGrandEnsemble(unittest.TestCase):
    def test_real_table_and_export(self):
        a = grand_ensemble.analyze()
        self.assertEqual(a["weights"], {"elo": 0.5, "rank": 0.05,
                                        "serve_return": 0.45})
        self.assertAlmostEqual(a["elo"]["test_brier"], 0.21555,
                               places=5)
        self.assertAlmostEqual(a["sr_ensemble"]["test_brier"],
                               0.21393, places=5)
        self.assertAlmostEqual(a["grand"]["test_brier"], 0.21385,
                               places=5)
        self.assertAlmostEqual(a["test_gain_vs_elo"], 0.00170,
                               places=5)
        self.assertAlmostEqual(a["test_gain_vs_sr"], 0.00008,
                               places=5)
        self.assertEqual(a["best_test"]["method"],
                         "gran ensamble (validación)")
        self.assertAlmostEqual(
            a["p_correlations_test"]["rank_sr"], 0.7019, places=4)
        with open(os.path.join(DOCS, "data",
                               "grand_ensemble.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         grand_ensemble.REAL["rows"])
        self.assertEqual(exported["weights"],
                         grand_ensemble.REAL["weights"])
        self.assertEqual(exported["validation"]["n"], 8445)
        self.assertEqual(exported["test"]["n"], 11287)

    def test_identities(self):
        # Vértices del simplex recuperan cada modelo solo.
        self.assertAlmostEqual(
            grand_ensemble.grand_prob(0.7, 0.4, 0.6, (1, 0, 0)),
            0.7, places=12)
        self.assertAlmostEqual(
            grand_ensemble.grand_prob(0.7, 0.4, 0.6, (0, 0, 1)),
            0.6, places=12)
        grid = grand_ensemble.simplex_grid()
        self.assertEqual(len(grid), 231)  # C(22,2) con paso 0,05
        for w in grid:
            self.assertAlmostEqual(sum(w), 1.0, places=12)
        self.assertIn((0.5, 0.05, 0.45), grid)
        # La escalera de peso del ranking: validación mínima en
        # el peso elegido (0,05) a la precisión publicada.
        ladder = grand_ensemble.REAL["weight_ladder"]
        self.assertEqual(min(ladder, key=lambda r: r["val_brier"])
                         ["w_rank"], 0.0)  # empate redondeado
        with self.assertRaises(ValueError):
            grand_ensemble.grand_prob(0.7, 0.4, 0.6, (0.5, 0.5, 0.5))
        with self.assertRaises(ValueError):
            grand_ensemble.analyze(4)


class TestKellyBookLimits(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_book_limits.analyze()
        self.assertAlmostEqual(a["f_optimal"], 0.06645, places=5)
        self.assertAlmostEqual(a["f_used"], 0.05, places=12)
        self.assertTrue(a["binds"])
        self.assertEqual(a["books_to_unbind"], 2)
        self.assertAlmostEqual(a["growth_ratio"], 0.9382, places=4)
        self.assertAlmostEqual(a["growth_naive"], 0.004914,
                               places=6)
        self.assertAlmostEqual(a["growth_naive_capped"],
                               a["growth_used"], places=12)
        self.assertGreater(a["growth_naive_capped"],
                           a["growth_naive"])

    def test_identities(self):
        # Sin tope que muerda: óptimo de la ola 13 exacto.
        a = kelly_book_limits.analyze(n_books=5)
        base = correlated(0.55, 0.5)
        self.assertAlmostEqual(a["f_used"], base["f_each"],
                               places=12)
        self.assertAlmostEqual(a["growth_used"],
                               base["growth_optimal"], places=12)
        self.assertFalse(a["binds"])
        # rho=1 y tope 5 %: el óptimo total es Kelly simple.
        b = kelly_book_limits.analyze(rho=1.0)
        self.assertAlmostEqual(b["f_used"], 0.05, places=6)
        self.assertAlmostEqual(b["growth_ratio"], 1.0, places=6)
        # Escalera: más casas, crecimiento no decreciente.
        gs = [r["growth"] for r in a["ladder"]]
        self.assertEqual(gs, sorted(gs))
        with self.assertRaises(ValueError):
            kelly_book_limits.analyze(n_books=0)


class TestExpansionDraft(unittest.TestCase):
    def test_default_headlines(self):
        a = expansion_draft.analyze()
        self.assertEqual(a["protected"], [1, 2, 3, 4, 5, 7, 9])
        self.assertEqual(a["taken"], 11)
        self.assertEqual(a["loss"], 10.0)
        self.assertEqual(a["naive_taken"], 9)
        self.assertEqual(a["naive_loss"], 15.0)
        self.assertEqual(a["saving"], 5.0)
        self.assertIn(8, a["exposed_but_kept"])

    def test_identities(self):
        # Sin dispersión de necesidades: óptima = ingenua.
        a = expansion_draft.analyze(need_scale=0.0)
        self.assertEqual(a["loss"], a["naive_loss"])
        self.assertEqual(a["loss"], 18.0)  # jugador 8 expuesto
        # Pérdida no creciente en K; marginales no monótonos.
        ladder = expansion_draft.analyze()["ladder"]
        losses = [r["loss"] for r in ladder]
        self.assertEqual(losses, sorted(losses, reverse=True))
        marginals = [r["marginal_next"] for r in ladder[:-1]]
        self.assertIn(0.0, marginals)
        self.assertGreater(max(marginals), 0.0)
        # K=14: solo queda expuesto el último.
        b = expansion_draft.analyze(k=14)
        self.assertEqual(b["loss"], 4.0)
        with self.assertRaises(ValueError):
            expansion_draft.analyze(k=15)


class TestJerseyPatch(unittest.TestCase):
    def test_default_headlines(self):
        a = jersey_patch.analyze()
        self.assertAlmostEqual(a["annual_media"], 0.90, places=12)
        self.assertAlmostEqual(a["pv_media"], 4.0248, places=4)
        self.assertAlmostEqual(a["pv_fee"], 4.4720, places=4)
        self.assertAlmostEqual(a["premium_pct"], 11.111, places=3)
        self.assertAlmostEqual(a["breakeven_cpm"], 27.7778,
                               places=4)
        self.assertAlmostEqual(a["breakeven_audience"], 1.1111,
                               places=4)

    def test_identities(self):
        # En el CPM de equilibrio, medios = fee exacto.
        a = jersey_patch.analyze()
        b = jersey_patch.analyze(cpm=a["breakeven_cpm"])
        self.assertAlmostEqual(b["annual_media"], b["fee"],
                               places=12)
        self.assertAlmostEqual(b["pv_media"], b["pv_fee"],
                               places=12)
        # Lineal en audiencia y CPM.
        c = jersey_patch.analyze(audience_millions=2.0)
        self.assertAlmostEqual(c["annual_media"],
                               2 * a["annual_media"], places=12)
        ladder = a["ladder"]
        self.assertEqual([r["annual_media"] for r in ladder],
                         sorted(r["annual_media"] for r in ladder))
        with self.assertRaises(ValueError):
            jersey_patch.analyze(visibility=0.0)


class TestCatalogWave22(unittest.TestCase):
    def test_integration_and_wave22(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin16 = [e for e in catalog
                 if e["w"] == 16 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin16), 4)
        notes = " ".join(e["n"] for e in fin16)
        for token in ("+2,39 %", "1,77 %", "5,89 %", "6,74 tn",
                      "4,75 años", "4,90", "5,31"):
            self.assertIn(token, notes)
        sp22 = [e for e in catalog
                if e["w"] == 22 and e["r"] == "Deporte"]
        self.assertEqual(len(sp22), 4)
        notes = " ".join(e["n"] for e in sp22)
        for token in ("0,101", "52,5 %", "−0,046", "0,265"):
            self.assertIn(token, notes)
        sp23 = [e for e in catalog
                if e["w"] == 23 and e["r"] == "Deporte"]
        self.assertEqual(len(sp23), 4)
        notes = " ".join(e["n"] for e in sp23)
        for token in ("0,135", "15,2 %", "79,4 %", "0,749",
                      "69,3", "9,9 %", "0,608"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w22 = [e for e in catalog if e["w"] == 22]
        self.assertEqual(len(w22), 12)  # ola 32: finanzas 22 real x4
        for e in w22:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#gran-ensamble", "#kelly-limites-casa",
                       "#expansion-draft", "#parche-camiseta"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'),
                                    2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>22</option><option>23</option>"
                      "<option>24</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
