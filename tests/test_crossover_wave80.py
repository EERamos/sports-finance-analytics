"""Ola 80: brecha de ranking x entrada rival (ATP real,
sin proxy), Kelly ambos marcan en exactamente una mitad
(simulacion), fase de grupos y datos personal transporte
(ilustrativos), catalogo 825, glosario 467, pulido 77 y
copy legacy humanizado. Integracion: finanzas 49
CCXI-CCXIV y deporte 89 348-351 reales; finanzas 50 y
deporte 90 genericas (sin inventar)."""
import json
import math
import os
import unittest

from crossover import (ensemble_rank_gap_opponent_entry,
                       group_stage_sponsorship,
                       kelly_both_score_half,
                       kelly_both_teams_score_exactly_one_half,
                       transport_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestRankGapOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_rank_gap_opponent_entry.analyze(0)
        self.assertEqual(
            a["label"],
            "favorito ranking 4x+ mejor rival directo")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.041,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 1630)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0516,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 2266)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.159917, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["favorito ranking 4x+ mejor rival Q"]["gap"],
            -0.0008, places=6)
        self.assertEqual(
            head["favorito ranking 4x+ mejor rival Q"]["n"],
            653)
        self.assertAlmostEqual(
            head["brecha de ranking menor de 4x rival Q"]
            ["gap"], -0.0422, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_rank_gap_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_rank_gap_opponent_entry
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_rank_gap_opponent_entry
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
        # 4x+ en cero contra Q en ambos periodos; positivo
        # contra directo/WC/LL en test.
        for period in ("validación 2018-2021",
                       "test 2022-2026"):
            self.assertLess(
                abs(by[("favorito ranking 4x+ mejor rival Q",
                        period)]["gap"]), 0.01)
        grande_test = [r for r in e.REAL["signed"]
                       if r["rank_cat"] == "grande4"
                       and r["period"].startswith("test")]
        self.assertEqual(
            [r["entry"] for r in grande_test
             if r["gap"] > 0], ["directo", "WC", "LL"])
        # Peor ranking negativo contra las 4 en test.
        peor_test = [r for r in e.REAL["signed"]
                     if r["rank_cat"] == "peor"
                     and r["period"].startswith("test")]
        self.assertEqual(len(peor_test), 4)
        self.assertTrue(all(r["gap"] < 0.0
                            for r in peor_test))
        # Replican: 4x+ directo positivo, brecha menor Q
        # negativo; peor Q voltea (celda chica).
        for label, sign in (
                ("favorito ranking 4x+ mejor rival directo", 1),
                ("brecha de ranking menor de 4x rival Q", -1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        self.assertGreater(
            by[("favorito peor ranking rival Q",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito peor ranking rival Q",
                "test 2022-2026")]["gap"], -0.10)
        # Ninguna celda vacia; la mas chica n=19.
        for index in range(12):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 19)
        with self.assertRaises(ValueError):
            e.analyze(12)


class TestKellyBothExactlyOneHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_both_teams_score_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("ambos_marcan_exactamente_primera_mitad",
                 0.148322, 0.003970),
                ("ambos_marcan_exactamente_segunda_mitad",
                 0.214342, 0.007589),
                ("ambos_marcan_exactamente_una_mitad",
                 0.362664, 0.018157),
                ("ambos_marcan_ambas_mitades",
                 0.054551, 0.002026)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ambos_marcan_exactamente_una_mitad"]
            ["breakeven_odds"], 2.757377, places=6)
        self.assertAlmostEqual(
            c["ambos_marcan_ambas_mitades"]
            ["breakeven_odds"], 18.331453, places=6)

    def test_identities(self):
        k = kelly_both_teams_score_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Union disjunta: exactamente una = primera +
        # segunda (exactamente).
        self.assertAlmostEqual(
            p["ambos_marcan_exactamente_una_mitad"],
            p["ambos_marcan_exactamente_primera_mitad"]
            + p["ambos_marcan_exactamente_segunda_mitad"],
            places=9)
        # Exactamente una + ambas = ambos en una mitad
        # (ola 73).
        both = kelly_both_score_half.probabilities()
        self.assertAlmostEqual(
            p["ambos_marcan_exactamente_una_mitad"]
            + p["ambos_marcan_ambas_mitades"],
            both["ambos_misma_mitad"], places=9)
        self.assertAlmostEqual(
            p["ambos_marcan_ambas_mitades"],
            both["ambos_cada_mitad"], places=9)
        # Cerrada: p1(1-p2)+p2(1-p1) con p de cada mitad.
        f = 0.45
        p1 = (1.0 - math.exp(-1.55 * f)) \
            * (1.0 - math.exp(-1.15 * f))
        p2 = (1.0 - math.exp(-1.55 * (1.0 - f))) \
            * (1.0 - math.exp(-1.15 * (1.0 - f)))
        self.assertAlmostEqual(
            p["ambos_marcan_exactamente_una_mitad"],
            p1 * (1.0 - p2) + p2 * (1.0 - p1), places=9)
        self.assertAlmostEqual(
            p["ambos_marcan_ambas_mitades"], p1 * p2,
            places=9)
        q = k.probabilities(first_half_share=0.55)
        self.assertAlmostEqual(
            q["ambos_marcan_exactamente_primera_mitad"],
            p["ambos_marcan_exactamente_segunda_mitad"],
            places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestGroupStageSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = group_stage_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.482759, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.287,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["group_stage_attentive_cpm"],
            20.284894, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.320435, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               47.060953, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.567977, places=6)

    def test_identities(self):
        t = group_stage_sponsorship
        a = t.analyze()
        cpms = [r["group_stage_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Esta si cierra: CPM bajo la referencia.
        self.assertLess(
            a["chosen"]["group_stage_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["group_stage_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestTransportStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = transport_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.120496,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.000496, places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.099589, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.547738, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.098587,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.219083, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.809122, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.031959, places=6)

    def test_identities(self):
        r = transport_staff_data_rights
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


class TestCatalogWave80Hub(unittest.TestCase):
    def test_integration_wave80_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin49 = [e for e in catalog
                 if e["w"] == 49 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin49), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin49)
        for token in ("CCXI", "higher", "57,58",
                      "vocational", "24,16", "CCXII",
                      "mining", "30,71", "manufacturing",
                      "69,29", "CCXIII", "EWA", "1,766x",
                      "FLAU", "1,846x", "CCXIV", "PEY",
                      "3,513x", "VYM", "5,799x"):
            self.assertIn(token, notes)
        spo89 = [e for e in catalog
                 if e["w"] == 89 and e["r"] == "Deporte"]
        self.assertEqual(len(spo89), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo89)
        for token in ("348", "median", "length", "4,718",
                      "5,593", "349", "entry", "surface",
                      "opp-age", "Q", "hard", "-2,97",
                      "350", "intl", "weather", "rain",
                      "DiD", "-0,26", "351", "triple",
                      "inning", "count", "outs", "+0,178"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w80 = [e for e in catalog
               if e["w"] == 80 and e["r"] == "Cruces"]
        self.assertEqual(len(w80), 4)
        for e in w80:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#ranking-entrada-rival",
                       "#kelly-ambos-marcan-exactamente-una-mitad",
                       "#patrocinio-fase-grupos",
                       "#derechos-datos-personal-transporte"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>90</option><option>91</option>"
                      "<option>92</option><option>93</option>", html)
        # Hub + pulido 77: hero ranking por entrada con
        # valores por barra, contadores 825/90/467.
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-ergeo"', 'id="ergeo-csv"',
                      'id="ergeo-png"', "favorito sembrado, rival sin semilla",
                      "+5,16 pp", "ranking",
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
