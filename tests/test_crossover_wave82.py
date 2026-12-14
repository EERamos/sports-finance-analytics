"""Ola 82: entrada x entrada rival (ATP real, sin
proxy, 4x4 sin agrupar), Kelly ambos en blanco en
exactamente una mitad cada uno (simulacion), partido
amistoso y datos personal flota (ilustrativos),
catalogo 849, glosario 479, pulido 79 y copy legacy
humanizado. Integracion: finanzas 51 CCXIX-CCXXII y
deporte 91 356-359 reales; finanzas 52 y deporte 92
genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (ensemble_entry_opponent_entry,
                       fleet_staff_data_rights,
                       friendly_match_sponsorship,
                       kelly_both_teams_blank_exactly_one_half)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEntryOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_entry_opponent_entry.analyze()
        self.assertEqual(a["label"],
                         "favorito Q, rival directo")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0635,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 167)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0978,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 226)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.238915, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["favorito directo, rival Q"]["gap"],
            -0.0302, places=6)
        self.assertEqual(
            head["favorito directo, rival Q"]["n"], 1365)
        self.assertAlmostEqual(
            head["favorito WC, rival directo"]["gap"],
            -0.0383, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_entry_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_entry_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_entry_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 248),
                ("test 2022-2026", 11287, 366)):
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
        # Favorito Q directo y espejo replican; WC negativo.
        for label, sign in (
                ("favorito Q, rival directo", 1),
                ("favorito directo, rival Q", -1),
                ("favorito WC, rival directo", -1),
                ("favorito directo, rival directo", 1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        # Directo contra LL voltea.
        self.assertGreater(
            by[("favorito directo, rival LL",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito directo, rival LL",
                "test 2022-2026")]["gap"], 0.0)
        for index in range(16):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 4)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyBothBlankExactlyOneHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_both_teams_blank_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("ambos_en_blanco_exactamente_una_cada_uno",
                 0.246841, 0.011478),
                ("en_blanco_misma_mitad_exactamente_una",
                 0.125734, 0.005972),
                ("en_blanco_mitades_opuestas",
                 0.121106, 0.005462),
                ("ambos_en_blanco_ambas_mitades",
                 0.067206, 0.002875)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ambos_en_blanco_exactamente_una_cada_uno"]
            ["breakeven_odds"], 4.051198, places=6)
        self.assertAlmostEqual(
            c["ambos_en_blanco_ambas_mitades"]
            ["breakeven_odds"], 14.879732, places=6)

    def test_identities(self):
        k = kelly_both_teams_blank_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Misma + opuestas = cada uno exactamente una.
        self.assertAlmostEqual(
            p["ambos_en_blanco_exactamente_una_cada_uno"],
            p["en_blanco_misma_mitad_exactamente_una"]
            + p["en_blanco_mitades_opuestas"], places=9)
        # Cerrada: producto de cada equipo en blanco
        # exactamente una mitad (independencia supuesta).
        f = 0.45
        def blank_exactly_one(lam):
            q1 = math.exp(-lam * f)
            q2 = math.exp(-lam * (1.0 - f))
            return q1 * (1.0 - q2) + q2 * (1.0 - q1)
        self.assertAlmostEqual(
            p["ambos_en_blanco_exactamente_una_cada_uno"],
            blank_exactly_one(1.55)
            * blank_exactly_one(1.15), places=9)
        self.assertAlmostEqual(
            p["ambos_en_blanco_ambas_mitades"],
            math.exp(-(1.55 + 1.15)), places=9)
        # Misma mitad cerrada.
        qt1, qt2 = math.exp(-1.55 * f), math.exp(-1.55 * (1 - f))
        qr1, qr2 = math.exp(-1.15 * f), math.exp(-1.15 * (1 - f))
        self.assertAlmostEqual(
            p["en_blanco_misma_mitad_exactamente_una"],
            qt1 * qr1 * (1 - qt2) * (1 - qr2)
            + qt2 * qr2 * (1 - qt1) * (1 - qr1), places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestFriendlyMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = friendly_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"], 4.0,
                               places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2108,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["friendly_match_attentive_cpm"],
            27.904900, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.107508, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               33.485880, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.692042, places=6)

    def test_identities(self):
        t = friendly_match_sponsorship
        a = t.analyze()
        cpms = [r["friendly_match_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # No cierra: sobre la referencia (al reves que liga).
        self.assertGreater(
            a["chosen"]["friendly_match_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["friendly_match_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestFleetStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = fleet_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.076002,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.013998,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.118418, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.568407, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.082335,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.158337, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.804790, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.019363, places=6)

    def test_identities(self):
        r = fleet_staff_data_rights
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


class TestCatalogWave82Hub(unittest.TestCase):
    def test_integration_wave82_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin51 = [e for e in catalog
                 if e["w"] == 51 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin51), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin51)
        for token in ("CCXIX", "hospitals", "price", "52,3",
                      "volume", "47,7", "CCXX",
                      "manufacturing", "87,18", "lodging",
                      "12,82", "CCXXI", "FLTW", "17,32",
                      "EWT", "16,77", "CCXXII", "RDVY",
                      "13,31", "VYM", "11,28"):
            self.assertIn(token, notes)
        spo91 = [e for e in catalog
                 if e["w"] == 91 and e["r"] == "Deporte"]
        self.assertEqual(len(spo91), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo91)
        for token in ("356", "min", "length", "5,106",
                      "5,525", "357", "entry", "surface",
                      "own-height", "Q", "hard", "-2,16",
                      "-4,14", "358", "intl", "temp",
                      "missing", "56,9", "359", "triple",
                      "inning", "bases", "count", "+0,588"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w82 = [e for e in catalog
               if e["w"] == 82 and e["r"] == "Cruces"]
        self.assertEqual(len(w82), 4)
        for e in w82:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#entrada-entrada-rival",
                       "#kelly-ambos-en-blanco-exactamente-una-mitad",
                       "#patrocinio-partido-amistoso",
                       "#derechos-datos-personal-flota"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-eeoe"', 'id="eeoe-csv"',
                      'id="eeoe-png"',
                      "favorito Q", "+9,78 pp",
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
