"""Ola 84: manos x nivel (ATP real, sin proxy;
revisado, no existia, sin pivotar a ronda), Kelly
exactamente un equipo en blanco en exactamente una
mitad (simulacion), partido inaugural y datos personal
limpieza (ilustrativos), catalogo 873, glosario 491,
pulido 81 y copy legacy humanizado. Integracion:
finanzas 53 CCXXVII-CCXXX y deporte 93 364-367 reales;
finanzas 54 y deporte 94 genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (cleaning_staff_data_rights,
                       ensemble_handedness_level,
                       kelly_exactly_one_team_blank_exactly_one_half,
                       opening_match_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHandednessLevel(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_handedness_level.analyze()
        self.assertEqual(a["label"],
                         "favorito R, rival R Grand Slam (G)")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0542,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 1261)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0586,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 1506)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.181047, places=6)
        head = {r["label"]: r for r in a["headline"]}
        ll_a = head["favorito L, rival L ATP 250/500 (A)"]
        self.assertAlmostEqual(ll_a["gap"], -0.0345, places=6)
        self.assertEqual(ll_a["n"], 100)
        self.assertAlmostEqual(ll_a["brier"], 0.220751,
                               places=6)
        self.assertAlmostEqual(
            head["favorito L, rival L Masters 1000 (M)"]["gap"],
            -0.1647, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_handedness_level.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_handedness_level
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_handedness_level
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 0),
                ("test 2022-2026", 11287, 32)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            # 16 celdas con partidos de 16 por periodo.
            self.assertEqual(len(rows), 16)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Grand Slam positivo con las 4 manos en test;
        # R-R/R-L/L-R tambien en validacion.
        for label in ("favorito R, rival R Grand Slam (G)",
                      "favorito R, rival L Grand Slam (G)",
                      "favorito L, rival R Grand Slam (G)",
                      "favorito L, rival L Grand Slam (G)"):
            self.assertGreater(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        for label, sign in (
                ("favorito R, rival R Grand Slam (G)", 1),
                ("favorito L, rival L ATP 250/500 (A)", -1),
                ("favorito R, rival R Masters 1000 (M)", -1),
                ("favorito L, rival R Masters 1000 (M)", -1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        # R-L Masters y L-L Masters voltean; L-L chico.
        self.assertLess(
            by[("favorito R, rival L Masters 1000 (M)",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[("favorito R, rival L Masters 1000 (M)",
                "test 2022-2026")]["gap"], 0.0)
        self.assertGreater(
            by[("favorito L, rival L Masters 1000 (M)",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito L, rival L Masters 1000 (M)",
                "test 2022-2026")]["gap"], 0.0)
        for index in range(16):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 5)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyExactlyOneBlankExactlyOneHalf(
        unittest.TestCase):
    def test_headlines(self):
        c = kelly_exactly_one_team_blank_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("exactamente_un_equipo_en_blanco_"
                 "exactamente_una", 0.499996, 0.028294),
                ("al_menos_uno_en_blanco_exactamente_una",
                 0.746837, 0.062612),
                ("ambos_en_blanco_exactamente_una_cada_uno",
                 0.246841, 0.015099),
                ("ningun_equipo_en_blanco_exactamente_una",
                 0.253163, 0.012248)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["exactamente_un_equipo_en_blanco_"
              "exactamente_una"]["breakeven_odds"],
            2.000015, places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_en_blanco_exactamente_una"]
            ["breakeven_odds"], 1.338981, places=6)

    def test_identities(self):
        k = kelly_exactly_one_team_blank_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Exactamente uno + ambos = al menos uno;
        # exactamente uno + ambos + ninguno = 1.
        self.assertAlmostEqual(
            p["exactamente_un_equipo_en_blanco_"
              "exactamente_una"]
            + p["ambos_en_blanco_exactamente_una_cada_uno"],
            p["al_menos_uno_en_blanco_exactamente_una"],
            places=9)
        self.assertAlmostEqual(
            p["exactamente_un_equipo_en_blanco_"
              "exactamente_una"]
            + p["ambos_en_blanco_exactamente_una_cada_uno"]
            + p["ningun_equipo_en_blanco_exactamente_una"],
            1.0, places=9)
        # Cerrada: exactamente uno de los dos patrones
        # (independencia supuesta).
        f = 0.45
        def blank_exactly_one(lam):
            q1 = math.exp(-lam * f)
            q2 = math.exp(-lam * (1.0 - f))
            return q1 * (1.0 - q2) + q2 * (1.0 - q1)
        pt, pr = blank_exactly_one(1.55), \
            blank_exactly_one(1.15)
        self.assertAlmostEqual(
            p["exactamente_un_equipo_en_blanco_"
              "exactamente_una"],
            pt * (1.0 - pr) + pr * (1.0 - pt), places=9)
        self.assertAlmostEqual(
            p["ambos_en_blanco_exactamente_una_cada_uno"],
            pt * pr, places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestOpeningMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = opening_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.928571, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2508,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["opening_match_attentive_cpm"],
            21.167784, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.259829, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               47.415837, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.558830, places=6)

    def test_identities(self):
        t = opening_match_sponsorship
        a = t.analyze()
        cpms = [r["opening_match_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(
            a["chosen"]["opening_match_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["opening_match_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestCleaningStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = cleaning_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.053276,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.016724,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.131392, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.578123, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.067806,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.121081, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.804790, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.013573, places=6)

    def test_identities(self):
        r = cleaning_staff_data_rights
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
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave84Hub(unittest.TestCase):
    def test_integration_wave84_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin53 = [e for e in catalog
                 if e["w"] == 53 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin53), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin53)
        for token in ("CCXXVII", "PCE", "nursing", "price",
                      "69,2", "volume", "30,8", "2019",
                      "CCXXVIII", "manufacturing", "88,66%",
                      "education", "CCXXIX", "EWS", "CAGR",
                      "4,65", "ASEA", "4,60", "FLSG",
                      "nonexistent", "pivot", "CCXXX",
                      "SMDV", "7,55", "VYM", "10,61"):
            self.assertIn(token, notes)
        spo93 = [e for e in catalog
                 if e["w"] == 93 and e["r"] == "Deporte"]
        self.assertEqual(len(spo93), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo93)
        for token in ("364", "entropy", "possession",
                      "length", "range", "4,891", "5,379",
                      "365", "entry", "level", "surface",
                      "Q", "hard", "-4,63pp", "Grand Slam",
                      "-3,20", "ATP250/500", "366", "intl",
                      "designated", "wind", "missing",
                      "DiD", "-3,73", "small", "367",
                      "exact", "inning", "bases", "half",
                      "RISP", "empty", "early", "+0,165",
                      "top"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w84 = [e for e in catalog
               if e["w"] == 84 and e["r"] == "Cruces"]
        self.assertEqual(len(w84), 4)
        for e in w84:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#manos-nivel",
                       "#kelly-exactamente-uno-en-blanco-"
                       "exactamente-una-mitad",
                       "#patrocinio-partido-inaugural",
                       "#derechos-datos-personal-limpieza"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>91</option><option>92</option>"
                      "<option>93</option><option>94</option>",
                      html)
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-ehlv"', 'id="ehlv-csv"',
                      'id="ehlv-png"',
                      "favorito R", "+5,86 pp",
                      "sports-analytics/futbol/",
                      "sports-analytics/nfl/",
                      "sports-analytics/mlb/",
                      "sports-analytics/tenis/",
                      "sports-analytics/f1/",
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
