"""Ola 76: mes x entrada rival (ATP real, mes de inicio
declarado), Kelly exactamente un equipo sin gol en una
mitad (simulacion), final de copa y datos personal
merchandising (ilustrativos), catalogo 781, glosario 443,
pulido 73 y copy legacy humanizado. Integracion:
finanzas 46 CLXXXXIX-CCII y deporte 85 332-335
reales; finanzas 47 y deporte 86 genericas."""
import json
import math
import os
import unittest

from crossover import (cup_final_sponsorship,
                       ensemble_month_opponent_entry,
                       kelly_at_least_one_team_blank_half,
                       kelly_exactly_one_team_blank_half,
                       kelly_neither_score_half,
                       merchandise_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestMonthOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_month_opponent_entry.analyze(1)
        self.assertEqual(a["label"], "ene rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0008,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 78)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0761,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 170)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.232149, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["ago rival Q"]["gap"],
                               -0.0758, places=6)
        self.assertEqual(head["ago rival Q"]["n"], 130)
        self.assertAlmostEqual(head["sep rival Q"]["gap"],
                               -0.0622, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_month_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("mes de inicio", exported["proxy"])
        e = ensemble_month_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_month_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 48)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Rival Q negativo en 10 de 12 meses de test.
        q_test = [r for r in e.REAL["signed"]
                  if r["entry"] == "Q"
                  and r["period"].startswith("test")]
        self.assertEqual(
            sum(1 for r in q_test if r["gap"] < 0.0), 10)
        # Ene y ago voltean desde validacion.
        for label in ("ene rival Q", "ago rival Q"):
            self.assertGreater(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Sep y mar replican negativos.
        for label in ("sep rival Q", "mar rival Q"):
            self.assertLess(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Ninguna celda vacia; la mas chica n=2.
        for index in range(48):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(48)


class TestKellyExactlyOneBlankHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_exactly_one_team_blank_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("exactamente_uno_primera_mitad", 0.500417, 0.020049),
                ("exactamente_uno_segunda_mitad", 0.504605, 0.018924),
                ("exactamente_uno_alguna_mitad", 0.752509, 0.065034),
                ("exactamente_uno_cada_mitad", 0.252513, 0.007435)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["exactamente_uno_primera_mitad"]["breakeven_odds"],
            1.998333, places=6)
        self.assertAlmostEqual(
            c["exactamente_uno_cada_mitad"]["breakeven_odds"],
            3.960193, places=6)

    def test_identities(self):
        k = kelly_exactly_one_team_blank_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: alguna = primera + segunda - cada.
        self.assertAlmostEqual(
            p["exactamente_uno_alguna_mitad"],
            p["exactamente_uno_primera_mitad"]
            + p["exactamente_uno_segunda_mitad"]
            - p["exactamente_uno_cada_mitad"], places=9)
        # Producto: cada = primera x segunda.
        self.assertAlmostEqual(
            p["exactamente_uno_cada_mitad"],
            p["exactamente_uno_primera_mitad"]
            * p["exactamente_uno_segunda_mitad"], places=9)
        # Cerrada XOR y al-menos-uno menos ninguno.
        f = 0.45
        self.assertAlmostEqual(
            p["exactamente_uno_primera_mitad"],
            math.exp(-1.55 * f) * (1 - math.exp(-1.15 * f))
            + (1 - math.exp(-1.55 * f))
            * math.exp(-1.15 * f), places=9)
        at_least = kelly_at_least_one_team_blank_half \
            .probabilities()["al_menos_uno_primera_mitad"]
        neither = kelly_neither_score_half \
            .probabilities()["ninguno_primera_mitad"]
        self.assertAlmostEqual(
            p["exactamente_uno_primera_mitad"],
            at_least - neither, places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["exactamente_uno_primera_mitad"],
            p["exactamente_uno_segunda_mitad"], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestCupFinalSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = cup_final_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               6.5625, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.3264,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["cup_final_attentive_cpm"],
            24.821850, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.423014, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               63.543936, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.675154, places=6)

    def test_identities(self):
        t = cup_final_sponsorship
        a = t.analyze()
        cpms = [r["cup_final_attentive_cpm"] for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["cup_final_attentive_cpm"],
                        t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["cup_final_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestMerchandiseStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = merchandise_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.196107,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.006107, places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.096886, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.591003, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.125380,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.321487, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.813367, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.054114, places=6)

    def test_identities(self):
        r = merchandise_staff_data_rights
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


class TestCatalogWave76Hub(unittest.TestCase):
    def test_integration_wave76_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin46 = [e for e in catalog
                 if e["w"] == 46 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin46), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin46)
        for token in ("CLXXXXIX", "social", "20,33", "max",
                      "CC", "office", "64,24", "health",
                      "35,76", "CCI", "EWJ", "2,324x",
                      "DXJ", "5,825x", "CCII", "HDV",
                      "5,186x", "VYM", "5,799x"):
            self.assertIn(token, notes)
        spo85 = [e for e in catalog
                 if e["w"] == 85 and e["r"] == "Deporte"]
        self.assertEqual(len(spo85), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo85)
        for token in ("332", "short", "share", "5,345",
                      "4,502", "333", "entry", "hand",
                      "surface", "WC", "lefty", "-5,14",
                      "hard", "334", "intl", "phase",
                      "early", "-2,68", "335", "exact",
                      "inning", "count", "+0,191", "1st"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w76 = [e for e in catalog
               if e["w"] == 76 and e["r"] == "Cruces"]
        self.assertEqual(len(w76), 4)
        for e in w76:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#mes-entrada-rival",
                       "#kelly-exactamente-uno-sin-gol-mitad",
                       "#patrocinio-final-copa",
                       "#derechos-datos-personal-merchandising"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        # Hub + pulido 73: hero mes x rival Q con valores
        # extremos, contadores 781/86/443.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-emoe"', 'id="emoe-csv"',
                      'id="emoe-png"', "favorito sembrado, rival sin semilla",
                      "−6,40 pp", "mes de inicio",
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
