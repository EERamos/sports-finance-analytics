"""Ola 52: formato x manos (ATP real), Kelly handicap
asiatico (simulacion), kit arbitral y datos VAR
(ilustrativos), catalogo 529, glosario 299. Integracion:
finanzas 31 real CXXXIX-CXLII y deporte 61 real
236-239; finanzas 32 y deporte 62 genericas."""
import json
import os
import unittest

from crossover import (ensemble_bestof_handedness,
                       kelly_asian_handicap,
                       officiating_var_data_rights,
                       referee_kit_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofHandedness(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_handedness.analyze(2)
        self.assertEqual(a["label"], "Bo3 L-L")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               -0.0385, places=6)
        self.assertEqual(a["rows"][0]["n"], 149)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               -0.0493, places=6)
        self.assertEqual(a["rows"][1]["n"], 139)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.232482, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["Bo5 L-R"]["gap"],
                               0.0373, places=6)
        self.assertAlmostEqual(head["Bo5 R-L"]["gap"],
                               0.0379, places=6)
        self.assertAlmostEqual(head["Bo5 R-R"]["gap"],
                               0.0596, places=6)
        self.assertEqual(head["Bo5 L-L"]["n"], 32)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_handedness.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_handedness
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_handedness
                         .REAL["headline"])
        self.assertEqual(exported["excluded_other"],
                         {"validación 2018-2021": 0,
                          "test 2022-2026": 32})

    def test_identities(self):
        e = ensemble_bestof_handedness
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            self.assertEqual(
                sum(r["n"] for r in rows)
                + e.REAL["excluded_other"][period], total)
            by = {r["label"]: r for r in rows}
            # L-L Bo3 negativo en ambos periodos.
            self.assertLess(by["Bo3 L-L"]["gap"], -0.03)
            # Bo5 L-R/R-L/R-R positivo; L-L Bo5 chica.
            for label in ("Bo5 L-R", "Bo5 R-L", "Bo5 R-R"):
                self.assertGreater(by[label]["gap"], 0.03)
            self.assertLess(by["Bo5 L-L"]["n"], 40)
            # Bo3 sin L-L: plano en test.
            if period.startswith("test"):
                for label in ("Bo3 L-R", "Bo3 R-L",
                              "Bo3 R-R"):
                    self.assertLess(
                        abs(by[label]["gap"]), 0.01)
        # L-L Bo5 voltea de signo: ruido, no titular.
        ll = {r["period"]: r for r in e.REAL["signed"]
              if r["label"] == "Bo5 L-L"}
        self.assertLess(ll["validación 2018-2021"]["gap"],
                        0.0)
        self.assertGreater(ll["test 2022-2026"]["gap"], 0.0)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyAsianHandicap(unittest.TestCase):
    def test_headlines(self):
        a = kelly_asian_handicap.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["-0.5"]["kelly"], 0.10,
                               places=9)
        self.assertAlmostEqual(c["-0.75"]["kelly"],
                               0.091386, places=6)
        self.assertAlmostEqual(c["-1.0"]["kelly"], 0.04,
                               places=9)
        self.assertAlmostEqual(c["-1.25"]["kelly"], 0.0,
                               places=9)
        self.assertAlmostEqual(c["-0.5"]["breakeven_odds"],
                               1.666667, places=6)
        self.assertAlmostEqual(c["-0.75"]["breakeven_odds"],
                               1.842105, places=6)
        self.assertAlmostEqual(c["-1.0"]["breakeven_odds"],
                               2.142857, places=6)
        self.assertAlmostEqual(c["-1.25"]["breakeven_odds"],
                               2.50, places=6)

    def test_identities(self):
        k = kelly_asian_handicap
        a = k.analyze()
        c = a["chosen"]
        kellys = [c[str(line)]["kelly"] for line in k.LINES]
        self.assertEqual(kellys,
                         sorted(kellys, reverse=True))
        for line in k.LINES:
            t = c[str(line)]
            self.assertAlmostEqual(sum(t["probs"]), 1.0,
                                   places=9)
            be = k.line_terms(line,
                              odds=t["breakeven_odds"])
            self.assertAlmostEqual(be["ev_per_unit"], 0.0,
                                   places=9)
        # Cuarto -0,75 = media de retornos -0,5 y -1,0
        # a igual cuota supuesta.
        r75 = k._returns(-0.75, 2.0)
        r50 = k._returns(-0.5, 2.0)
        r10 = k._returns(-1.0, 2.0)
        for x, y, z in zip(r75, r50, r10):
            self.assertAlmostEqual(x, 0.5 * (y + z),
                                   places=9)
        ladder = [r["-0.75"]["kelly"] for r in a["ladder"]]
        self.assertEqual(ladder, sorted(ladder))
        with self.assertRaises(ValueError):
            k.analyze(prob_win2=1.0)
        with self.assertRaises(ValueError):
            k.line_terms(-2.0)


class TestRefereeKitSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = referee_kit_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               0.875, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.063,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["referee_kit_attentive_cpm"],
            34.722222, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.252, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               555.555556, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.486111, places=6)

    def test_identities(self):
        g = referee_kit_sponsorship
        a = g.analyze()
        cpms = [r["referee_kit_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["effective_visibility"],
                        g.IN_FRAME)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["referee_kit_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestOfficiatingVarDataRights(unittest.TestCase):
    def test_headlines(self):
        a = officiating_var_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 1.227680,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.327680,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.183272, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.586472, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.853235, places=6)
        self.assertAlmostEqual(a["extension_7_to_10"],
                               0.502803, places=6)

    def test_identities(self):
        r = officiating_var_data_rights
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
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave52(unittest.TestCase):
    def test_integration_and_wave52(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin31 = [e for e in catalog
                 if e["w"] == 31 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin31), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin31)
        for token in ("CXXXIX", "federal", "tax", "comp",
                      "personal", "71,32", "corporate",
                      "17,55", "customs", "7,17", "CXL",
                      "trade", "volumes", "import", "goods",
                      "+13,71", "services", "-2,30",
                      "CXLI", "BETZ", "1,106x", "CAGR",
                      "1,58", "DD", "-59", "PEJ", "2,413x",
                      "LCA/BJK", "dead", "pivot", "CXLII",
                      "VUG", "12,512x", "11,70", "IVW",
                      "11,939x", "11,47"):
            self.assertIn(token, notes)
        spo61 = [e for e in catalog
                 if e["w"] == 61 and e["r"] == "Deporte"]
        self.assertEqual(len(spo61), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo61)
        for token in ("236", "entropy", "state", "minute",
                      "interaction", "+0,096", "bits",
                      "237", "entry", "surface", "LL",
                      "hard", "hold", "-5,67pp", "238",
                      "punt", "differential", "final",
                      "resid", "-1,80", "losing15", "239",
                      "month", "Apr", "2,874", "Sep",
                      "2,818"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w52 = [e for e in catalog
               if e["w"] == 52 and e["r"] == "Cruces"]
        self.assertEqual(len(w52), 4)
        for e in w52:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-manos",
                       "#kelly-handicap-asiatico",
                       "#patrocinio-arbitral",
                       "#derechos-var"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>60</option><option>61</option>"
                      "<option>62</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
