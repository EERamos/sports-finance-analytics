"""Ola 73: ronda x entrada rival (ATP real, sin proxy),
Kelly ambos marcan en una mitad (simulacion), gala
benefica y datos catering (ilustrativos), catalogo 745,
glosario 425, pulido 70 y copy legacy humanizado.
Integracion: finanzas 43 CLXXXVII-CLXXXX y deporte 82
320-323 reales; finanzas 44 y deporte 83 genericas."""
import json
import os
import unittest

from crossover import (catering_staff_data_rights,
                       charity_gala_sponsorship,
                       ensemble_round_opponent_entry,
                       kelly_both_score_half)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestRoundOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_round_opponent_entry.analyze(1)
        self.assertEqual(a["label"],
                         "temprana (R128+R64) rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.0049,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 389)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0573,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 537)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.223474, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["media (R32+R16) rival Q"]["gap"],
            -0.0187, places=6)
        self.assertEqual(
            head["media (R32+R16) rival Q"]["n"], 854)
        self.assertAlmostEqual(
            head["tardía (QF+SF+F) rival Q"]["gap"], 0.0050,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_round_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_round_opponent_entry.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_round_opponent_entry.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_round_opponent_entry.REAL["bins"])

    def test_identities(self):
        e = ensemble_round_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 13)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Rival Q negativo en test temprano y media; vive
        # temprano y se profundiza.
        for label in ("temprana (R128+R64) rival Q",
                      "media (R32+R16) rival Q"):
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        self.assertLess(
            by[("temprana (R128+R64) rival Q",
                "test 2022-2026")]["gap"],
            by[("temprana (R128+R64) rival Q",
                "validación 2018-2021")]["gap"])
        # Tardia rival Q voltea; celda chica.
        self.assertLess(
            by[("tardía (QF+SF+F) rival Q",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[("tardía (QF+SF+F) rival Q",
                "test 2022-2026")]["gap"], 0.0)
        # Rival directo positivo en test en los tres
        # tramos principales.
        for label in ("temprana (R128+R64) rival directo",
                      "media (R32+R16) rival directo",
                      "tardía (QF+SF+F) rival directo"):
            self.assertGreater(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Resto rival Q/WC/LL vacias en ambos periodos.
        for index in (13, 14, 15):
            self.assertEqual(e.analyze(index)["rows"], [])
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 32)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyBothScoreHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_both_score_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("ambos_misma_mitad", 0.417215, 0.015294),
                ("ambos_primera_mitad", 0.202873, 0.006052),
                ("ambos_segunda_mitad", 0.268893, 0.007783),
                ("ambos_cada_mitad", 0.054551, 0.001436)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ambos_misma_mitad"]["breakeven_odds"],
            2.396848, places=6)
        self.assertAlmostEqual(
            c["ambos_cada_mitad"]["breakeven_odds"],
            18.331453, places=6)

    def test_identities(self):
        k = kelly_both_score_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: misma = primera + segunda - cada.
        self.assertAlmostEqual(
            p["ambos_misma_mitad"],
            p["ambos_primera_mitad"]
            + p["ambos_segunda_mitad"]
            - p["ambos_cada_mitad"], places=9)
        # Producto: cada = primera x segunda (mitades
        # independientes en el simulador).
        self.assertAlmostEqual(
            p["ambos_cada_mitad"],
            p["ambos_primera_mitad"]
            * p["ambos_segunda_mitad"], places=9)
        # Simetria al espejar la fraccion de primer tiempo.
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["ambos_primera_mitad"],
            p["ambos_segunda_mitad"], places=9)
        self.assertAlmostEqual(
            q["ambos_misma_mitad"], p["ambos_misma_mitad"],
            places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestCharityGalaSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = charity_gala_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.666667, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.1972,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["gala_attentive_cpm"],
            33.330476, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.105009, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               39.996572, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.773267, places=6)

    def test_identities(self):
        g = charity_gala_sponsorship
        a = g.analyze()
        cpms = [r["gala_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["gala_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["gala_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestCateringStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = catering_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.128783,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.021217,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.116475, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.605671, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.118876,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.247659, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.809122, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.034157, places=6)

    def test_identities(self):
        r = catering_staff_data_rights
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
        # Al reves que seguridad (ola 72): no cierra.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave73Hub(unittest.TestCase):
    def test_integration_wave73_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin43 = [e for e in catalog
                 if e["w"] == 43 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin43), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin43)
        for token in ("CLXXXVII", "insurance", "32,88",
                      "imputed", "34,93", "CLXXXVIII",
                      "health", "70,94", "education",
                      "29,06", "CLXXXIX", "KWEB", "1,051x",
                      "CQQQ", "1,434x", "CLXXXX", "MOAT",
                      "4,260x", "MOTI", "1,768x"):
            self.assertIn(token, notes)
        spo82 = [e for e in catalog
                 if e["w"] == 82 and e["r"] == "Deporte"]
        self.assertEqual(len(spo82), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo82)
        for token in ("320", "lateral", "peak", "5,231",
                      "321", "age", "opp", "entry", "WC",
                      "+4,22", "+2,76", "322",
                      "international", "year", "slope",
                      "+0,003", "323", "exact", "inning",
                      "bases", "RISP", "+0,192", "1st"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w73 = [e for e in catalog
               if e["w"] == 73 and e["r"] == "Cruces"]
        self.assertEqual(len(w73), 4)
        for e in w73:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#ronda-entrada-rival",
                       "#kelly-ambos-marcan-mitad",
                       "#patrocinio-gala-benefica",
                       "#derechos-datos-catering"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>81</option><option>82</option>"
                      "<option>83</option>", html)
        # Hub mayor + pulido 70: hero ronda x rival con
        # valores extremos y celda vacia, contadores 745.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-eroe"', 'id="eroe-csv"',
                      'id="eroe-png"', "temprana rival Q",
                      "−5,73 pp",
                      "sports-analytics/futbol/",
                      "sports-analytics/nfl/", "sports-analytics/mlb/",
                      "sports-analytics/tenis/", "sports-analytics/f1/",
                      "sports-analytics/nba/", "carpeta madre",
                      "NBA", "bloqueado"):
            self.assertIn(token, html)
        with open(os.path.join(DOCS, "hub.js"),
                  encoding="utf-8") as f:
            hub = f.read()
        for token in ("prefers-reduced-motion", "hub-theme",
                      "IntersectionObserver", "data-count",
                      "EHDR_SIGNED", "vacía"):
            self.assertIn(token, hub)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
