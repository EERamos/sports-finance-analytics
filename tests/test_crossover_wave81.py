"""Ola 81: brecha de siembra x entrada rival (ATP real,
sin proxy), Kelly ninguno marca en exactamente una
mitad (simulacion), partido de liga y datos personal
conduccion (ilustrativos), catalogo 837, glosario 473,
pulido 78 y copy legacy humanizado. Integracion:
finanzas 50 CCXV-CCXVIII y deporte 90 352-355 reales;
finanzas 51 y deporte 91 genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (driving_staff_data_rights,
                       ensemble_seed_gap_opponent_entry,
                       kelly_neither_score_half,
                       kelly_neither_team_scores_exactly_one_half,
                       league_match_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSeedGapOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_seed_gap_opponent_entry.analyze(0)
        self.assertEqual(
            a["label"],
            "favorito sembrado, rival sin semilla rival directo")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0155,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 2728)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0229,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 3622)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.193690, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["favorito sembrado, rival sin semilla rival Q"]
            ["gap"], -0.0251, places=6)
        self.assertEqual(
            head["favorito sembrado, rival sin semilla rival Q"]
            ["n"], 758)
        self.assertAlmostEqual(
            head["ninguno sembrado rival Q"]["gap"], -0.0349,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_seed_gap_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_seed_gap_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_seed_gap_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            # 11 celdas con partidos de 20 por periodo.
            self.assertEqual(len(rows), 11)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
            # Rival sembrado siempre directo.
            for r in rows:
                if r["seed_cat"] in ("ambos_mejor",
                                     "sin_sembrado",
                                     "ambos_peor"):
                    self.assertEqual(r["entry"], "directo")
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Sembrado directo positivo y Q negativo replican.
        for label, sign in (
                ("favorito sembrado, rival sin semilla "
                 "rival directo", 1),
                ("favorito sembrado, rival sin semilla "
                 "rival Q", -1),
                ("favorito sembrado, rival sin semilla "
                 "rival WC", 1),
                ("favorito sembrado, rival sin semilla "
                 "rival LL", 1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        # Ninguno LL y sin-semilla contra sembrado voltean.
        for label in ("ninguno sembrado rival LL",
                      "favorito sin semilla, rival sembrado "
                      "rival directo"):
            self.assertGreater(
                by[(label, "validación 2018-2021")]["gap"],
                0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        for index in range(11):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 108)
        with self.assertRaises(ValueError):
            e.analyze(11)


class TestKellyNeitherExactlyOneHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_neither_team_scores_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("ninguno_exactamente_primera_mitad",
                 0.229505, 0.012464),
                ("ninguno_exactamente_segunda_mitad",
                 0.159297, 0.009171),
                ("ninguno_exactamente_una_mitad",
                 0.388801, 0.029273),
                ("ninguno_ambas_mitades",
                 0.067206, 0.002875)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ninguno_exactamente_una_mitad"]
            ["breakeven_odds"], 2.572008, places=6)
        self.assertAlmostEqual(
            c["ninguno_ambas_mitades"]
            ["breakeven_odds"], 14.879732, places=6)

    def test_identities(self):
        k = kelly_neither_team_scores_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        self.assertAlmostEqual(
            p["ninguno_exactamente_una_mitad"],
            p["ninguno_exactamente_primera_mitad"]
            + p["ninguno_exactamente_segunda_mitad"],
            places=9)
        # Exactamente una + ambas = ninguno en una mitad
        # (ola 74).
        neither = kelly_neither_score_half.probabilities()
        self.assertAlmostEqual(
            p["ninguno_exactamente_una_mitad"]
            + p["ninguno_ambas_mitades"],
            neither["ninguno_cualquiera_mitad"], places=9)
        self.assertAlmostEqual(
            p["ninguno_ambas_mitades"],
            neither["ninguno_cada_mitad"], places=9)
        # Cerrada: q1(1-q2)+q2(1-q1), q = mitad sin gol.
        f = 0.45
        q1 = math.exp(-(1.55 + 1.15) * f)
        q2 = math.exp(-(1.55 + 1.15) * (1.0 - f))
        self.assertAlmostEqual(
            p["ninguno_exactamente_una_mitad"],
            q1 * (1.0 - q2) + q2 * (1.0 - q1), places=9)
        self.assertAlmostEqual(
            p["ninguno_ambas_mitades"], q1 * q2, places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["ninguno_exactamente_primera_mitad"],
            p["ninguno_exactamente_segunda_mitad"],
            places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestLeagueMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = league_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.090909, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2508,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["league_match_attentive_cpm"],
            22.042486, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.204151, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               38.794776, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.581922, places=6)

    def test_identities(self):
        t = league_match_sponsorship
        a = t.analyze()
        cpms = [r["league_match_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(
            a["chosen"]["league_match_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["league_match_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestDrivingStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = driving_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.092022,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.007978,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.108670, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.565083, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.084943,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.176965, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.804790, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.023445, places=6)

    def test_identities(self):
        r = driving_staff_data_rights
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
        # No cierra: PV bajo la licencia.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave81Hub(unittest.TestCase):
    def test_integration_wave81_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin50 = [e for e in catalog
                 if e["w"] == 50 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin50), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin50)
        for token in ("CCXV", "medical", "85,4",
                      "workers", "12,89", "CCXVI",
                      "power", "53,84", "manufacturing",
                      "46,16", "CCXVII", "EWC", "2,405x",
                      "FLCA", "2,549x", "CCXVIII", "FVD",
                      "5,133x", "VYM", "5,799x"):
            self.assertIn(token, notes)
        spo90 = [e for e in catalog
                 if e["w"] == 90 and e["r"] == "Deporte"]
        self.assertEqual(len(spo90), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo90)
        for token in ("352", "max", "length", "4,545",
                      "5,467", "353", "entry", "surface",
                      "opp-height", "Q", "hard", "-3,94",
                      "354", "intl", "wind", "missing",
                      "56,9", "355", "triple", "inning",
                      "count", "score", "interaction",
                      "-0,158"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w81 = [e for e in catalog
               if e["w"] == 81 and e["r"] == "Cruces"]
        self.assertEqual(len(w81), 4)
        for e in w81:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#siembra-entrada-rival",
                       "#kelly-ninguno-marca-exactamente-una-mitad",
                       "#patrocinio-partido-liga",
                       "#derechos-datos-personal-conduccion"):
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
                      'id="chart-esgeo"', 'id="esgeo-csv"',
                      'id="esgeo-png"',
                      "favorito sembrado, rival sin semilla",
                      "+2,29 pp", "siembra",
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
