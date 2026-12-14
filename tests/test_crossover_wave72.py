"""Ola 72: nivel x entrada rival (ATP real, sin proxy),
Kelly equipo sin gol en ninguna mitad (simulacion),
partido memorial y datos seguridad (ilustrativos),
catalogo 733, glosario 419, hub visual mayor.
Integracion: finanzas 42 CLXXXIII-CLXXXVI y deporte 81
316-319 reales; finanzas 43 y deporte 82 genericas."""
import json
import os
import unittest

from crossover import (ensemble_level_opponent_entry,
                       kelly_goal_neither_half,
                       memorial_match_sponsorship,
                       security_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestLevelOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_level_opponent_entry.analyze(5)
        self.assertEqual(a["label"],
                         "Masters 1000 (M) rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.0310,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 299)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0629,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 474)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.229660, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["Grand Slam (G) rival directo"]["gap"],
            0.0658, places=6)
        self.assertEqual(
            head["Grand Slam (G) rival directo"]["n"], 1670)
        self.assertAlmostEqual(
            head["ATP 250/500 (A) rival Q"]["gap"], -0.0154,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_level_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_level_opponent_entry.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_level_opponent_entry.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_level_opponent_entry.REAL["bins"])

    def test_identities(self):
        e = ensemble_level_opponent_entry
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
        # Rival Q negativo en test en los tres niveles
        # grandes; vive en Masters y se profundiza.
        for label in ("Grand Slam (G) rival Q",
                      "Masters 1000 (M) rival Q",
                      "ATP 250/500 (A) rival Q"):
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        self.assertLess(
            by[("Masters 1000 (M) rival Q",
                "test 2022-2026")]["gap"],
            by[("Masters 1000 (M) rival Q",
                "validación 2018-2021")]["gap"])
        self.assertGreater(
            by[("Grand Slam (G) rival Q",
                "validación 2018-2021")]["gap"], 0.0)
        # Grand Slam rival directo replica positivo.
        for period in ("validación 2018-2021",
                       "test 2022-2026"):
            self.assertGreater(
                by[("Grand Slam (G) rival directo",
                    period)]["gap"], 0.05)
        # Otros rival Q/WC/LL vacias en ambos periodos.
        for index in (13, 14, 15):
            self.assertEqual(e.analyze(index)["rows"], [])
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 42)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyGoalNeitherHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_goal_neither_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("equipo_sin_gol_ninguna", 0.212248,
                 0.007637),
                ("rival_sin_gol_ninguna", 0.316637,
                 0.012920),
                ("sin_gol_en_ninguna", 0.067206, 0.002428),
                ("equipo_marca_alguna", 0.787752,
                 0.015941)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["equipo_sin_gol_ninguna"]["breakeven_odds"],
            4.711470, places=6)
        self.assertAlmostEqual(
            c["sin_gol_en_ninguna"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_goal_neither_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Producto: equipo y rival en blanco = el 0-0;
        # equipo en blanco + equipo marca = 1.
        self.assertAlmostEqual(
            p["equipo_sin_gol_ninguna"]
            * p["rival_sin_gol_ninguna"],
            p["sin_gol_en_ninguna"], places=9)
        self.assertAlmostEqual(
            p["equipo_sin_gol_ninguna"]
            + p["equipo_marca_alguna"], 1.0, places=9)
        # Invariante a la fraccion de primer tiempo.
        for key in p:
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.55)[key],
                places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestMemorialMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = memorial_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.75, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.1456,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["memorial_attentive_cpm"],
            39.023477, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.057658, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               37.462537, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.811688, places=6)

    def test_identities(self):
        g = memorial_match_sponsorship
        a = g.analyze()
        cpms = [r["memorial_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["memorial_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["memorial_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestSecurityStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = security_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.180247,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.010247,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.103746, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.547027, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.130524,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.310771, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.813367, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.049737, places=6)

    def test_identities(self):
        r = security_staff_data_rights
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
        self.assertGreater(a["pv_share"], a["upfront"])
        self.assertLess(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave72Hub(unittest.TestCase):
    def test_integration_wave72_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin42 = [e for e in catalog
                 if e["w"] == 42 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin42), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin42)
        for token in ("CLXXXIII", "PCE", "recreation",
                      "goods", "47,08", "services", "52,92",
                      "CLXXXIV", "office", "79,24",
                      "lodging", "20,76", "CLXXXV", "PBW",
                      "0,341x", "QCLN", "2,295x", "CLXXXVI",
                      "GSLC", "4,180x", "LRGF", "3,859x"):
            self.assertIn(token, notes)
        spo81 = [e for e in catalog
                 if e["w"] == 81 and e["r"] == "Deporte"]
        self.assertEqual(len(spo81), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo81)
        for token in ("316", "forward", "peak",
                      "[65,80)", "5,256", "317", "season",
                      "opp", "entry", "Q", "+1,81", "+3,01",
                      "318", "international", "morning",
                      "pin", "-6,67", "319", "inning",
                      "outs", "2-0", "+0,059", "early"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w72 = [e for e in catalog
               if e["w"] == 72 and e["r"] == "Cruces"]
        self.assertEqual(len(w72), 4)
        for e in w72:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#nivel-entrada-rival",
                       "#kelly-equipo-sin-gol-ninguna-mitad",
                       "#patrocinio-partido-memorial",
                       "#derechos-datos-seguridad"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>80</option><option>81</option>"
                      "<option>82</option>", html)
        # Hub mayor: tema, contadores, ticker real, hero,
        # catalogo ordenable/tarjetas, OG/favicon, atajos.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-eloe"', 'id="eloe-csv"',
                      'id="eloe-png"', "Masters rival Q",
                      "−6,29 pp"):
            self.assertIn(token, html)
        with open(os.path.join(DOCS, "hub.js"),
                  encoding="utf-8") as f:
            hub = f.read()
        for token in ("prefers-reduced-motion", "hub-theme",
                      "IntersectionObserver", "data-count"):
            self.assertIn(token, hub)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
