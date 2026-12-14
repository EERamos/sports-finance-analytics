"""Ola 46: indoor/outdoor proxy (ATP real), Kelly free
bet (simulacion), calentamiento y highlights
(ilustrativos), catalogo 465, glosario 263. Integracion:
deporte 53 real 204-207; deporte 54 real 208-211;
finanzas 29 y deporte 55 genericas."""
import json
import os
import unittest

from crossover import (ensemble_indoor_proxy,
                       highlights_clip_rights,
                       kelly_free_bet,
                       warmup_kit_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestIndoorProxy(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_indoor_proxy.analyze()
        self.assertEqual(a["label"], "Paris Masters")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0328, places=6)
        self.assertEqual(a["rows"][0]["n"], 195)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0246, places=6)
        self.assertEqual(a["rows"][1]["n"], 216)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        indoor = head[("indoor proxy (nombre)",
                       "test 2022-2026")]
        resto = head[("resto (proxy outdoor/"
                      "no clasificado)",
                      "test 2022-2026")]
        self.assertEqual((indoor["n"], resto["n"]),
                         (1531, 9756))
        self.assertAlmostEqual(indoor["gap"], 0.0168,
                               places=6)
        self.assertAlmostEqual(indoor["brier"], 0.212948,
                               places=6)
        self.assertAlmostEqual(resto["gap"], 0.0076,
                               places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_indoor_proxy.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("tourney_name", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_indoor_proxy
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_indoor_proxy
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_indoor_proxy
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["bins"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
            # Indoor proxy manda sobre el resto en ambos.
            self.assertGreater(bins[0]["gap"],
                               bins[1]["gap"])
        # Paris replica positivo; el proxy es por nombre.
        self.assertIn("Paris Masters", e.INDOOR_NAMES)
        self.assertEqual(
            e._category("Davis Cup Finals RR: ESP vs SRB"),
            e.CATEGORIES[3])
        with self.assertRaises(ValueError):
            e.analyze(4)


class TestKellyFreeBet(unittest.TestCase):
    def test_headlines(self):
        a = kelly_free_bet.analyze()
        self.assertAlmostEqual(a["chosen"]["prob"],
                               0.2375, places=9)
        self.assertAlmostEqual(
            a["chosen"]["expected_value"], 71.25,
            places=9)
        self.assertAlmostEqual(a["chosen"]["conversion"],
                               0.7125, places=9)
        self.assertAlmostEqual(
            a["breakeven_odds_for_target"], 3.80,
            places=9)
        self.assertAlmostEqual(a["stake_returned_value"],
                               95.00, places=9)

    def test_identities(self):
        k = kelly_free_bet
        a = k.analyze()
        vals = [r["expected_value"] for r in a["ladder"]]
        self.assertEqual(vals, sorted(vals))
        # Conversion crece con la cuota, nunca llega a 1.
        self.assertTrue(all(r["conversion"] < 1.0
                            for r in a["ladder"]))
        be = k.free_bet_value(
            a["breakeven_odds_for_target"])
        self.assertAlmostEqual(be["conversion"],
                               k.TARGET_CONVERSION,
                               places=9)
        with self.assertRaises(ValueError):
            k.analyze(odds=1.0)


class TestWarmupKitSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = warmup_kit_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               5.0, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.21,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["warmup_attentive_cpm"],
            47.619048, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.21, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               152.380952, places=6)
        self.assertAlmostEqual(a["breakeven_tune_in"],
                               0.666667, places=6)

    def test_identities(self):
        w = warmup_kit_sponsorship
        a = w.analyze()
        cpms = [r["warmup_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Tune-in multiplica: bajo la visibilidad sola.
        self.assertLess(a["chosen"]["effective_visibility"],
                        w.VISIBILITY)
        req = w.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["warmup_attentive_cpm"],
            w.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            w.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            w.effective_visibility(1.5)


class TestHighlightsClipRights(unittest.TestCase):
    def test_headlines(self):
        a = highlights_clip_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.753944,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.253944,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.331589, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.596861, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.457399, places=6)

    def test_identities(self):
        r = highlights_clip_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Cola muerta: 3->10 anos suma poco contra 1->3.
        self.assertLess(pvs[4] - pvs[2], pvs[2] - pvs[0])
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave46(unittest.TestCase):
    def test_integration_and_wave46(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo53 = [e for e in catalog
                 if e["w"] == 53 and e["r"] == "Deporte"]
        self.assertEqual(len(spo53), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo53)
        for token in ("204", "origin", "attack-central",
                      "xG", "3,91/100", "205", "hold",
                      "Top10", "86,58", "101+", "76,54",
                      "206", "punt", "continuity", "net",
                      "flat", "207", "entropy", "inning1",
                      "2,773", "9th", "2,867"):
            self.assertIn(token, notes)
        spo54 = [e for e in catalog
                 if e["w"] == 54 and e["r"] == "Deporte"]
        self.assertEqual(len(spo54), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo54)
        for token in ("208", "matrix", "attack",
                      "channel", "central", "xT",
                      "0,0246", "209", "seed", "hold",
                      "1-4", "86,31", "unseeded",
                      "78,17", "210", "punt", "return",
                      "new", "3,87", "60+", "4,11",
                      "211", "entropy", "empty", "2,822",
                      "RISP", "2,922"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w46 = [e for e in catalog
               if e["w"] == 46 and e["r"] == "Cruces"]
        self.assertEqual(len(w46), 4)
        for e in w46:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#indoor-proxy",
                       "#kelly-apuesta-gratis",
                       "#patrocinio-calentamiento",
                       "#derechos-highlights"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>54</option><option>55</option>"
                      "<option>56</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
