"""Ola 58: formato x mes/temporada (ATP real), Kelly
ultimo goleador (simulacion), fondo de medios y datos
retail (ilustrativos), catalogo 589, glosario 335.
Integracion: finanzas 34 CLI-CLIV y deporte 67 260-263
reales; finanzas 35 y deporte 68 genericas."""
import json
import math
import os
import unittest

from crossover import (ensemble_bestof_month_season,
                       kelly_last_scorer,
                       media_backdrop_sponsorship,
                       retail_merch_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofMonthSeason(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_month_season.analyze(5)
        self.assertEqual(a["label"], "Bo5 abr-jun")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.093, places=6)
        self.assertEqual(a["rows"][0]["n"], 466)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0603, places=6)
        self.assertEqual(a["rows"][1]["n"], 775)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.186051, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["Bo5 ene-mar"]["gap"],
                               0.0622, places=6)
        self.assertAlmostEqual(head["Bo5 jul-sep"]["gap"],
                               0.0451, places=6)
        self.assertAlmostEqual(head["Bo3 jul-sep"]["gap"],
                               -0.017, places=6)
        self.assertEqual(head["Bo5 oct-dic"]["n"], 44)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_month_season.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("tourney_date", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_month_season
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_month_season
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_month_season
        for period, total, cells in (
                ("validación 2018-2021", 8445, 7),
                ("test 2022-2026", 11287, 8)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), cells)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Bo3 jul-sep negativo en ambos periodos.
            self.assertLess(by["Bo3 jul-sep"]["gap"], -0.01)
            # Bo5 (salvo oct-dic chico) sobre Bo3 mismo
            # trimestre.
            for season in ("ene-mar", "abr-jun",
                           "jul-sep"):
                self.assertGreater(
                    by[f"Bo5 {season}"]["gap"],
                    by[f"Bo3 {season}"]["gap"] + 0.04)
            if period.startswith("valid"):
                # Celda Bo5 oct-dic vacia.
                self.assertNotIn("Bo5 oct-dic", by)
                self.assertAlmostEqual(
                    by["Bo3 oct-dic"]["gap"], 0.0342,
                    places=6)
            else:
                self.assertLess(by["Bo5 oct-dic"]["n"], 100)
                self.assertLess(
                    abs(by["Bo3 oct-dic"]["gap"]), 0.01)
        self.assertEqual(len(e.analyze(7)["rows"]), 1)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyLastScorer(unittest.TestCase):
    def test_headlines(self):
        a = kelly_last_scorer.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["delantero"]["prob"],
                               0.172481, places=6)
        self.assertAlmostEqual(c["delantero"]["kelly"],
                               0.006977, places=6)
        self.assertAlmostEqual(c["extremo"]["prob"],
                               0.107660, places=6)
        self.assertAlmostEqual(c["extremo"]["kelly"],
                               0.002679, places=6)
        self.assertAlmostEqual(
            c["mediocampista"]["kelly"], 0.0, places=9)
        self.assertAlmostEqual(c["defensa"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(a["no_goal_prob"],
                               0.067206, places=6)
        self.assertAlmostEqual(
            c["delantero"]["breakeven_odds"], 5.797756,
            places=6)
        self.assertAlmostEqual(
            c["defensa"]["breakeven_odds"], 36.961285,
            places=6)

    def test_identities(self):
        k = kelly_last_scorer
        a = k.analyze()
        c = a["chosen"]
        for terms in c.values():
            self.assertLess(terms["prob"],
                            terms["anytime_prob"])
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        total = k.TEAM_LAMBDA + k.RIVAL_LAMBDA
        self.assertAlmostEqual(
            a["no_goal_prob"], math.exp(-total), places=12)
        # Cuota tardia mayor: cerrar > abrir homogeneo con
        # la cuota media del delantero (30 %).
        homogeneous = (k.TEAM_LAMBDA * 0.30 / total
                       * (1.0 - math.exp(-total)))
        self.assertGreater(c["delantero"]["prob"],
                           homogeneous)
        # Rival mas fuerte: todo Kelly de ultimo gol cae.
        for key in c:
            ks = [r[key]["kelly"] for r in a["ladder"]]
            self.assertEqual(ks, sorted(ks, reverse=True))
        with self.assertRaises(ValueError):
            k.analyze(rival_lambda=-0.1)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestMediaBackdropSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = media_backdrop_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.666667, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.374,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["backdrop_attentive_cpm"],
            24.955437, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.42075, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               89.839572, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.549020, places=6)

    def test_identities(self):
        g = media_backdrop_sponsorship
        a = g.analyze()
        cpms = [r["backdrop_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Justo bajo la referencia, al reves del peto.
        self.assertLess(
            a["chosen"]["backdrop_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["backdrop_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestRetailMerchDataRights(unittest.TestCase):
    def test_headlines(self):
        a = retail_merch_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.377102,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.082898,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.243966, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.487931, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.807142, places=6)
        self.assertAlmostEqual(a["extension_5_to_7"],
                               0.160614, places=6)

    def test_identities(self):
        r = retail_merch_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_share"], r.SHARE)
        self.assertGreater(a["pv_share"]
                           + a["extension_5_to_7"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave58(unittest.TestCase):
    def test_integration_and_wave58(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin34 = [e for e in catalog
                 if e["w"] == 34 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin34), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin34)
        for token in ("CLI", "PCE", "services", "68,78",
                      "nondurable", "20,40", "durable",
                      "10,82", "CLII", "fixed", "+2,10",
                      "inventories", "+1,64", "CLIII",
                      "BLOK", "1,254x", "4,33", "BKCH",
                      "0,457x", "-13,65", "CLIV", "IJR",
                      "8,050x", "9,57", "VB", "8,105x",
                      "9,60"):
            self.assertIn(token, notes)
        spo67 = [e for e in catalog
                 if e["w"] == 67 and e["r"] == "Deporte"]
        self.assertEqual(len(spo67), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo67)
        for token in ("260", "entropy", "directness",
                      "6+", "5,347", "<0", "5,168", "261",
                      "entry", "height", "Q", "-1,94",
                      "-3,92", "262", "punt", "divisional",
                      "pin", "-0,79", "interaction",
                      "+1,16", "altitude", "absent", "263",
                      "count", "score", "-0,188"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w58 = [e for e in catalog
               if e["w"] == 58 and e["r"] == "Cruces"]
        self.assertEqual(len(w58), 4)
        for e in w58:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-temporada",
                       "#kelly-ultimo-goleador",
                       "#patrocinio-fondo-medios",
                       "#derechos-datos-retail"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>66</option><option>67</option>"
                      "<option>68</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
