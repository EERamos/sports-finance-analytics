"""Ola 50: formato x ronda (ATP real), Kelly push
(simulacion), espinilleras y datos rendimiento
(ilustrativos), catalogo 505, glosario 287. Integracion:
deporte 58 real 224-227 y 59 real 228-231; finanzas 30
y deporte 60 genericas."""
import json
import os
import unittest

from crossover import (ensemble_bestof_round,
                       kelly_void_push,
                       performance_data_rights,
                       shin_guard_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofRound(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_round.analyze(5)
        self.assertEqual(a["label"], "Bo5 media")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0623, places=6)
        self.assertEqual(a["rows"][0]["n"], 346)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.1008, places=6)
        self.assertEqual(a["rows"][1]["n"], 418)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.161888, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["Bo5 temprana"]["gap"],
                               0.0411, places=6)
        self.assertEqual(head["Bo5 temprana"]["n"], 1458)
        self.assertAlmostEqual(head["Bo5 tardía"]["gap"],
                               0.0654, places=6)
        self.assertAlmostEqual(head["Bo3 temprana"]["gap"],
                               -0.0097, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_round.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_round
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_round
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_round
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            # Bo5 brecha grande en los cuatro tramos.
            for r in rows:
                if r["format"] == 5:
                    self.assertGreater(r["gap"], 0.03)
            # Bo3 chica salvo resto validacion, que voltea.
            bo3 = {r["label"]: r for r in rows
                   if r["format"] == 3}
            for label in ("Bo3 temprana", "Bo3 media",
                          "Bo3 tardía"):
                self.assertLess(abs(bo3[label]["gap"]),
                                0.012)
            # Brier Bo5 menor que Bo3 en tramos con n.
            for name in ("temprana", "media", "tardía"):
                b5 = [r for r in rows
                      if r["format"] == 5
                      and r["round_bin"] == name][0]
                b3 = [r for r in rows
                      if r["format"] == 3
                      and r["round_bin"] == name][0]
                self.assertLess(b5["brier"], b3["brier"])
        resto = {r["period"]: r for r in e.REAL["signed"]
                 if r["label"] == "Bo3 resto"}
        self.assertGreater(
            resto["validación 2018-2021"]["gap"], 0.04)
        self.assertLess(resto["test 2022-2026"]["gap"], 0.0)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyVoidPush(unittest.TestCase):
    def test_headlines(self):
        a = kelly_void_push.analyze()
        self.assertAlmostEqual(a["plain"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(
            a["chosen"]["prob_lose"], 0.40, places=9)
        self.assertAlmostEqual(a["chosen"]["kelly"],
                               0.111111, places=6)
        self.assertAlmostEqual(a["chosen"]["ev_per_unit"],
                               0.10, places=9)
        self.assertAlmostEqual(
            a["chosen"]["breakeven_prob_win"], 0.45,
            places=9)
        self.assertAlmostEqual(
            a["breakeven_push_for_target"], 0.130435,
            places=6)

    def test_identities(self):
        k = kelly_void_push
        a = k.analyze()
        kellys = [r["kelly"] for r in a["ladder"]]
        self.assertEqual(kellys, sorted(kellys))
        be = k.push_terms(a["breakeven_push_for_target"])
        self.assertAlmostEqual(be["kelly"],
                               k.TARGET_KELLY, places=9)
        # En la probabilidad de equilibrio, EV cero.
        p = a["chosen"]["breakeven_prob_win"]
        self.assertAlmostEqual(
            k.push_terms(prob_win=p)["ev_per_unit"],
            0.0, places=9)
        # Probabilidades suman uno en toda la escalera.
        for r in a["ladder"]:
            self.assertAlmostEqual(
                r["prob_win"] + r["push"] + r["prob_lose"],
                1.0, places=9)
        with self.assertRaises(ValueError):
            k.analyze(push=0.50)
        with self.assertRaises(ValueError):
            k.analyze(push=-0.01)


class TestShinGuardSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = shin_guard_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               0.75, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.024,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["shin_guard_attentive_cpm"],
            78.125, places=9)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.048, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               625.0, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.9375, places=9)

    def test_identities(self):
        g = shin_guard_sponsorship
        a = g.analyze()
        cpms = [r["shin_guard_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["effective_visibility"],
                        g.IN_FRAME)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["shin_guard_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestPerformanceDataRights(unittest.TestCase):
    def test_headlines(self):
        a = performance_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 1.484840,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.284840,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.282859, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.727351, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.807142, places=6)
        self.assertAlmostEqual(a["extension_5_to_10"],
                               1.624824, places=6)

    def test_identities(self):
        r = performance_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Cola viva: extender suma mas que otro PV entero.
        self.assertGreater(a["extension_5_to_10"],
                           a["pv_share"])
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave50(unittest.TestCase):
    def test_integration_and_wave50(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo58 = [e for e in catalog
                 if e["w"] == 58 and e["r"] == "Deporte"]
        self.assertEqual(len(spo58), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo58)
        for token in ("224", "entropy", "formation", "442",
                      "5,343", "225", "indoor", "hold",
                      "81,67", "79,88", "226", "punt",
                      "losing15", "gross", "48,7", "227",
                      "park", "TOR", "2,928", "TB", "2,764"):
            self.assertIn(token, notes)
        spo59 = [e for e in catalog
                 if e["w"] == 59 and e["r"] == "Deporte"]
        self.assertEqual(len(spo59), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo59)
        for token in ("228", "entropy", "+1", "5,281",
                      "229", "month", "Jun", "hold",
                      "83,66", "Apr", "75,82", "230",
                      "punt", "Q4", "gross", "46,5", "231",
                      "home", "2,852", "away", "2,859"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w50 = [e for e in catalog
               if e["w"] == 50 and e["r"] == "Cruces"]
        self.assertEqual(len(w50), 4)
        for e in w50:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-ronda",
                       "#kelly-push",
                       "#patrocinio-espinilleras",
                       "#derechos-datos-rendimiento"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>58</option><option>59</option>"
                      "<option>60</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
