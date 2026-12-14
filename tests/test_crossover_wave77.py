"""Ola 77: temporada x entrada rival (ATP real, temporada
declarada), Kelly ambos equipos sin gol en una mitad
(simulacion, identidad declarada), partido playoff y
datos personal retail (ilustrativos), catalogo 793,
glosario 449, pulido 74 y copy legacy humanizado.
Integracion: finanzas 47 CCIII-CCVI y deporte 86
336-339 reales; finanzas 48 y deporte 87 genericas."""
import json
import math
import os
import unittest

from crossover import (ensemble_season_opponent_entry,
                       kelly_both_teams_blank_half,
                       kelly_neither_score_half,
                       playoff_match_sponsorship,
                       retail_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSeasonOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_season_opponent_entry.analyze(9)
        self.assertEqual(a["label"], "jul-sep rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.057,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 361)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0498,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 355)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.223807, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["ene-mar rival Q"]["gap"],
                               -0.0382, places=6)
        self.assertEqual(head["ene-mar rival Q"]["n"], 531)
        self.assertAlmostEqual(head["abr-jun rival Q"]["gap"],
                               -0.0137, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_season_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("trimestre", exported["proxy"])
        e = ensemble_season_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_season_opponent_entry
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 175),
                ("test 2022-2026", 11287, 205)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 16)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Rival Q negativo en las 4 temporadas de test.
        q_test = [r for r in e.REAL["signed"]
                  if r["entry"] == "Q"
                  and r["period"].startswith("test")]
        self.assertEqual(len(q_test), 4)
        self.assertTrue(all(r["gap"] < 0.0 for r in q_test))
        # Jul-sep y ene-mar replican negativos.
        for label in ("jul-sep rival Q", "ene-mar rival Q"):
            self.assertLess(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Abr-jun y oct-dic voltean.
        for label in ("abr-jun rival Q", "oct-dic rival Q"):
            self.assertGreater(
                by[(label, "validación 2018-2021")]["gap"], 0.0)
            self.assertLess(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Rival directo positivo en las 4 de test.
        d_test = [r for r in e.REAL["signed"]
                  if r["entry"] == "directo"
                  and r["period"].startswith("test")]
        self.assertTrue(all(r["gap"] > 0.0 for r in d_test))
        # Ninguna celda vacia; la mas chica n=45.
        for index in range(16):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 45)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyBothBlankHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_both_teams_blank_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("ambos_sin_gol_primera_mitad", 0.296710, 0.013125),
                ("ambos_sin_gol_segunda_mitad", 0.226502, 0.006759),
                ("ambos_sin_gol_alguna_mitad", 0.456007, 0.006426),
                ("ambos_sin_gol_cada_mitad", 0.067206, 0.000577)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ambos_sin_gol_primera_mitad"]["breakeven_odds"],
            3.370294, places=6)
        self.assertAlmostEqual(
            c["ambos_sin_gol_cada_mitad"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_both_teams_blank_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union: alguna = primera + segunda - cada.
        self.assertAlmostEqual(
            p["ambos_sin_gol_alguna_mitad"],
            p["ambos_sin_gol_primera_mitad"]
            + p["ambos_sin_gol_segunda_mitad"]
            - p["ambos_sin_gol_cada_mitad"], places=9)
        # Producto: cada = primera x segunda.
        self.assertAlmostEqual(
            p["ambos_sin_gol_cada_mitad"],
            p["ambos_sin_gol_primera_mitad"]
            * p["ambos_sin_gol_segunda_mitad"], places=9)
        # Cerrada exp(-lambda total x fraccion) e identidad
        # declarada con ninguno marca en una mitad (ola 74).
        self.assertAlmostEqual(
            p["ambos_sin_gol_primera_mitad"],
            math.exp(-2.70 * 0.45), places=9)
        neither = kelly_neither_score_half \
            .probabilities()["ninguno_primera_mitad"]
        self.assertAlmostEqual(
            p["ambos_sin_gol_primera_mitad"], neither,
            places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["ambos_sin_gol_primera_mitad"],
            p["ambos_sin_gol_segunda_mitad"], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestPlayoffMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = playoff_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               6.153846, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.3124,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["playoff_match_attentive_cpm"],
            25.254630, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.316774, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               52.529630, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.717231, places=6)

    def test_identities(self):
        t = playoff_match_sponsorship
        a = t.analyze()
        cpms = [r["playoff_match_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["playoff_match_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["playoff_match_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestRetailStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = retail_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.164707,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.005293,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.103213, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.588316, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.124253,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.288960, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.817528, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.047255, places=6)

    def test_identities(self):
        r = retail_staff_data_rights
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


class TestCatalogWave77Hub(unittest.TestCase):
    def test_integration_wave77_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin47 = [e for e in catalog
                 if e["w"] == 47 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin47), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin47)
        for token in ("CCIII", "legal", "52,75",
                      "accounting", "25,72", "CCIV",
                      "commercial", "63,22", "other",
                      "36,78", "CCV", "EWG", "1,921x",
                      "HEZU", "3,235x", "CCVI", "SPYD",
                      "2,705x", "VYM", "3,296x"):
            self.assertIn(token, notes)
        spo86 = [e for e in catalog
                 if e["w"] == 86 and e["r"] == "Deporte"]
        self.assertEqual(len(spo86), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo86)
        for token in ("336", "medium", "share", "peak",
                      "5,309", "337", "opp", "entry",
                      "hand", "Q", "lefty", "+1,14",
                      "338", "intl", "rest", "7d",
                      "-2,88", "339", "triple", "inning",
                      "bases", "outs", "+0,332"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w77 = [e for e in catalog
               if e["w"] == 77 and e["r"] == "Cruces"]
        self.assertEqual(len(w77), 4)
        for e in w77:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#temporada-entrada-rival",
                       "#kelly-ambos-sin-gol-mitad",
                       "#patrocinio-partido-playoff",
                       "#derechos-datos-personal-retail"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        # Hub + pulido 74: hero temporada x rival Q con
        # valores por barra, contadores 793/87/449.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-eseo"', 'id="eseo-csv"',
                      'id="eseo-png"', "favorito sembrado, rival sin semilla",
                      "−6,40 pp", "temporada",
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
