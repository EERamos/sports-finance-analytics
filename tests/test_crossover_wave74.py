"""Ola 74: cuadro x entrada rival (ATP real, sin proxy),
Kelly ningun equipo marca en una mitad (simulacion),
partido tributo y datos hospitality (ilustrativos),
catalogo 757, glosario 431, pulido 71 y copy legacy
humanizado. Integracion: finanzas 44 CLXXXXI-CLXXXXIV
y deporte 83 324-327 reales; finanzas 45 y deporte 84
genericas."""
import json
import math
import os
import unittest

from crossover import (ensemble_draw_opponent_entry,
                       hospitality_staff_data_rights,
                       kelly_neither_score_half,
                       tribute_match_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestDrawOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_draw_opponent_entry.analyze(1)
        self.assertEqual(a["label"],
                         "grande (96+128) rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0135,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 274)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0724,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 523)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.221549, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["chico (28+32) rival Q"]["gap"],
            -0.0135, places=6)
        self.assertEqual(
            head["chico (28+32) rival Q"]["n"], 812)
        self.assertAlmostEqual(
            head["mediano (48-64) rival Q"]["gap"], 0.0147,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_draw_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_draw_opponent_entry.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_draw_opponent_entry.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_draw_opponent_entry.REAL["bins"])

    def test_identities(self):
        e = ensemble_draw_opponent_entry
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
        # Grande rival Q voltea de positivo a muy negativo.
        self.assertGreater(
            by[("grande (96+128) rival Q",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("grande (96+128) rival Q",
                "test 2022-2026")]["gap"], -0.05)
        # Chico rival Q negativo en ambos periodos.
        for period in ("validación 2018-2021",
                       "test 2022-2026"):
            self.assertLess(
                by[("chico (28+32) rival Q", period)]["gap"],
                0.0)
        # Mediano rival Q voltea al reves.
        self.assertLess(
            by[("mediano (48-64) rival Q",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[("mediano (48-64) rival Q",
                "test 2022-2026")]["gap"], 0.0)
        # Rival directo positivo en test en los tres
        # tramos principales.
        for label in ("grande (96+128) rival directo",
                      "mediano (48-64) rival directo",
                      "chico (28+32) rival directo"):
            self.assertGreater(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Resto rival Q/WC/LL vacias en ambos periodos.
        for index in (13, 14, 15):
            self.assertEqual(e.analyze(index)["rows"], [])
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 49)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyNeitherScoreHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_neither_score_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("ninguno_primera_mitad", 0.296710, 0.020910),
                ("ninguno_segunda_mitad", 0.226502, 0.011642),
                ("ninguno_cualquiera_mitad", 0.456007, 0.020812),
                ("ninguno_cada_mitad", 0.067206, 0.002428)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ninguno_primera_mitad"]["breakeven_odds"],
            3.370294, places=6)
        self.assertAlmostEqual(
            c["ninguno_cada_mitad"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_neither_score_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: cualquiera = primera + segunda - cada.
        self.assertAlmostEqual(
            p["ninguno_cualquiera_mitad"],
            p["ninguno_primera_mitad"]
            + p["ninguno_segunda_mitad"]
            - p["ninguno_cada_mitad"], places=9)
        # Producto: cada = primera x segunda (mitades
        # independientes en el simulador).
        self.assertAlmostEqual(
            p["ninguno_cada_mitad"],
            p["ninguno_primera_mitad"]
            * p["ninguno_segunda_mitad"], places=9)
        # Cerrada: primera = exp(-lambda total x fraccion);
        # cada = exp(-lambda total), invariante a fraccion.
        self.assertAlmostEqual(
            p["ninguno_primera_mitad"],
            math.exp(-2.70 * 0.45), places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["ninguno_primera_mitad"],
            p["ninguno_segunda_mitad"], places=9)
        self.assertAlmostEqual(
            q["ninguno_cada_mitad"], p["ninguno_cada_mitad"],
            places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestTributeMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = tribute_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.545455, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.165,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["tribute_attentive_cpm"],
            40.512073, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.061710, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               35.650624, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.891266, places=6)

    def test_identities(self):
        t = tribute_match_sponsorship
        a = t.analyze()
        cpms = [r["tribute_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["tribute_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["tribute_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestHospitalityStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = hospitality_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.160744,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.019256,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.111980, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.615888, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.131518,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.292261, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.813367, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.044355, places=6)

    def test_identities(self):
        r = hospitality_staff_data_rights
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
        # Como catering (ola 73): no cierra.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["pv_share"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave74Hub(unittest.TestCase):
    def test_integration_wave74_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin44 = [e for e in catalog
                 if e["w"] == 44 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin44), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin44)
        for token in ("CLXXXXI", "education", "20,98",
                      "communication", "18,45", "CLXXXXII",
                      "power", "84,9", "15,1", "CLXXXXIII",
                      "FXI", "1,034x", "MCHI", "1,255x",
                      "CLXXXXIV", "DGRW", "4,138x", "DGRO",
                      "4,219x"):
            self.assertIn(token, notes)
        spo83 = [e for e in catalog
                 if e["w"] == 83 and e["r"] == "Deporte"]
        self.assertEqual(len(spo83), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo83)
        for token in ("324", "diagonal", "U", "5,249",
                      "5,207", "5,295", "325", "height",
                      "opp", "entry", "WC", "+4,78",
                      "+3,03", "326", "international",
                      "stadium", "Tottenham", "-2,07",
                      "Wembley", "-4,05", "327", "exact",
                      "inning", "outs", "+0,143", "1st"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w74 = [e for e in catalog
               if e["w"] == 74 and e["r"] == "Cruces"]
        self.assertEqual(len(w74), 4)
        for e in w74:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#cuadro-entrada-rival",
                       "#kelly-ninguno-marcan-mitad",
                       "#patrocinio-partido-tributo",
                       "#derechos-datos-hospitality"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>82</option><option>83</option>"
                      "<option>84</option>", html)
        # Hub + pulido 71: hero cuadro x rival con
        # valores extremos y celda vacia, contadores 757.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-edoe"', 'id="edoe-csv"',
                      'id="edoe-png"', "grande rival Q",
                      "−7,24 pp",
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
