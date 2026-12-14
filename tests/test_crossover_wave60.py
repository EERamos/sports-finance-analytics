"""Ola 60: superficie x entrada (ATP real), Kelly ganar
a cero (simulacion), tour estadio y datos museo
(ilustrativos), catalogo 609, glosario 347. Integracion:
finanzas 35 CLV-CLVIII y deporte 69 268-271 reales;
finanzas 36 y deporte 70 genericas."""
import json
import os
import unittest

from crossover import (ensemble_surface_entry,
                       kelly_win_to_nil,
                       museum_data_rights,
                       stadium_tour_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_entry.analyze(5)
        self.assertEqual(a["label"], "arcilla Q")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0218, places=6)
        self.assertEqual(a["rows"][0]["n"], 94)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.089, places=6)
        self.assertEqual(a["rows"][1]["n"], 135)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.239818, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["dura Q"]["gap"],
                               0.0814, places=6)
        self.assertAlmostEqual(head["hierba Q"]["gap"],
                               0.0543, places=6)
        self.assertEqual(head["hierba Q"]["n"], 36)
        self.assertAlmostEqual(head["hierba WC"]["gap"],
                               -0.2151, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_surface_entry.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_surface_entry.REAL["headline"])
        self.assertEqual(exported["excluded_other"],
                         {"validación 2018-2021": 73,
                          "test 2022-2026": 164})

    def test_identities(self):
        e = ensemble_surface_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 73),
                ("test 2022-2026", 11287, 164)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 12)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            by = {r["label"]: r for r in rows}
            # Prima Q sobre directo en dura y arcilla.
            for surf in ("dura", "arcilla"):
                self.assertGreater(
                    by[f"{surf} Q"]["gap"],
                    by[f"{surf} directo"]["gap"])
            if period.startswith("valid"):
                # WC hierba positivo chico; LL arcilla
                # positivo chico que no replica.
                self.assertAlmostEqual(
                    by["hierba WC"]["gap"], 0.1212,
                    places=6)
                self.assertEqual(by["hierba WC"]["n"], 22)
                self.assertAlmostEqual(
                    by["arcilla LL"]["gap"], 0.1409,
                    places=6)
            else:
                # WC y LL negativos en las tres; directo
                # hierba sobre dura/arcilla.
                for surf in ("dura", "arcilla", "hierba"):
                    self.assertLess(
                        by[f"{surf} WC"]["gap"], 0.0)
                    self.assertLess(
                        by[f"{surf} LL"]["gap"], 0.0)
                self.assertGreater(
                    by["hierba directo"]["gap"],
                    by["dura directo"]["gap"] + 0.03)
        self.assertEqual(len(e.analyze(11)["rows"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(12)


class TestKellyWinToNil(unittest.TestCase):
    def test_headlines(self):
        a = kelly_win_to_nil.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["local"]["prob"],
                               0.249431, places=6)
        self.assertAlmostEqual(c["local"]["kelly"],
                               0.021986, places=6)
        self.assertAlmostEqual(c["visitante"]["prob"],
                               0.145042, places=6)
        self.assertAlmostEqual(c["visitante"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(c["cualquiera"]["prob"],
                               0.394474, places=6)
        self.assertAlmostEqual(c["cualquiera"]["kelly"],
                               0.020692, places=6)
        self.assertAlmostEqual(c["ninguno"]["prob"],
                               0.605526, places=6)
        self.assertAlmostEqual(c["ninguno"]["kelly"],
                               0.025418, places=6)
        self.assertAlmostEqual(
            c["local"]["breakeven_odds"], 4.009121,
            places=6)
        self.assertAlmostEqual(
            c["visitante"]["breakeven_odds"], 6.894533,
            places=6)

    def test_identities(self):
        k = kelly_win_to_nil
        a = k.analyze()
        c = a["chosen"]
        # Disjuntos: cualquiera = local + visitante;
        # ninguno complementa; ganar a cero < porteria
        # a cero por el 0-0 que ya no paga.
        self.assertAlmostEqual(
            c["cualquiera"]["prob"],
            c["local"]["prob"] + c["visitante"]["prob"],
            places=12)
        self.assertAlmostEqual(
            c["cualquiera"]["prob"] + c["ninguno"]["prob"],
            1.0, places=12)
        self.assertAlmostEqual(
            a["clean_sheet_local"] - c["local"]["prob"],
            a["no_goal_prob"], places=12)
        for terms in c.values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Rival mas fuerte: Kelly local/cualquiera cae,
        # ninguno sube.
        for key, reverse in (("local", True),
                             ("cualquiera", True),
                             ("ninguno", False)):
            ks = [r[key]["kelly"] for r in a["ladder"]]
            self.assertEqual(ks, sorted(ks,
                                        reverse=reverse))
        with self.assertRaises(ValueError):
            k.analyze(rival_lambda=-0.1)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestStadiumTourSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = stadium_tour_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               5.333333, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.259,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["stadium_tour_attentive_cpm"],
            30.282383, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.066045, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               18.169430, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.896359, places=6)

    def test_identities(self):
        g = stadium_tour_sponsorship
        a = g.analyze()
        cpms = [r["stadium_tour_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Sobre la referencia; equilibrio de legibilidad
        # muy sobre la supuesta.
        self.assertGreater(
            a["chosen"]["stadium_tour_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"],
                           g.LEGIBLE + 0.1)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["stadium_tour_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestMuseumDataRights(unittest.TestCase):
    def test_headlines(self):
        a = museum_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.371882,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.028118,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.193610, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.516293, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.788789, places=6)
        self.assertAlmostEqual(a["extension_5_to_7"],
                               0.134941, places=6)

    def test_identities(self):
        r = museum_data_rights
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
        # La participacion pierde, al reves de lealtad
        # (ola 59); extender a 7 anos voltea el signo.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_share"], r.SHARE)
        self.assertGreater(a["pv_share"]
                           + a["extension_5_to_7"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave60(unittest.TestCase):
    def test_integration_and_wave60(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin35 = [e for e in catalog
                 if e["w"] == 35 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin35), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin35)
        for token in ("CLV", "PCE", "health", "17,13",
                      "housing", "17,97", "CLVI",
                      "residential", "3,55", "GDP",
                      "nonres", "15,01", "CLVII", "FINX",
                      "1,578x", "4,59", "IPAY", "1,984x",
                      "6,97", "CLVIII", "IJH", "8,467x",
                      "9,81", "VO", "9,049x", "10,13"):
            self.assertIn(token, notes)
        spo69 = [e for e in catalog
                 if e["w"] == 69 and e["r"] == "Deporte"]
        self.assertEqual(len(spo69), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo69)
        for token in ("268", "entropy", "depth", "80-100",
                      "5,335", "<20", "4,379", "269",
                      "entry", "rank", "Q101+", "+0,52",
                      "WC", "+0,17", "LL", "pays", "270",
                      "punt", "week", "phase", "bombazo",
                      "late-early", "final", "+0,60",
                      "271", "inning", "bases",
                      "interaction", "-0,069"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w60 = [e for e in catalog
               if e["w"] == 60 and e["r"] == "Cruces"]
        self.assertEqual(len(w60), 4)
        for e in w60:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-entrada",
                       "#kelly-ganar-cero",
                       "#patrocinio-tour-estadio",
                       "#derechos-datos-museo"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>68</option><option>69</option>"
                      "<option>70</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
