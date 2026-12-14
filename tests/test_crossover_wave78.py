"""Ola 78: brecha de edad x entrada rival (ATP real, sin
proxy), Kelly al menos un equipo marca en una mitad
(simulacion, complemento declarado), semifinal y datos
personal almacen (ilustrativos), catalogo 801, glosario
455, pulido 75 y copy legacy humanizado. Integracion:
deporte 87 340-343 reales; finanzas 48 y deporte 88
genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (ensemble_age_gap_opponent_entry,
                       kelly_at_least_one_team_scores_half,
                       kelly_both_teams_blank_half,
                       semifinal_sponsorship,
                       warehouse_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestAgeGapOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_age_gap_opponent_entry.analyze(9)
        self.assertEqual(a["label"],
                         "favorito 4+ más viejo rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.0316,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 334)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.064,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 370)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.231948, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["favorito 4+ más viejo rival WC"]["gap"],
            -0.0697, places=6)
        self.assertEqual(
            head["favorito 4+ más viejo rival WC"]["n"], 182)
        self.assertAlmostEqual(
            head["favorito 4+ más joven rival directo"]["gap"],
            0.0538, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_age_gap_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_age_gap_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_age_gap_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 12)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Veterano negativo contra las 4 entradas en test;
        # joven positivo contra las 4.
        viejo_test = [r for r in e.REAL["signed"]
                      if r["age_cat"] == "viejo4"
                      and r["period"].startswith("test")]
        self.assertEqual(len(viejo_test), 4)
        self.assertTrue(all(r["gap"] < 0.0
                            for r in viejo_test))
        joven_test = [r for r in e.REAL["signed"]
                      if r["age_cat"] == "joven4"
                      and r["period"].startswith("test")]
        self.assertEqual(len(joven_test), 4)
        self.assertTrue(all(r["gap"] > 0.0
                            for r in joven_test))
        # Viejo rival Q y directo replican negativos;
        # WC y LL voltean desde positivo chico.
        for label in ("favorito 4+ más viejo rival Q",
                      "favorito 4+ más viejo rival directo"):
            self.assertLess(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        for label in ("favorito 4+ más viejo rival WC",
                      "favorito 4+ más viejo rival LL"):
            self.assertGreater(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Ninguna celda vacia; la mas chica n=66.
        for index in range(12):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 66)
        with self.assertRaises(ValueError):
            e.analyze(12)


class TestKellyAtLeastOneScoresHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_at_least_one_team_scores_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("al_menos_uno_marca_primera_mitad",
                 0.703290, 0.013267),
                ("al_menos_uno_marca_segunda_mitad",
                 0.773498, 0.018490),
                ("al_menos_uno_marca_alguna_mitad",
                 0.932794, 0.036721),
                ("al_menos_uno_marca_cada_mitad",
                 0.543993, 0.013753)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_marca_primera_mitad"]
            ["breakeven_odds"], 1.421889, places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_marca_cada_mitad"]
            ["breakeven_odds"], 1.838258, places=6)

    def test_identities(self):
        k = kelly_at_least_one_team_scores_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: alguna = primera + segunda - cada.
        self.assertAlmostEqual(
            p["al_menos_uno_marca_alguna_mitad"],
            p["al_menos_uno_marca_primera_mitad"]
            + p["al_menos_uno_marca_segunda_mitad"]
            - p["al_menos_uno_marca_cada_mitad"], places=9)
        # Producto: cada = primera x segunda.
        self.assertAlmostEqual(
            p["al_menos_uno_marca_cada_mitad"],
            p["al_menos_uno_marca_primera_mitad"]
            * p["al_menos_uno_marca_segunda_mitad"], places=9)
        # Cerrada 1-exp(-lambda total x fraccion) y
        # complemento exacto de ambos sin gol (ola 77).
        self.assertAlmostEqual(
            p["al_menos_uno_marca_primera_mitad"],
            1.0 - math.exp(-2.70 * 0.45), places=9)
        blank = kelly_both_teams_blank_half \
            .probabilities()["ambos_sin_gol_primera_mitad"]
        self.assertAlmostEqual(
            p["al_menos_uno_marca_primera_mitad"] + blank,
            1.0, places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["al_menos_uno_marca_primera_mitad"],
            p["al_menos_uno_marca_segunda_mitad"], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestSemifinalSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = semifinal_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               6.363636, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.3358,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["semifinal_attentive_cpm"],
            23.688343, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.295504, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               41.691483, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.691700, places=6)

    def test_identities(self):
        t = semifinal_sponsorship
        a = t.analyze()
        cpms = [r["semifinal_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Esta si cierra: CPM bajo la referencia.
        self.assertLess(
            a["chosen"]["semifinal_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["semifinal_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestWarehouseStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = warehouse_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.149443,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.000557,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.100373, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.592200, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.103850,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.253293, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.813367, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.041237, places=6)

    def test_identities(self):
        r = warehouse_staff_data_rights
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
        # Apenas no cierra: PV bajo la licencia.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave78Hub(unittest.TestCase):
    def test_integration_wave78_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo87 = [e for e in catalog
                 if e["w"] == 87 and e["r"] == "Deporte"]
        self.assertEqual(len(spo87), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo87)
        for token in ("340", "variance", "4,924", "5,448",
                      "341", "entry", "surface", "opp",
                      "clay", "+4,79", "342", "intl",
                      "roof", "outdoors", "-3,41", "343",
                      "triple", "inning", "score", "outs",
                      "+0,336"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w78 = [e for e in catalog
               if e["w"] == 78 and e["r"] == "Cruces"]
        self.assertEqual(len(w78), 4)
        for e in w78:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#edad-entrada-rival",
                       "#kelly-al-menos-uno-marca-mitad",
                       "#patrocinio-semifinal",
                       "#derechos-datos-personal-almacen"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        # Hub + pulido 75: hero veterano por entrada con
        # valores por barra, contadores 801/88/455.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-eageo"', 'id="eageo-csv"',
                      'id="eageo-png"', "favorito sembrado, rival sin semilla",
                      "−6,40 pp", "edad",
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
