"""Ola 61: superficie x manos (ATP real), Kelly empate
(simulacion), academia y datos juveniles (ilustrativos),
catalogo 617, glosario 353. Integracion: deporte 70
272-275 real; finanzas 36 y deporte 71 genericas."""
import json
import os
import unittest

from crossover import (academy_sponsorship,
                       ensemble_surface_handedness,
                       kelly_draw, youth_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceHandedness(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_handedness.analyze(6)
        self.assertEqual(a["label"], "arcilla L-L")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0061, places=6)
        self.assertEqual(a["rows"][0]["n"], 94)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               -0.1042, places=6)
        self.assertEqual(a["rows"][1]["n"], 52)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.235733, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["dura L-L"]["gap"],
                               -0.023, places=6)
        self.assertAlmostEqual(head["hierba R-R"]["gap"],
                               0.0474, places=6)
        self.assertEqual(head["hierba R-R"]["n"], 823)
        self.assertAlmostEqual(head["arcilla R-L"]["gap"],
                               0.0545, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_handedness.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_surface_handedness.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_surface_handedness.REAL["headline"])
        self.assertEqual(exported["excluded_other"],
                         {"validación 2018-2021": 0,
                          "test 2022-2026": 32})

    def test_identities(self):
        e = ensemble_surface_handedness
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 0),
                ("test 2022-2026", 11287, 32)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 12)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            by = {r["label"]: r for r in rows}
            # Hierba R-R positivo en ambos periodos.
            self.assertGreater(by["hierba R-R"]["gap"],
                               0.03)
            if period.startswith("valid"):
                # Hueco L-L en dura, no en arcilla.
                self.assertAlmostEqual(
                    by["dura L-L"]["gap"], -0.1059,
                    places=6)
                self.assertEqual(by["dura L-L"]["n"], 65)
                self.assertGreater(
                    by["arcilla L-L"]["gap"], 0.0)
            else:
                # Hueco L-L se muda a arcilla; L-R plano.
                self.assertLess(by["arcilla L-L"]["gap"],
                                -0.10)
                for surf in ("dura", "arcilla", "hierba"):
                    self.assertLess(
                        abs(by[f"{surf} L-R"]["gap"]), 0.02)
        self.assertEqual(len(e.analyze(11)["rows"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(12)



class TestKellyDraw(unittest.TestCase):
    def test_headlines(self):
        a = kelly_draw.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["empate"]["prob"],
                               0.252221, places=6)
        self.assertAlmostEqual(c["empate"]["kelly"],
                               0.011003, places=6)
        self.assertAlmostEqual(
            c["empate_con_goles"]["prob"], 0.185016,
            places=6)
        self.assertAlmostEqual(
            c["empate_con_goles"]["kelly"], 0.015228,
            places=6)
        self.assertAlmostEqual(c["uno_uno"]["prob"],
                               0.119794, places=6)
        self.assertAlmostEqual(c["uno_uno"]["kelly"],
                               0.006947, places=6)
        self.assertAlmostEqual(c["sin_empate"]["prob"],
                               0.747779, places=6)
        self.assertAlmostEqual(c["sin_empate"]["kelly"],
                               0.005951, places=6)
        self.assertAlmostEqual(
            c["empate"]["breakeven_odds"], 3.964770,
            places=6)
        self.assertAlmostEqual(
            c["sin_empate"]["breakeven_odds"], 1.337294,
            places=6)

    def test_identities(self):
        k = kelly_draw
        a = k.analyze()
        c = a["chosen"]
        # Empate = con goles + 0-0; sin empate
        # complementa; 1-1 vive dentro de con goles.
        self.assertAlmostEqual(
            c["empate"]["prob"],
            c["empate_con_goles"]["prob"]
            + a["no_goal_prob"], places=12)
        self.assertAlmostEqual(
            c["empate"]["prob"] + c["sin_empate"]["prob"],
            1.0, places=12)
        self.assertLess(c["uno_uno"]["prob"],
                        c["empate_con_goles"]["prob"])
        for terms in c.values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Kelly empate pica cerca de lambdas parejos y
        # cae a cero; con goles sube (la composicion se
        # mueve).
        ks = [r["empate"]["kelly"] for r in a["ladder"]]
        self.assertEqual(max(ks), ks[1])
        self.assertEqual(ks[-1], 0.0)
        self.assertEqual(ks[1:], sorted(ks[1:],
                                        reverse=True))
        ks = [r["empate_con_goles"]["kelly"]
              for r in a["ladder"]]
        self.assertEqual(ks, sorted(ks))
        with self.assertRaises(ValueError):
            k.analyze(rival_lambda=-0.1)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestAcademySponsorship(unittest.TestCase):
    def test_headlines(self):
        a = academy_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               2.777778, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2204,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["academy_attentive_cpm"],
            21.005579, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.059508, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               15.124017, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.487329, places=6)

    def test_identities(self):
        g = academy_sponsorship
        a = g.analyze()
        cpms = [r["academy_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Bajo la referencia, al reves del tour (ola 60);
        # equilibrio de legibilidad bajo la supuesta.
        self.assertLess(
            a["chosen"]["academy_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["academy_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestYouthDataRights(unittest.TestCase):
    def test_headlines(self):
        a = youth_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.219927,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.019927,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.145503, places=6)
        self.assertAlmostEqual(a["breakeven_consent"],
                               0.654762, places=6)
        self.assertAlmostEqual(a["consent_cost"],
                               0.085527, places=6)
        self.assertAlmostEqual(
            a["pv_no_consent_haircut"], 0.305455,
            places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.833333, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.073309, places=6)

    def test_identities(self):
        r = youth_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       consent=a["breakeven_consent"]),
            a["upfront"], places=9)
        # Con consentimiento declarado la participacion
        # gana justo; sin recorte ganaria mas.
        self.assertGreater(a["pv_share"], a["upfront"])
        self.assertLess(a["breakeven_consent"], r.CONSENT)
        self.assertGreater(a["pv_no_consent_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(consent=1.5)


class TestCatalogWave61(unittest.TestCase):
    def test_integration_and_wave61(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo70 = [e for e in catalog
                 if e["w"] == 70 and e["r"] == "Deporte"]
        self.assertEqual(len(spo70), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo70)
        for token in ("272", "entropy", "area",
                      "1500-3000", "5,299", "<500",
                      "4,408", "273", "entry", "seed",
                      "unseeded", "Q", "-1,08", "WC",
                      "-1,37", "LL", "-2,76", "274",
                      "punt", "year", "trend", "landing",
                      "bombazo", "-0,330/yr", "275",
                      "weekday", "inning", "interaction",
                      "-0,021"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w61 = [e for e in catalog
               if e["w"] == 61 and e["r"] == "Cruces"]
        self.assertEqual(len(w61), 4)
        for e in w61:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-manos",
                       "#kelly-empate",
                       "#patrocinio-academia",
                       "#derechos-datos-juveniles"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>69</option><option>70</option>"
                      "<option>71</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
