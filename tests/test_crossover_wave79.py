"""Ola 79: brecha de altura x entrada rival (ATP real,
sin proxy), Kelly exactamente un equipo marca en una
mitad (simulacion, mismo evento declarado), cuartos de
final y datos personal logistica (ilustrativos),
catalogo 813, glosario 461, pulido 76 y copy legacy
humanizado. Integracion: finanzas 48 CCVII-CCX y
deporte 88 344-347 reales; finanzas 49 y deporte 89
genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (ensemble_height_gap_opponent_entry,
                       kelly_exactly_one_team_blank_half,
                       kelly_exactly_one_team_scores_half,
                       logistics_staff_data_rights,
                       quarterfinal_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHeightGapOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_height_gap_opponent_entry.analyze(0)
        self.assertEqual(
            a["label"],
            "favorito 7+ cm más alto rival directo")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0433,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 1889)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0306,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 2576)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.203339, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["favorito 7+ cm más alto rival WC"]["gap"],
            -0.0373, places=6)
        self.assertEqual(
            head["favorito 7+ cm más alto rival WC"]["n"],
            221)
        self.assertAlmostEqual(
            head["favorito 7+ cm más bajo rival Q"]["gap"],
            -0.0621, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_height_gap_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19695)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_height_gap_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_height_gap_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8442, 175),
                ("test 2022-2026", 11253, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 12)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Alto solo positivo contra directo en test.
        alto_test = [r for r in e.REAL["signed"]
                     if r["height_cat"] == "alto7"
                     and r["period"].startswith("test")]
        self.assertEqual(len(alto_test), 4)
        self.assertEqual(
            [r["entry"] for r in alto_test if r["gap"] > 0],
            ["directo"])
        # Contra rival Q, las 3 alturas negativas en test.
        q_test = [r for r in e.REAL["signed"]
                  if r["entry"] == "Q"
                  and r["period"].startswith("test")]
        self.assertEqual(len(q_test), 3)
        self.assertTrue(all(r["gap"] < 0.0 for r in q_test))
        # Alto directo replica positivo; bajo Q replica
        # negativo; alto WC/LL voltean.
        for label, sign in (
                ("favorito 7+ cm más alto rival directo", 1),
                ("favorito 7+ cm más bajo rival Q", -1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        for label in ("favorito 7+ cm más alto rival WC",
                      "favorito 7+ cm más alto rival LL"):
            self.assertGreater(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Ninguna celda vacia; la mas chica n=43.
        for index in range(12):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 43)
        with self.assertRaises(ValueError):
            e.analyze(12)


class TestKellyExactlyOneScoresHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_exactly_one_team_scores_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("exactamente_uno_marca_primera_mitad",
                 0.500417, 0.029112),
                ("exactamente_uno_marca_segunda_mitad",
                 0.504605, 0.009210),
                ("exactamente_uno_marca_alguna_mitad",
                 0.752509, 0.101217),
                ("exactamente_uno_marca_cada_mitad",
                 0.252513, 0.011388)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["exactamente_uno_marca_primera_mitad"]
            ["breakeven_odds"], 1.998333, places=6)
        self.assertAlmostEqual(
            c["exactamente_uno_marca_cada_mitad"]
            ["breakeven_odds"], 3.960193, places=6)

    def test_identities(self):
        k = kelly_exactly_one_team_scores_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: alguna = primera + segunda - cada.
        self.assertAlmostEqual(
            p["exactamente_uno_marca_alguna_mitad"],
            p["exactamente_uno_marca_primera_mitad"]
            + p["exactamente_uno_marca_segunda_mitad"]
            - p["exactamente_uno_marca_cada_mitad"], places=9)
        # Producto: cada = primera x segunda.
        self.assertAlmostEqual(
            p["exactamente_uno_marca_cada_mitad"],
            p["exactamente_uno_marca_primera_mitad"]
            * p["exactamente_uno_marca_segunda_mitad"],
            places=9)
        # Mismo evento que exactamente uno sin gol (ola 76).
        blank = kelly_exactly_one_team_blank_half \
            .probabilities()
        self.assertAlmostEqual(
            p["exactamente_uno_marca_primera_mitad"],
            blank["exactamente_uno_primera_mitad"], places=9)
        # Cerrada simetrica de la primera mitad.
        f = 0.45
        closed = (1.0 - math.exp(-1.55 * f)) \
            * math.exp(-1.15 * f) \
            + math.exp(-1.55 * f) \
            * (1.0 - math.exp(-1.15 * f))
        self.assertAlmostEqual(
            p["exactamente_uno_marca_primera_mitad"], closed,
            places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["exactamente_uno_marca_primera_mitad"],
            p["exactamente_uno_marca_segunda_mitad"],
            places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestQuarterfinalSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = quarterfinal_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               6.315789, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.3124,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["quarterfinal_attentive_cpm"],
            25.591134, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.234456, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               38.898523, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.726788, places=6)

    def test_identities(self):
        t = quarterfinal_sponsorship
        a = t.analyze()
        cpms = [r["quarterfinal_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Esta no cierra: CPM sobre la referencia.
        self.assertGreater(
            a["chosen"]["quarterfinal_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["quarterfinal_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestLogisticsStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = logistics_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.141260,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.001260, places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.099108, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.574828, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.102291,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.243551, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.813367, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.038979, places=6)

    def test_identities(self):
        r = logistics_staff_data_rights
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
        # Apenas cierra: PV sobre la licencia.
        self.assertGreater(a["pv_share"], a["upfront"])
        self.assertLess(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave79Hub(unittest.TestCase):
    def test_integration_wave79_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin48 = [e for e in catalog
                 if e["w"] == 48 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin48), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin48)
        for token in ("CCVII", "telecom", "58,62",
                      "internet", "36,45", "CCVIII",
                      "commercial", "58,15", "manufacturing",
                      "41,85", "CCIX", "EWU", "1,880x",
                      "FLGB", "1,965x", "CCX", "DIV",
                      "1,788x", "VYM", "4,405x"):
            self.assertIn(token, notes)
        spo88 = [e for e in catalog
                 if e["w"] == 88 and e["r"] == "Deporte"]
        self.assertEqual(len(spo88), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo88)
        for token in ("344", "mean", "length", "4,363",
                      "5,612", "345", "entry", "surface",
                      "own-hand", "Q", "lefty", "-1,57",
                      "hard", "346", "intl", "grass",
                      "-1,66", "347", "triple", "inning",
                      "bases", "score", "+0,316"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w79 = [e for e in catalog
               if e["w"] == 79 and e["r"] == "Cruces"]
        self.assertEqual(len(w79), 4)
        for e in w79:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#altura-entrada-rival",
                       "#kelly-exactamente-uno-marca-mitad",
                       "#patrocinio-cuartos-final",
                       "#derechos-datos-personal-logistica"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        # Hub + pulido 76: hero alto por entrada con
        # valores por barra, contadores 825/90/467.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-ehgeo"', 'id="ehgeo-csv"',
                      'id="ehgeo-png"', "favorito sembrado, rival sin semilla",
                      "+3,06 pp", "altura",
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
