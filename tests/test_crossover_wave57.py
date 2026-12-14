"""Ola 57: formato x indoor proxy (ATP real, proxy
declarado), Kelly primer goleador (simulacion), peto y
datos estacionamiento (ilustrativos), catalogo 577,
glosario 329. Integracion: deporte 66 256-259 reales;
finanzas 34 y deporte 67 genericas."""
import json
import math
import os
import unittest

from crossover import (ensemble_bestof_indoor_proxy,
                       kelly_first_scorer,
                       parking_data_rights,
                       warmup_bib_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofIndoorProxy(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_indoor_proxy.analyze(0)
        self.assertEqual(a["label"],
                         "Bo3 indoor proxy (nombre)")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0264, places=6)
        self.assertEqual(a["rows"][0]["n"], 1500)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0169, places=6)
        self.assertEqual(a["rows"][1]["n"], 1487)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.212524, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["Bo3 resto (proxy outdoor/no clasificado)"]
            ["gap"], -0.0048, places=6)
        self.assertAlmostEqual(
            head["Bo5 indoor proxy (nombre)"]["gap"],
            0.0143, places=6)
        self.assertEqual(
            head["Bo5 indoor proxy (nombre)"]["n"], 44)
        self.assertAlmostEqual(
            head["Bo5 resto (proxy outdoor/no clasificado)"]
            ["gap"], 0.0557, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_indoor_proxy.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("INDOOR_NAMES", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_indoor_proxy
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_indoor_proxy
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_indoor_proxy
        for period, total, cells in (
                ("validación 2018-2021", 8445, 3),
                ("test 2022-2026", 11287, 4)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), cells)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Indoor proxy Bo3 replica sobre el resto Bo3.
            self.assertGreater(
                by["Bo3 indoor proxy (nombre)"]["gap"],
                by["Bo3 resto (proxy outdoor/no "
                   "clasificado)"]["gap"] + 0.01)
            # La timidez Bo5 del resto no necesita techo.
            self.assertGreater(
                by["Bo5 resto (proxy outdoor/no "
                   "clasificado)"]["gap"], 0.05)
            if period.startswith("valid"):
                # Celda Bo5 indoor proxy vacia.
                self.assertNotIn(
                    "Bo5 indoor proxy (nombre)", by)
            else:
                self.assertLess(
                    by["Bo5 indoor proxy (nombre)"]["n"],
                    100)
        self.assertEqual(len(e.analyze(2)["rows"]), 1)
        with self.assertRaises(ValueError):
            e.analyze(4)


class TestKellyFirstScorer(unittest.TestCase):
    def test_headlines(self):
        a = kelly_first_scorer.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["delantero"]["prob"],
                               0.160648, places=6)
        self.assertAlmostEqual(c["delantero"]["kelly"],
                               0.008038, places=6)
        self.assertAlmostEqual(c["extremo"]["prob"],
                               0.107099, places=6)
        self.assertAlmostEqual(c["extremo"]["kelly"],
                               0.007887, places=6)
        self.assertAlmostEqual(c["mediocampista"]["kelly"],
                               0.001876, places=6)
        self.assertAlmostEqual(c["defensa"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(a["no_goal_prob"],
                               0.067206, places=6)
        self.assertAlmostEqual(
            c["delantero"]["breakeven_odds"], 6.224792,
            places=6)
        self.assertAlmostEqual(
            c["defensa"]["breakeven_odds"], 37.348752,
            places=6)

    def test_identities(self):
        k = kelly_first_scorer
        a = k.analyze()
        c = a["chosen"]
        # Abrir es menos de la mitad de marcar alguna vez.
        for terms in c.values():
            self.assertLess(terms["prob"],
                            0.5 * terms["anytime_prob"])
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Cuotas de primer gol suman con el resto y sin gol.
        total = k.TEAM_LAMBDA + k.RIVAL_LAMBDA
        self.assertAlmostEqual(
            a["no_goal_prob"], math.exp(-total), places=12)
        # Rival mas fuerte: todo Kelly de primer gol cae.
        for key in c:
            ks = [r[key]["kelly"] for r in a["ladder"]]
            self.assertEqual(ks, sorted(ks, reverse=True))
        with self.assertRaises(ValueError):
            k.analyze(rival_lambda=-0.1)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestWarmupBibSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = warmup_bib_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               1.5, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.1056,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["bib_attentive_cpm"],
            31.565657, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.14256, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               151.515152, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.606061, places=6)

    def test_identities(self):
        g = warmup_bib_sponsorship
        a = g.analyze()
        cpms = [r["bib_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["bib_attentive_cpm"],
            g.BENCHMARK_CPM)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["bib_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestParkingDataRights(unittest.TestCase):
    def test_headlines(self):
        a = parking_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.293775,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.086225,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.232831, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.439793, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.810616, places=6)
        self.assertAlmostEqual(a["extension_5_to_7"],
                               0.129033, places=6)

    def test_identities(self):
        r = parking_data_rights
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


class TestCatalogWave57(unittest.TestCase):
    def test_integration_and_wave57(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo66 = [e for e in catalog
                 if e["w"] == 66 and e["r"] == "Deporte"]
        self.assertEqual(len(spo66), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo66)
        for token in ("256", "entropy", "possession",
                      "speed", "<0,20", "5,398", "0,60+",
                      "4,449", "257", "entry", "age",
                      "WC", "-5,63", "-1,66", "LL33+",
                      "-8,26", "258", "punt", "roof",
                      "surface", "interaction", "-1,02",
                      "final", "259", "bases", "score",
                      "RISP-empty", "+0,098", "+0,108"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w57 = [e for e in catalog
               if e["w"] == 57 and e["r"] == "Cruces"]
        self.assertEqual(len(w57), 4)
        for e in w57:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-indoor",
                       "#kelly-primer-goleador",
                       "#patrocinio-peto",
                       "#derechos-datos-estacionamiento"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>65</option><option>66</option>"
                      "<option>67</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
