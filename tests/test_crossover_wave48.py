"""Ola 48: transicion de superficie (ATP real), Kelly
odds boost (simulacion), guante y datos para apuestas
(ilustrativos), catalogo 485, glosario 275. Integracion:
finanzas 29 real CXXIX-CXXXII; deporte 56 real 216-219;
finanzas 30 y deporte 57 genericas."""
import json
import os
import unittest

from crossover import (betting_data_rights,
                       ensemble_surface_transition,
                       glove_sponsorship,
                       kelly_odds_boost)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceTransition(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_transition.analyze(1)
        self.assertEqual(a["label"], "jun a césped")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0293, places=6)
        self.assertEqual(a["rows"][0]["n"], 551)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0313, places=6)
        self.assertEqual(a["rows"][1]["n"], 830)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.213873, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        tr_v = head[("transición",
                     "validación 2018-2021")]
        tr_t = head[("transición", "test 2022-2026")]
        es_t = head[("estable", "test 2022-2026")]
        self.assertEqual((tr_v["n"], tr_t["n"], es_t["n"]),
                         (2168, 3099, 8188))
        self.assertAlmostEqual(tr_v["gap"], 0.0034,
                               places=6)
        self.assertAlmostEqual(tr_t["gap"], 0.0156,
                               places=6)
        self.assertAlmostEqual(tr_t["brier"], 0.215577,
                               places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_transition.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("transicion", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_surface_transition
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_surface_transition
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_surface_transition
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["bins"]
                    if r["period"] == period]
            self.assertEqual(len(signed), 4)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
            # Brier de transicion peor en ambos periodos.
            self.assertGreater(bins[0]["brier"],
                               bins[1]["brier"])
        # La brecha relativa voltea entre periodos.
        bins = {(r["label"], r["period"]): r
                for r in e.REAL["bins"]}
        self.assertLess(
            bins[("transición",
                  "validación 2018-2021")]["gap"],
            bins[("estable",
                  "validación 2018-2021")]["gap"])
        self.assertGreater(
            bins[("transición", "test 2022-2026")]["gap"],
            bins[("estable", "test 2022-2026")]["gap"])
        # Junio replica positivo; abril es chico.
        months = {(r["label"], r["period"]): r
                  for r in e.REAL["signed"]}
        self.assertGreater(
            months[("jun a césped",
                    "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            months[("jun a césped",
                    "test 2022-2026")]["gap"], 0.0)
        self.assertLess(
            abs(months[("abr a arcilla",
                        "test 2022-2026")]["gap"]), 0.01)
        self.assertEqual(e._label(4), "abr a arcilla")
        self.assertEqual(e._label(5), "estable")
        with self.assertRaises(ValueError):
            e.analyze(4)
        with self.assertRaises(ValueError):
            e._label(13)


class TestKellyOddsBoost(unittest.TestCase):
    def test_headlines(self):
        a = kelly_odds_boost.analyze()
        self.assertAlmostEqual(a["plain"]["kelly"],
                               0.10, places=9)
        self.assertAlmostEqual(a["chosen"]["boosted_odds"],
                               2.25, places=9)
        self.assertAlmostEqual(a["chosen"]["kelly"],
                               0.19, places=9)
        self.assertAlmostEqual(a["chosen"]["ev_per_unit"],
                               0.2375, places=9)
        self.assertAlmostEqual(
            a["chosen"]["breakeven_prob"],
            0.444444, places=6)
        self.assertAlmostEqual(
            a["breakeven_boost_for_target"],
            0.285714, places=6)

    def test_identities(self):
        k = kelly_odds_boost
        a = k.analyze()
        kellys = [r["kelly"] for r in a["ladder"]]
        self.assertEqual(kellys, sorted(kellys))
        be = k.boost_terms(
            a["breakeven_boost_for_target"])
        self.assertAlmostEqual(be["kelly"],
                               k.TARGET_KELLY, places=9)
        # En la probabilidad de equilibrio, EV cero.
        p = a["chosen"]["breakeven_prob"]
        self.assertAlmostEqual(
            k.boost_terms(prob=p)["ev_per_unit"],
            0.0, places=9)
        with self.assertRaises(ValueError):
            k.analyze(boost=-0.1)


class TestGloveSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = glove_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               2.00, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.10,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["glove_attentive_cpm"],
            40.00, places=9)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.1875, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               240.0, places=9)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.80, places=9)

    def test_identities(self):
        g = glove_sponsorship
        a = g.analyze()
        cpms = [r["glove_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["effective_visibility"],
                        g.IN_FRAME)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["glove_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestBettingDataRights(unittest.TestCase):
    def test_headlines(self):
        a = betting_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 2.861517,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.861517,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.244625, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               1.048395, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.833210, places=6)
        self.assertAlmostEqual(a["extension_5_to_10"],
                               4.421190, places=6)

    def test_identities(self):
        r = betting_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Cola viva: extender suma mas que el PV de 5 anos.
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


class TestCatalogWave48(unittest.TestCase):
    def test_integration_and_wave48(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin29 = [e for e in catalog
                 if e["w"] == 29 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin29), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin29)
        for token in ("CXXIX", "fed", "receipts", "18,44",
                      "exp", "23,91", "CXXX", "openness",
                      "26,38", "CXXXI", "UFO", "1,511",
                      "ARKX", "1,343", "CXXXII", "QUAL",
                      "5,262", "SPHQ", "5,380"):
            self.assertIn(token, notes)
        spo56 = [e for e in catalog
                 if e["w"] == 56 and e["r"] == "Deporte"]
        self.assertEqual(len(spo56), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo56)
        for token in ("216", "player", "entropy",
                      "Amrabat", "-0,155", "split", "0,875",
                      "217", "round", "hold", "R128",
                      "78,99", "Final", "82,56",
                      "218", "punt", "landing", "0,800",
                      "219", "win5+", "3,041", "lose",
                      "2,791", "composition"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w48 = [e for e in catalog
               if e["w"] == 48 and e["r"] == "Cruces"]
        self.assertEqual(len(w48), 4)
        for e in w48:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#transicion-superficie",
                       "#kelly-odds-boost",
                       "#patrocinio-guante",
                       "#derechos-datos-apuestas"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>55</option><option>56</option>"
                      "<option>57</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
