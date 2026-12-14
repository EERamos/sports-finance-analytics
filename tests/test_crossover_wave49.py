"""Ola 49: formato x superficie (ATP real), Kelly pago
anticipado (simulacion), botas y datos scouting
(ilustrativos), catalogo 493, glosario 281. Integracion:
deporte 57 real 220-223; finanzas 30 y deporte 58
genericas."""
import json
import os
import unittest

from crossover import (boot_sponsorship,
                       ensemble_bestof_surface,
                       kelly_early_payout,
                       scouting_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofSurface(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_surface.analyze(5)
        self.assertEqual(a["label"], "Bo5 hierba")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0463, places=6)
        self.assertEqual(a["rows"][0]["n"], 355)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0747, places=6)
        self.assertEqual(a["rows"][1]["n"], 444)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.187558, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["Bo5 dura"]["gap"],
                               0.049, places=6)
        self.assertEqual(head["Bo5 dura"]["n"], 1042)
        self.assertAlmostEqual(head["Bo5 dura"]["brier"],
                               0.182407, places=6)
        self.assertAlmostEqual(head["Bo3 hierba"]["gap"],
                               0.0175, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_surface.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_surface
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_surface
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_surface
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 6)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            # Bo5 brecha grande en las tres superficies.
            for r in rows:
                if r["format"] == 5:
                    self.assertGreater(r["gap"], 0.04)
            # Bo3 dura/arcilla chica; hierba replica.
            bo3 = {r["label"]: r for r in rows
                   if r["format"] == 3}
            self.assertLess(abs(bo3["Bo3 dura"]["gap"]),
                            0.01)
            self.assertLess(bo3["Bo3 arcilla"]["gap"], 0.0)
            self.assertGreater(bo3["Bo3 hierba"]["gap"],
                               0.01)
            # Brier Bo5 menor que Bo3 en cada superficie.
            for surf in ("Hard", "Clay", "Grass"):
                b5 = [r for r in rows
                      if r["format"] == 5
                      and r["surface"] == surf][0]
                b3 = [r for r in rows
                      if r["format"] == 3
                      and r["surface"] == surf][0]
                self.assertLess(b5["brier"], b3["brier"])
        with self.assertRaises(ValueError):
            e.analyze(6)


class TestKellyEarlyPayout(unittest.TestCase):
    def test_headlines(self):
        a = kelly_early_payout.analyze()
        self.assertAlmostEqual(a["plain"]["kelly"],
                               0.10, places=9)
        self.assertAlmostEqual(
            a["chosen"]["prob_effective"], 0.60, places=9)
        self.assertAlmostEqual(a["chosen"]["kelly"],
                               0.20, places=9)
        self.assertAlmostEqual(a["chosen"]["ev_per_unit"],
                               0.20, places=9)
        self.assertAlmostEqual(
            a["chosen"]["breakeven_prob"], 0.45, places=9)
        self.assertAlmostEqual(
            a["breakeven_rescue_for_target"], 0.075,
            places=9)

    def test_identities(self):
        k = kelly_early_payout
        a = k.analyze()
        kellys = [r["kelly"] for r in a["ladder"]]
        self.assertEqual(kellys, sorted(kellys))
        be = k.payout_terms(
            a["breakeven_rescue_for_target"])
        self.assertAlmostEqual(be["kelly"],
                               k.TARGET_KELLY, places=9)
        # En la probabilidad de equilibrio, EV cero.
        p = a["chosen"]["breakeven_prob"]
        self.assertAlmostEqual(
            k.payout_terms(prob=p)["ev_per_unit"],
            0.0, places=9)
        with self.assertRaises(ValueError):
            k.analyze(rescue=0.50)
        with self.assertRaises(ValueError):
            k.analyze(rescue=-0.01)


class TestBootSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = boot_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               1.25, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.06,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["boot_attentive_cpm"],
            41.666667, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.15, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               333.333333, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.666667, places=6)

    def test_identities(self):
        g = boot_sponsorship
        a = g.analyze()
        cpms = [r["boot_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["effective_visibility"],
                        g.IN_FRAME)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["boot_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestScoutingDataRights(unittest.TestCase):
    def test_headlines(self):
        a = scouting_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.849213,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.049213,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.376820, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.565229, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.743078, places=6)
        self.assertAlmostEqual(a["extension_4_to_8"],
                               0.789116, places=6)

    def test_identities(self):
        r = scouting_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Cola viva: extender casi suma otro PV entero.
        self.assertGreater(a["extension_4_to_8"],
                           0.9 * a["pv_share"])
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave49(unittest.TestCase):
    def test_integration_and_wave49(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo57 = [e for e in catalog
                 if e["w"] == 57 and e["r"] == "Deporte"]
        self.assertEqual(len(spo57), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo57)
        for token in ("220", "entropy", "position",
                      "pivots", "5,128", "221", "draw",
                      "hold", "24-32", "80,83", "222",
                      "punt", "cold", "residual", "+1,91",
                      "223", "leverage", "alta", "2,786"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w49 = [e for e in catalog
               if e["w"] == 49 and e["r"] == "Cruces"]
        self.assertEqual(len(w49), 4)
        for e in w49:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-superficie",
                       "#kelly-pago-anticipado",
                       "#patrocinio-botas",
                       "#derechos-datos-scouting"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>56</option><option>57</option>"
                      "<option>58</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
