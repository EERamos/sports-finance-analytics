"""Ola 64: superficie x ranking (ATP real), Kelly alguna
mitad (simulacion), partido homenaje y datos del
personal (ilustrativos), catalogo 649, glosario 371.
Integracion: finanzas 37 CLXIII-CLXVI y deporte 73
284-287 reales; finanzas 38 y deporte 74 genericas."""
import json
import os
import unittest

from crossover import (ensemble_surface_rank_gap,
                       kelly_win_either_half,
                       staff_data_rights,
                       testimonial_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceRankGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_rank_gap.analyze(11)
        self.assertEqual(a["label"],
                         "hierba fav ranking 4x+ mejor")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0383,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 252)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0673,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 362)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.161794, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["arcilla fav ranking 4x+ mejor"]["gap"],
            0.0518, places=6)
        self.assertEqual(
            head["arcilla fav ranking 4x+ mejor"]["n"], 1045)
        self.assertAlmostEqual(
            head["dura fav ranking 4x+ mejor"]["gap"],
            0.0285, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_rank_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_surface_rank_gap
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_surface_rank_gap
                         .REAL["headline"])
        self.assertEqual(exported["bins"],
                         ensemble_surface_rank_gap
                         .REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_rank_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 12)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            for surf in ("dura", "arcilla", "hierba"):
                self.assertGreater(
                    by[f"{surf} fav ranking 4x+ mejor"]
                    ["gap"], 0.02)
        head = {r["label"]: r for r in e.REAL["headline"]}
        self.assertLess(
            head["arcilla fav peor ranking"]["gap"], -0.04)
        self.assertLess(
            head["dura fav peor ranking"]["gap"], 0.0)
        self.assertEqual(len(e.analyze(0)["rows"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(12)


class TestKellyWinEitherHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_win_either_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("equipo_alguna", 0.597906, 0.015160),
                ("rival_alguna", 0.429001, 0.009150),
                ("empate_alguna", 0.628463, 0.009234),
                ("marca_alguna", 0.787752, 0.010287)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["equipo_alguna"]["breakeven_odds"], 1.672505,
            places=6)
        self.assertAlmostEqual(
            c["marca_alguna"]["breakeven_odds"], 1.269435,
            places=6)

    def test_identities(self):
        k = kelly_win_either_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        for key in ("equipo_alguna", "rival_alguna",
                    "empate_alguna", "marca_alguna"):
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        ps = [r["equipo_alguna"]["prob"]
              for r in a["ladder"]]
        self.assertEqual(ps[3], max(ps))
        self.assertEqual(ps[:4], sorted(ps[:4]))
        es = [r["empate_alguna"]["prob"]
              for r in a["ladder"]]
        self.assertEqual(es[3], min(es))
        ms = [r["marca_alguna"]["prob"]
              for r in a["ladder"]]
        for m in ms:
            self.assertAlmostEqual(m, ms[0], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestTestimonialSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = testimonial_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"], 4.0,
                               places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.1972,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["testimonial_attentive_cpm"],
            26.689442, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.168606, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               48.040995, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.619195, places=6)

    def test_identities(self):
        g = testimonial_sponsorship
        a = g.analyze()
        cpms = [r["testimonial_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["testimonial_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"],
                           g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["testimonial_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.298329,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.001671,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.110616, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.603360, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.198886,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.497216, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.849160, places=6)
        self.assertAlmostEqual(a["extension_7_to_9"],
                               0.078432, places=6)

    def test_identities(self):
        r = staff_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       opt_in=a["breakeven_opt_in"]),
            a["upfront"], places=9)
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave64(unittest.TestCase):
    def test_integration_and_wave64(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin37 = [e for e in catalog
                 if e["w"] == 37 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin37), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin37)
        for token in ("CLXIII", "PCE", "recreation",
                      "3,86", "transport", "3,45",
                      "CLXIV", "structures",
                      "manufacturing", "17,16",
                      "commercial", "33,00", "CLXV",
                      "KRE", "2,357x", "4,29", "IAT",
                      "1,986x", "3,42", "CLXVI", "SDY",
                      "6,242x", "9,11", "DVY", "5,507x",
                      "8,46"):
            self.assertIn(token, notes)
        spo73 = [e for e in catalog
                 if e["w"] == 73 and e["r"] == "Deporte"]
        self.assertEqual(len(spo73), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo73)
        for token in ("284", "entropy", "shape", "peak",
                      "0,4-0,7", "5,331", "285", "entry",
                      "opp", "height", "Q", "-5,19",
                      "-2,14", "286", "punt", "primetime",
                      "landing", "+0,75", "medio", "287",
                      "month", "outs", "interaction",
                      "-0,010"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w64 = [e for e in catalog
               if e["w"] == 64 and e["r"] == "Cruces"]
        self.assertEqual(len(w64), 4)
        for e in w64:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-ranking",
                       "#kelly-alguna-mitad",
                       "#patrocinio-partido-homenaje",
                       "#derechos-datos-personal"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>72</option><option>73</option>"
                      "<option>74</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
