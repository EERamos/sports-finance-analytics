"""Ola 47: mes/temporada (ATP real), Kelly cashback
(simulacion), balon y datos/feed (ilustrativos),
catalogo 473, glosario 269. Integracion: deporte 55
real 212-215; finanzas 29 y deporte 56 genericas."""
import json
import os
import unittest

from crossover import (ball_sponsorship, data_rights_feed,
                       ensemble_month_season,
                       kelly_cashback)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestMonthSeason(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_month_season.analyze(1)
        self.assertEqual(a["label"], "abr-jun")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0235, places=6)
        self.assertEqual(a["rows"][0]["n"], 2076)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0177, places=6)
        self.assertEqual(a["rows"][1]["n"], 3273)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.212078, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        jul = head[("jul-sep", "test 2022-2026")]
        octd = head[("oct-dic", "test 2022-2026")]
        self.assertEqual((jul["n"], octd["n"]),
                         (2781, 1465))
        self.assertAlmostEqual(jul["gap"], -0.0020,
                               places=6)
        self.assertAlmostEqual(octd["gap"], 0.0036,
                               places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_month_season.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("tourney_date", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_month_season
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_month_season
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_month_season
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["bins"]
                    if r["period"] == period]
            self.assertEqual(len(signed), 12)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
        # abr-jun manda en test; jul-sep se apaga.
        test_bins = [r for r in e.REAL["bins"]
                     if r["period"].startswith("test")]
        self.assertEqual(max(test_bins,
                             key=lambda r: r["gap"])
                         ["label"], "abr-jun")
        self.assertLess(test_bins[2]["gap"], 0.0)
        # Junio replica positivo; septiembre negativo.
        months = {(r["label"], r["period"]): r
                  for r in e.REAL["signed"]}
        self.assertGreater(
            months[("jun", "validación 2018-2021")]["gap"],
            0.0)
        self.assertGreater(
            months[("jun", "test 2022-2026")]["gap"], 0.0)
        self.assertLess(
            months[("sep", "test 2022-2026")]["gap"], 0.0)
        self.assertEqual(e._season(1), "ene-mar")
        self.assertEqual(e._season(12), "oct-dic")
        with self.assertRaises(ValueError):
            e.analyze(4)
        with self.assertRaises(ValueError):
            e._season(13)


class TestKellyCashback(unittest.TestCase):
    def test_headlines(self):
        a = kelly_cashback.analyze()
        self.assertAlmostEqual(a["plain"]["kelly"],
                               0.10, places=9)
        self.assertAlmostEqual(a["chosen"]["kelly"],
                               0.161111, places=6)
        self.assertAlmostEqual(a["chosen"]["ev_per_unit"],
                               0.145, places=9)
        self.assertAlmostEqual(
            a["chosen"]["breakeven_prob"],
            0.473684, places=6)
        self.assertAlmostEqual(
            a["breakeven_cashback_for_target"],
            0.153846, places=6)

    def test_identities(self):
        k = kelly_cashback
        a = k.analyze()
        kellys = [r["kelly"] for r in a["ladder"]]
        self.assertEqual(kellys, sorted(kellys))
        be = k.cashback_terms(
            a["breakeven_cashback_for_target"])
        self.assertAlmostEqual(be["kelly"],
                               k.TARGET_KELLY, places=9)
        # En la probabilidad de equilibrio, EV cero.
        p = a["chosen"]["breakeven_prob"]
        self.assertAlmostEqual(
            k.cashback_terms(prob=p)["ev_per_unit"],
            0.0, places=9)
        with self.assertRaises(ValueError):
            k.analyze(cashback=1.0)


class TestBallSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = ball_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               2.25, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.12,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["ball_attentive_cpm"],
            37.50, places=9)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.30, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               300.0, places=9)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.60, places=9)

    def test_identities(self):
        b = ball_sponsorship
        a = b.analyze()
        cpms = [r["ball_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["effective_visibility"],
                        b.IN_FRAME)
        req = b.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["ball_attentive_cpm"],
            b.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            b.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            b.effective_visibility(1.5)


class TestDataRightsFeed(unittest.TestCase):
    def test_headlines(self):
        a = data_rights_feed.analyze()
        self.assertAlmostEqual(a["pv_share"], 1.868110,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.268110,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.342592, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               1.027777, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.766414, places=6)
        self.assertAlmostEqual(a["extension_4_to_8"],
                               2.231635, places=6)

    def test_identities(self):
        r = data_rights_feed
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Cola viva: extender suma mas que el PV de 4 anos.
        self.assertGreater(a["extension_4_to_8"],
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


class TestCatalogWave47(unittest.TestCase):
    def test_integration_and_wave47(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo55 = [e for e in catalog
                 if e["w"] == 55 and e["r"] == "Deporte"]
        self.assertEqual(len(spo55), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo55)
        for token in ("212", "matrix", "entropy", "Iran",
                      "5,367", "Spain", "5,034",
                      "213", "entry", "hold", "direct",
                      "80,81", "LL", "75,14",
                      "214", "punt", "landing", "hang",
                      "time", "unobservable",
                      "215", "outs", "peak", "1"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w47 = [e for e in catalog
               if e["w"] == 47 and e["r"] == "Cruces"]
        self.assertEqual(len(w47), 4)
        for e in w47:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#mes-temporada",
                       "#kelly-cashback",
                       "#patrocinio-balon",
                       "#derechos-datos"):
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
