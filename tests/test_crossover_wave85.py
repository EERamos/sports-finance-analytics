"""Ola 85: manos x ronda (ATP real, sin proxy;
revisado, no existia, sin pivotar), Kelly ningun
equipo en blanco en exactamente una mitad
(simulacion), partido de clausura y datos personal
lavanderia (ilustrativos), catalogo 885, glosario 497,
pulido 82 y copy legacy humanizado. Integracion:
finanzas 54 CCXXXI-CCXXXIV y deporte 94 368-371
reales; finanzas 55 y deporte 95 genericas (sin
inventar)."""
import json
import math
import os
import unittest

from crossover import (closing_match_sponsorship,
                       ensemble_handedness_round,
                       kelly_neither_team_blank_exactly_one_half,
                       laundry_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHandednessRound(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_handedness_round.analyze()
        self.assertEqual(
            a["label"],
            "favorito R, rival R temprana (R128+R64)")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0259,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 1671)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0145,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 2508)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.209373, places=6)
        head = {r["label"]: r for r in a["headline"]}
        ll_m = head["favorito L, rival L media (R32+R16)"]
        self.assertAlmostEqual(ll_m["gap"], -0.1014, places=6)
        self.assertEqual(ll_m["n"], 86)
        self.assertAlmostEqual(ll_m["brier"], 0.236166,
                               places=6)
        self.assertAlmostEqual(
            head["favorito L, rival L temprana (R128+R64)"]
            ["gap"], -0.0528, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_handedness_round.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_handedness_round
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_handedness_round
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
        # Replica: R-R temprana positivo; L-L temprana y
        # media negativo, en ambos periodos.
        for label, sign in (
                ("favorito R, rival R temprana (R128+R64)", 1),
                ("favorito L, rival L temprana (R128+R64)", -1),
                ("favorito L, rival L media (R32+R16)", -1),
                ("favorito R, rival R media (R32+R16)", 1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        # Tarde voltea: R-L tardia y L-R tardia; L-L
        # tardia chica positiva en ambos.
        self.assertGreater(
            by[("favorito R, rival L tardía (QF+SF+F)",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito R, rival L tardía (QF+SF+F)",
                "test 2022-2026")]["gap"], 0.0)
        self.assertLess(
            by[("favorito L, rival R tardía (QF+SF+F)",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[("favorito L, rival R tardía (QF+SF+F)",
                "test 2022-2026")]["gap"], 0.0)
        for index in range(16):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 7)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyNeitherBlankExactlyOneHalf(
        unittest.TestCase):
    def test_headlines(self):
        c = kelly_neither_team_blank_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("ningun_equipo_en_blanco_exactamente_una",
                 0.253163, 0.013793),
                ("exactamente_un_equipo_en_blanco_"
                 "exactamente_una", 0.499996, 0.028294),
                ("al_menos_uno_en_blanco_exactamente_una",
                 0.746837, 0.062612),
                ("ambos_en_blanco_exactamente_una_cada_uno",
                 0.246841, 0.015099)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ningun_equipo_en_blanco_exactamente_una"]
            ["breakeven_odds"], 3.950020, places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_en_blanco_exactamente_una"]
            ["breakeven_odds"], 1.338981, places=6)

    def test_identities(self):
        k = kelly_neither_team_blank_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Ninguno + al menos uno = 1 (complemento);
        # ninguno + exactamente uno + ambos = 1.
        self.assertAlmostEqual(
            p["ningun_equipo_en_blanco_exactamente_una"]
            + p["al_menos_uno_en_blanco_exactamente_una"],
            1.0, places=9)
        self.assertAlmostEqual(
            p["ningun_equipo_en_blanco_exactamente_una"]
            + p["exactamente_un_equipo_en_blanco_"
                "exactamente_una"]
            + p["ambos_en_blanco_exactamente_una_cada_uno"],
            1.0, places=9)
        # Cerrada: ninguno de los dos patrones
        # (independencia supuesta).
        f = 0.45
        def blank_exactly_one(lam):
            q1 = math.exp(-lam * f)
            q2 = math.exp(-lam * (1.0 - f))
            return q1 * (1.0 - q2) + q2 * (1.0 - q1)
        pt, pr = blank_exactly_one(1.55), \
            blank_exactly_one(1.15)
        self.assertAlmostEqual(
            p["ningun_equipo_en_blanco_exactamente_una"],
            (1.0 - pt) * (1.0 - pr), places=9)
        self.assertAlmostEqual(
            p["ambos_en_blanco_exactamente_una_cada_uno"],
            pt * pr, places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestClosingMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = closing_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.846154, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2405,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["closing_match_attentive_cpm"],
            22.211561, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.225108, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               46.200046, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.577501, places=6)

    def test_identities(self):
        t = closing_match_sponsorship
        a = t.analyze()
        cpms = [r["closing_match_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(
            a["chosen"]["closing_match_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["closing_match_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestLaundryStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = laundry_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.046942,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.013058,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.127816, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.536829, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.064825,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.111768, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.804790, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.011960, places=6)

    def test_identities(self):
        r = laundry_staff_data_rights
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


class TestCatalogWave85Hub(unittest.TestCase):
    def test_integration_wave85_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin54 = [e for e in catalog
                 if e["w"] == 54 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin54), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin54)
        for token in ("CCXXXI", "dental", "price", "64,9",
                      "vol", "35,1", "CCXXXII", "commercial",
                      "91,57", "education", "pair",
                      "CCXXXIII", "THD", "3,24", "ASEA",
                      "4,60", "CCXXXIV", "SDOG", "11,53",
                      "VYM", "11,94"):
            self.assertIn(token, notes)
        spo94 = [e for e in catalog
                 if e["w"] == 94 and e["r"] == "Deporte"]
        self.assertEqual(len(spo94), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo94)
        for token in ("368", "entropy", "interval",
                      "variance", "5,364", "369", "entry",
                      "level", "own-age", "WC", "A",
                      "-6,04", "370", "intl", "designated",
                      "week", "DiD", "mid", "-4,27", "371",
                      "exact", "inning", "count", "platoon",
                      "opposite-same", "late", "+0,186",
                      "early"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w85 = [e for e in catalog
               if e["w"] == 85 and e["r"] == "Cruces"]
        self.assertEqual(len(w85), 4)
        for e in w85:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#manos-ronda",
                       "#kelly-ninguno-en-blanco-"
                       "exactamente-una-mitad",
                       "#patrocinio-partido-clausura",
                       "#derechos-datos-personal-lavanderia"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>92</option><option>93</option>"
                      "<option>94</option><option>95</option>",
                      html)
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-ehrd"', 'id="ehrd-csv"',
                      'id="ehrd-png"',
                      "favorito R", "+1,45 pp",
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
