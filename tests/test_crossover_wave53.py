"""Ola 53: formato x edad (ATP real), Kelly over/under
(simulacion), mascota y datos estadio (ilustrativos),
catalogo 537, glosario 305. Integracion: deporte 62 real
240-243; finanzas 32 y deporte 63 genericas."""
import json
import os
import unittest

from crossover import (ensemble_bestof_age_gap,
                       kelly_over_under_totals,
                       mascot_sponsorship,
                       venue_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofAgeGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_age_gap.analyze(3)
        self.assertEqual(a["label"], "Bo3 fav 4+ viejo")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               -0.0543, places=6)
        self.assertEqual(a["rows"][0]["n"], 1857)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               -0.0566, places=6)
        self.assertEqual(a["rows"][1]["n"], 2060)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.236132, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["Bo5 fav 4+ joven"]["gap"], 0.0948,
            places=6)
        self.assertAlmostEqual(
            head["Bo5 fav 4+ viejo"]["gap"], 0.0031,
            places=6)
        self.assertAlmostEqual(
            head["Bo3 fav 4+ joven"]["gap"], 0.0413,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_age_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_age_gap
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_age_gap
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_age_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Gradiente de edad decreciente en Bo3; en Bo5
            # los extremos ordenan igual (el medio de
            # validacion no es monotono, declarado).
            gaps3 = [by[f"Bo3 {b}"]["gap"]
                     for b in e.AGE_BINS]
            self.assertEqual(gaps3,
                             sorted(gaps3, reverse=True))
            for fmt in (3, 5):
                self.assertGreater(
                    by[f"Bo{fmt} fav 4+ joven"]["gap"],
                    by[f"Bo{fmt} fav 4+ viejo"]["gap"])
            # Bo5 desplaza cada celda hacia arriba.
            for b in e.AGE_BINS:
                shift = (by[f"Bo5 {b}"]["gap"]
                         - by[f"Bo3 {b}"]["gap"])
                self.assertGreater(shift, 0.0)
                if period.startswith("test"):
                    self.assertGreater(shift, 0.05)
                self.assertLess(shift, 0.09)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyOverUnderTotals(unittest.TestCase):
    def test_headlines(self):
        a = kelly_over_under_totals.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["over_1_5"]["prob"],
                               0.751340, places=6)
        self.assertAlmostEqual(c["over_2_5"]["prob"],
                               0.506376, places=6)
        self.assertAlmostEqual(c["over_1_5"]["kelly"],
                               0.040881, places=6)
        self.assertAlmostEqual(c["over_2_5"]["kelly"],
                               0.036257, places=6)
        self.assertAlmostEqual(c["over_3_5"]["kelly"],
                               0.011257, places=6)
        self.assertAlmostEqual(c["under_2_5"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(
            c["over_2_5"]["breakeven_odds"], 1.974819,
            places=6)
        self.assertAlmostEqual(
            c["under_2_5"]["breakeven_odds"], 2.025831,
            places=6)

    def test_identities(self):
        k = kelly_over_under_totals
        a = k.analyze()
        c = a["chosen"]
        # Under es el espejo exacto del over 2,5.
        self.assertAlmostEqual(
            c["over_2_5"]["prob"] + c["under_2_5"]["prob"],
            1.0, places=12)
        probs = [c[key]["prob"] for key in
                 ("over_1_5", "over_2_5", "over_3_5")]
        self.assertEqual(probs, sorted(probs, reverse=True))
        for key, terms in c.items():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        ladder = [r["over_2_5"]["kelly"]
                  for r in a["ladder"]]
        self.assertEqual(ladder, sorted(ladder))
        under = [r["under_2_5"]["kelly"]
                 for r in a["ladder"]]
        self.assertEqual(under, sorted(under, reverse=True))
        with self.assertRaises(ValueError):
            k.analyze(lam=0.0)
        with self.assertRaises(ValueError):
            k.line_terms("over_4_5")


class TestMascotSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = mascot_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               0.90, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.072,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["mascot_attentive_cpm"],
            22.727273, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.495, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               454.545455, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.545455, places=6)

    def test_identities(self):
        g = mascot_sponsorship
        a = g.analyze()
        cpms = [r["mascot_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["mascot_attentive_cpm"],
                        g.BENCHMARK_CPM)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["mascot_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestVenueDataRights(unittest.TestCase):
    def test_headlines(self):
        a = venue_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 1.365274,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.265274,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.161140, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.805699, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.866827, places=6)
        self.assertAlmostEqual(a["extension_8_to_10"],
                               0.311136, places=6)

    def test_identities(self):
        r = venue_data_rights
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


class TestCatalogWave53(unittest.TestCase):
    def test_integration_and_wave53(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo62 = [e for e in catalog
                 if e["w"] == 62 and e["r"] == "Deporte"]
        self.assertEqual(len(spo62), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo62)
        for token in ("240", "entropy", "possession",
                      "peak", "4th-5th", "5,268", "bits",
                      "10th+", "5,130", "241", "entry",
                      "level", "LL", "Slam", "hold",
                      "-6,07pp", "242", "punt", "wind",
                      "origin", "pin15+", "final", "+3,93",
                      "touchbacks", "243", "count", "outs",
                      "gap", "interaction", "-0,283"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w53 = [e for e in catalog
               if e["w"] == 53 and e["r"] == "Cruces"]
        self.assertEqual(len(w53), 4)
        for e in w53:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-edad",
                       "#kelly-over-under",
                       "#patrocinio-mascota",
                       "#derechos-datos-estadio"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>61</option><option>62</option>"
                      "<option>63</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
