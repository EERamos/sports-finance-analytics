"""Ola 83: manos x entrada rival (ATP real, sin
proxy), Kelly al menos uno en blanco en exactamente
una mitad (simulacion), partido benefico de vuelta y
datos personal mensajeria (ilustrativos), catalogo
861, glosario 485, pulido 80 y copy legacy
humanizado. Integracion: finanzas 52 CCXXIII-CCXXVI y
deporte 92 360-363 reales; finanzas 53 y deporte 93
genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (charity_match_sponsorship_return,
                       courier_staff_data_rights,
                       ensemble_handedness_opponent_entry,
                       kelly_at_least_one_team_blank_exactly_one_half)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHandednessOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_handedness_opponent_entry.analyze()
        self.assertEqual(a["label"],
                         "favorito L, rival L rival directo")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.023,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 124)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0515,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 102)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.231344, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["favorito L, rival L rival Q"]["gap"],
            -0.0541, places=6)
        self.assertEqual(
            head["favorito L, rival L rival Q"]["n"], 42)
        self.assertAlmostEqual(
            head["favorito R, rival L rival Q"]["gap"],
            -0.0744, places=6)
        self.assertAlmostEqual(
            head["favorito R, rival R rival Q"]["gap"],
            -0.0211, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_handedness_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_handedness_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_handedness_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 237)):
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
        # L-L directo/Q y R-R rival Q replican negativos;
        # R-R directo replica positivo.
        for label, sign in (
                ("favorito L, rival L rival directo", -1),
                ("favorito L, rival L rival Q", -1),
                ("favorito R, rival R rival Q", -1),
                ("favorito R, rival R rival directo", 1),
                ("favorito L, rival R rival directo", 1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        # R contra L Q voltea fuerte; L-L WC chico voltea.
        self.assertGreater(
            by[("favorito R, rival L rival Q",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito R, rival L rival Q",
                "test 2022-2026")]["gap"], 0.0)
        self.assertLess(
            by[("favorito L, rival L rival WC",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[("favorito L, rival L rival WC",
                "test 2022-2026")]["gap"], 0.0)
        for index in range(16):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyAtLeastOneBlankExactlyOneHalf(
        unittest.TestCase):
    def test_headlines(self):
        c = kelly_at_least_one_team_blank_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("al_menos_uno_en_blanco_exactamente_una",
                 0.746837, 0.043605),
                ("exactamente_un_equipo_en_blanco_"
                 "exactamente_una", 0.499996, 0.019223),
                ("ambos_en_blanco_exactamente_una_cada_uno",
                 0.246841, 0.011478),
                ("ningun_equipo_en_blanco_exactamente_una",
                 0.253163, 0.008299)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_en_blanco_exactamente_una"]
            ["breakeven_odds"], 1.338981, places=6)
        self.assertAlmostEqual(
            c["exactamente_un_equipo_en_blanco_"
              "exactamente_una"]["breakeven_odds"],
            2.000015, places=6)

    def test_identities(self):
        k = kelly_at_least_one_team_blank_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Exactamente uno + ambos = al menos uno;
        # al menos uno + ninguno = 1.
        self.assertAlmostEqual(
            p["al_menos_uno_en_blanco_exactamente_una"],
            p["exactamente_un_equipo_en_blanco_"
              "exactamente_una"]
            + p["ambos_en_blanco_exactamente_una_cada_uno"],
            places=9)
        self.assertAlmostEqual(
            p["al_menos_uno_en_blanco_exactamente_una"]
            + p["ningun_equipo_en_blanco_exactamente_una"],
            1.0, places=9)
        # Cerrada: union de cada equipo en blanco
        # exactamente una mitad (independencia supuesta).
        f = 0.45
        def blank_exactly_one(lam):
            q1 = math.exp(-lam * f)
            q2 = math.exp(-lam * (1.0 - f))
            return q1 * (1.0 - q2) + q2 * (1.0 - q1)
        pt, pr = blank_exactly_one(1.55), \
            blank_exactly_one(1.15)
        self.assertAlmostEqual(
            p["al_menos_uno_en_blanco_exactamente_una"],
            pt + pr - pt * pr, places=9)
        self.assertAlmostEqual(
            p["exactamente_un_equipo_en_blanco_"
              "exactamente_una"],
            pt * (1.0 - pr) + pr * (1.0 - pt), places=9)
        self.assertAlmostEqual(
            p["ningun_equipo_en_blanco_exactamente_una"],
            (1.0 - pt) * (1.0 - pr), places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestCharityMatchSponsorshipReturn(unittest.TestCase):
    def test_headlines(self):
        a = charity_match_sponsorship_return.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"], 3.75,
                               places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2304,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["charity_match_return_attentive_cpm"],
            23.251488, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.193536, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               44.642857, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.595238, places=6)

    def test_identities(self):
        t = charity_match_sponsorship_return
        a = t.analyze()
        cpms = [r["charity_match_return_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Si cierra: bajo la referencia (al reves que gala).
        self.assertLess(
            a["chosen"]["charity_match_return_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["charity_match_return_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestCourierStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = courier_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.064266,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.015734,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.124482, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.572617, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.075443,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.139709, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.804790, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.016373, places=6)

    def test_identities(self):
        r = courier_staff_data_rights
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


class TestCatalogWave83Hub(unittest.TestCase):
    def test_integration_wave83_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin52 = [e for e in catalog
                 if e["w"] == 52 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin52), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin52)
        for token in ("CCXXIII", "physicians", "volume",
                      "73", "price", "27", "CCXXIV",
                      "manufacturing", "76,21", "health",
                      "23,79", "CCXXV", "EWW", "7,24",
                      "FLMX", "7,20", "CCXXVI", "REGL",
                      "9,61", "VYM", "10,61"):
            self.assertIn(token, notes)
        spo92 = [e for e in catalog
                 if e["w"] == 92 and e["r"] == "Deporte"]
        self.assertEqual(len(spo92), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo92)
        for token in ("360", "IQR", "5,453", "361",
                      "entry", "surface", "own-age", "WC",
                      "hard", "-5,10", "362", "designated",
                      "weather", "rain", "DiD", "-5,27",
                      "small", "363", "exact", "inning",
                      "outs", "half", "9th", "-0,145"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w83 = [e for e in catalog
               if e["w"] == 83 and e["r"] == "Cruces"]
        self.assertEqual(len(w83), 4)
        for e in w83:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#manos-entrada-rival",
                       "#kelly-al-menos-uno-en-blanco-"
                       "exactamente-una-mitad",
                       "#patrocinio-partido-benefico-vuelta",
                       "#derechos-datos-personal-mensajeria"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>",
                      html)
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-ehoe"', 'id="ehoe-csv"',
                      'id="ehoe-png"',
                      "favorito L", "−5,15 pp",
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
