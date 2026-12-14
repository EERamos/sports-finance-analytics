"""Ola 75: indoor proxy x entrada rival (ATP real, proxy
declarado), Kelly al menos un equipo sin gol en una
mitad (simulacion), partido derbi y datos personal
ticketing (ilustrativos), catalogo 769, glosario 437,
pulido 72 y copy legacy humanizado. Integracion:
finanzas 45 CLXXXXV-CLXXXXVIII y deporte 84 328-331
reales; finanzas 46 y deporte 85 genericas."""
import json
import math
import os
import unittest

from crossover import (derby_match_sponsorship,
                       ensemble_indoor_proxy_opponent_entry,
                       kelly_at_least_one_team_blank_half,
                       ticketing_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestIndoorProxyOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_indoor_proxy_opponent_entry.analyze(5)
        self.assertEqual(
            a["label"],
            "resto (proxy outdoor/no clasificado) rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.0175,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 935)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0365,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 1331)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.222270, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["indoor proxy (nombre) rival Q"]["gap"],
            0.0129, places=6)
        self.assertEqual(
            head["indoor proxy (nombre) rival Q"]["n"], 198)
        self.assertAlmostEqual(
            head["indoor proxy (nombre) rival directo"]["gap"],
            0.0227, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_indoor_proxy_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("proxy", exported["proxy"])
        self.assertIn("INDOOR_NAMES", exported["proxy"])
        e = ensemble_indoor_proxy_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_indoor_proxy_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        resto_q = "resto (proxy outdoor/no clasificado) rival Q"
        indoor_q = "indoor proxy (nombre) rival Q"
        # Resto rival Q negativo en ambos periodos y crece.
        self.assertLess(
            by[(resto_q, "test 2022-2026")]["gap"],
            by[(resto_q, "validación 2018-2021")]["gap"])
        self.assertLess(
            by[(resto_q, "validación 2018-2021")]["gap"], 0.0)
        # Indoor proxy rival Q voltea de negativo a positivo.
        self.assertLess(
            by[(indoor_q, "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[(indoor_q, "test 2022-2026")]["gap"], 0.0)
        # Rival directo positivo en ambos lados y periodos.
        for label in ("indoor proxy (nombre) rival directo",
                      "resto (proxy outdoor/no clasificado) "
                      "rival directo"):
            for period in ("validación 2018-2021",
                           "test 2022-2026"):
                self.assertGreater(
                    by[(label, period)]["gap"], 0.0)
        # Ninguna celda vacia; la mas chica n=56.
        for index in range(8):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 56)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyAtLeastOneBlankHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_at_least_one_team_blank_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("al_menos_uno_primera_mitad", 0.797127, 0.045746),
                ("al_menos_uno_segunda_mitad", 0.731107, 0.041639),
                ("al_menos_uno_alguna_mitad", 0.945449, 0.166148),
                ("al_menos_uno_cada_mitad", 0.582785, 0.033819)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_primera_mitad"]["breakeven_odds"],
            1.254505, places=6)
        self.assertAlmostEqual(
            c["al_menos_uno_cada_mitad"]["breakeven_odds"],
            1.715897, places=6)

    def test_identities(self):
        k = kelly_at_least_one_team_blank_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: alguna = primera + segunda - cada.
        self.assertAlmostEqual(
            p["al_menos_uno_alguna_mitad"],
            p["al_menos_uno_primera_mitad"]
            + p["al_menos_uno_segunda_mitad"]
            - p["al_menos_uno_cada_mitad"], places=9)
        # Producto: cada = primera x segunda.
        self.assertAlmostEqual(
            p["al_menos_uno_cada_mitad"],
            p["al_menos_uno_primera_mitad"]
            * p["al_menos_uno_segunda_mitad"], places=9)
        # Cerrada: primera = exp(-1,55f)+exp(-1,15f)
        # - exp(-2,70f); complemento de ambos marcan.
        f = 0.45
        self.assertAlmostEqual(
            p["al_menos_uno_primera_mitad"],
            math.exp(-1.55 * f) + math.exp(-1.15 * f)
            - math.exp(-2.70 * f), places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["al_menos_uno_primera_mitad"],
            p["al_menos_uno_segunda_mitad"], places=9)
        self.assertAlmostEqual(
            q["al_menos_uno_cada_mitad"],
            p["al_menos_uno_cada_mitad"], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestDerbyMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = derby_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               5.833333, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2604,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["derby_attentive_cpm"],
            30.272208, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.231235, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               58.122639, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.750751, places=6)

    def test_identities(self):
        t = derby_match_sponsorship
        a = t.analyze()
        cpms = [r["derby_attentive_cpm"] for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(a["chosen"]["derby_attentive_cpm"],
                           t.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["derby_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestTicketingStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = ticketing_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.208051,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.001949, places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.100937, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.585432, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.150658,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.358709, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.817528, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.059691, places=6)

    def test_identities(self):
        r = ticketing_staff_data_rights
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
        # Casi cierra: PV apenas bajo la licencia.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave75Hub(unittest.TestCase):
    def test_integration_wave75_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin45 = [e for e in catalog
                 if e["w"] == 45 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin45), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin45)
        for token in ("CLXXXXV", "nonprofit", "2,93", "PCE",
                      "CLXXXXVI", "health", "67,99", "lodging",
                      "32,01", "CLXXXXVII", "INDA", "2,367x",
                      "INDY", "2,45x", "CLXXXXVIII", "VIG",
                      "6,88x", "VYM", "5,799x"):
            self.assertIn(token, notes)
        spo84 = [e for e in catalog
                 if e["w"] == 84 and e["r"] == "Deporte"]
        self.assertEqual(len(spo84), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo84)
        for token in ("328", "long", "share", "4,752",
                      "5,588", "329", "hand", "opp", "entry",
                      "WC", "+3,01", "+3,59", "330", "intl",
                      "designated", "DiD", "-1,73", "331",
                      "exact", "inning", "score", "+0,433",
                      "8th"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w75 = [e for e in catalog
               if e["w"] == 75 and e["r"] == "Cruces"]
        self.assertEqual(len(w75), 4)
        for e in w75:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#indoor-entrada-rival",
                       "#kelly-al-menos-uno-sin-gol-mitad",
                       "#patrocinio-partido-derbi",
                       "#derechos-datos-personal-ticketing"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        # Hub + pulido 72: hero indoor proxy x rival con
        # valores extremos, contadores 769/85/437.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-eipoe"', 'id="eipoe-csv"',
                      'id="eipoe-png"', "resto rival Q",
                      "−3,65 pp", "proxy declarado",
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
