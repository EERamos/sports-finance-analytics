"""Ola 54: formato x altura (ATP real), Kelly BTTS
(simulacion), baile/porras y datos aficionados
(ilustrativos), catalogo 549, glosario 311. Integracion:
finanzas 32 real CXLIII-CXLVI; deporte 63 real 244-247;
finanzas 33 y deporte 64 genericas."""
import json
import os
import unittest

from crossover import (dance_cheer_sponsorship,
                       ensemble_bestof_height_gap,
                       fan_crm_data_rights, kelly_btts)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofHeightGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_height_gap.analyze(7)
        self.assertEqual(a["label"], "Bo5 fav 7+ alto")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0717, places=6)
        self.assertEqual(a["rows"][0]["n"], 552)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0691, places=6)
        self.assertEqual(a["rows"][1]["n"], 662)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.173999, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["Bo5 fav 7+ bajo"]["gap"], 0.0344,
            places=6)
        self.assertAlmostEqual(
            head["Bo3 fav 7+ bajo"]["gap"], 0.0016,
            places=6)
        self.assertAlmostEqual(
            head["Bo3 fav 0-7 alto"]["gap"], -0.0092,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_height_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19695)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_height_gap
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_height_gap
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_height_gap
        for period, total in (
                ("validación 2018-2021", 8442),
                ("test 2022-2026", 11253)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Bo5 desplaza cada celda hacia arriba.
            for b in e.HEIGHT_BINS:
                self.assertGreater(by[f"Bo5 {b}"]["gap"],
                                   by[f"Bo3 {b}"]["gap"])
            if period.startswith("test"):
                # Bo5 monotono de bajo a alto; Bo3 plano.
                gaps5 = [by[f"Bo5 {b}"]["gap"]
                         for b in e.HEIGHT_BINS]
                self.assertEqual(gaps5, sorted(gaps5))
                gaps3 = [by[f"Bo3 {b}"]["gap"]
                         for b in e.HEIGHT_BINS]
                self.assertLess(max(gaps3), 0.01)
                self.assertGreater(min(gaps3), -0.01)
            else:
                # Validacion: extremos Bo3 ordenan (el
                # medio no es monotono, declarado) y prima
                # Bo5 del alto; extremo bajo Bo5 no replica.
                self.assertLess(by["Bo3 fav 7+ bajo"]["gap"],
                                by["Bo3 fav 7+ alto"]["gap"])
                self.assertLess(by["Bo3 fav 7+ bajo"]["gap"],
                                -0.04)
                self.assertGreater(
                    by["Bo5 fav 7+ bajo"]["gap"], 0.09)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyBtts(unittest.TestCase):
    def test_headlines(self):
        a = kelly_btts.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["btts_yes"]["prob"],
                               0.538321, places=6)
        self.assertAlmostEqual(c["btts_no"]["prob"],
                               0.461679, places=6)
        self.assertAlmostEqual(c["btts_yes"]["kelly"],
                               0.052343, places=6)
        self.assertAlmostEqual(c["btts_no"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(c["btts_over"]["kelly"],
                               0.055106, places=6)
        self.assertAlmostEqual(c["btts_under"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(
            c["btts_yes"]["breakeven_odds"], 1.857628,
            places=6)
        self.assertAlmostEqual(
            c["btts_under"]["breakeven_odds"], 8.347676,
            places=6)

    def test_identities(self):
        k = kelly_btts
        a = k.analyze()
        c = a["chosen"]
        # Si/no espejo; combos parten el si.
        self.assertAlmostEqual(
            c["btts_yes"]["prob"] + c["btts_no"]["prob"],
            1.0, places=12)
        self.assertAlmostEqual(
            c["btts_over"]["prob"]
            + c["btts_under"]["prob"],
            c["btts_yes"]["prob"], places=9)
        # Combo no es producto de sueltas: BTTS y over
        # correlacionados (over 2,5 prob. via Poisson).
        self.assertGreater(c["btts_over"]["kelly"],
                           c["btts_yes"]["kelly"])
        for key, terms in c.items():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        ladder = [r["btts_yes"]["kelly"]
                  for r in a["ladder"]]
        self.assertEqual(ladder, sorted(ladder))
        with self.assertRaises(ValueError):
            k.analyze(lam_home=0.0)
        with self.assertRaises(ValueError):
            k.line_terms("btts_1h")


class TestDanceCheerSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = dance_cheer_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               0.75, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.09,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["dance_attentive_cpm"],
            12.820513, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.585, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               205.128205, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.230769, places=6)

    def test_identities(self):
        g = dance_cheer_sponsorship
        a = g.analyze()
        cpms = [r["dance_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["dance_attentive_cpm"],
                        g.BENCHMARK_CPM)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["dance_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestFanCrmDataRights(unittest.TestCase):
    def test_headlines(self):
        a = fan_crm_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.873789,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.023789,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.194555, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.632304, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.864748, places=6)
        self.assertAlmostEqual(a["extension_7_to_9"],
                               0.270575, places=6)

    def test_identities(self):
        r = fan_crm_data_rights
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
        # Cuenta justa: equilibrio casi la pactada.
        self.assertLess(abs(a["breakeven_share"] - r.SHARE),
                        0.01)
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave54(unittest.TestCase):
    def test_integration_and_wave54(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin32 = [e for e in catalog
                 if e["w"] == 32 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin32), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin32)
        for token in ("CXLIII", "fed", "exp", "health",
                      "30,96%", "SS", "20,98", "interest",
                      "16,81", "defense", "15,59", "CXLIV",
                      "net", "exports", "contrib", "-3,21pp",
                      "CXLV", "NERD", "1,684x", "7,64%",
                      "HERO", "2,033x", "10,54%", "CXLVI",
                      "VTI", "9,911x", "10,57", "ITOT",
                      "9,624x", "10,43"):
            self.assertIn(token, notes)
        spo63 = [e for e in catalog
                 if e["w"] == 63 and e["r"] == "Deporte"]
        self.assertEqual(len(spo63), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo63)
        for token in ("244", "entropy", "possession",
                      "origin", "attack", "4,799", "def",
                      "5,249", "245", "entry", "round",
                      "LL", "-5,09", "both", "246", "punt",
                      "temp", "cold-warm", "bombazo",
                      "+3,59", "pin", "-2,45", "247",
                      "bases", "outs", "RISP-empty",
                      "interaction", "-0,062"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w54 = [e for e in catalog
               if e["w"] == 54 and e["r"] == "Cruces"]
        self.assertEqual(len(w54), 4)
        for e in w54:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-altura",
                       "#kelly-btts",
                       "#patrocinio-baile",
                       "#derechos-datos-aficionados"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>62</option><option>63</option>"
                      "<option>64</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
