"""Ola 86: manos x cuadro (ATP real, sin proxy;
revisado, no existia, sin pivotar), Kelly ambos
marcan en exactamente una mitad (simulacion),
partido de pretemporada y datos personal cocina
(ilustrativos), catalogo 893, glosario 503, pulido
83 y copy legacy humanizado. Integracion: deporte
95 372-375 reales; finanzas 55 sigue generica (en
curso, sin inventar) y deporte 96 generica."""
import json
import math
import os
import unittest

from crossover import (ensemble_handedness_draw,
                       kelly_both_score_exactly_one_half,
                       kitchen_staff_data_rights,
                       preseason_match_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHandednessDraw(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_handedness_draw.analyze()
        self.assertEqual(
            a["label"],
            "favorito R, rival R grande (96+128)")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0301,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 1651)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0243,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 3056)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.199920, places=6)
        head = {r["label"]: r for r in a["headline"]}
        ll_g = head["favorito L, rival L grande (96+128)"]
        self.assertAlmostEqual(ll_g["gap"], -0.0545,
                               places=6)
        self.assertEqual(ll_g["n"], 59)
        self.assertAlmostEqual(
            head["favorito L, rival L chico (28+32)"]
            ["gap"], -0.0195, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_handedness_draw.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        e = ensemble_handedness_draw
        self.assertEqual(exported["signed"], e.REAL["signed"])
        self.assertEqual(exported["headline"],
                         e.REAL["headline"])
        self.assertEqual(exported["bins"], e.REAL["bins"])

    def test_identities(self):
        e = ensemble_handedness_draw
        for period, total, excluded in (
                ("validación 2018-2021", 8445, 0),
                ("test 2022-2026", 11287, 32)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 16)
            self.assertEqual(sum(r["n"] for r in rows)
                             + excluded, total)
            self.assertEqual(
                e.REAL["excluded_other"][period], excluded)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        for label, sign in (
                ("favorito R, rival R grande (96+128)", 1),
                ("favorito L, rival L grande (96+128)", -1),
                ("favorito L, rival L chico (28+32)", -1),
                ("favorito R, rival R chico (28+32)", 1)):
            self.assertEqual(
                by[(label, "validación 2018-2021")]["gap"]
                > 0, sign > 0)
            self.assertEqual(
                by[(label, "test 2022-2026")]["gap"] > 0,
                sign > 0)
        # Mediano L-L y resto L-R voltean, declarados.
        self.assertGreater(
            by[("favorito L, rival L mediano (48-64)",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito L, rival L mediano (48-64)",
                "test 2022-2026")]["gap"], 0.0)
        self.assertGreater(
            by[("favorito L, rival R resto (24 o menos)",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("favorito L, rival R resto (24 o menos)",
                "test 2022-2026")]["gap"], 0.0)
        for index in range(16):
            self.assertEqual(len(e.analyze(index)["rows"]), 2)
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 7)
        with self.assertRaises(ValueError):
            e.analyze(16)


class TestKellyBothScoreExactlyOneHalf(
        unittest.TestCase):
    def test_headlines(self):
        c = kelly_both_score_exactly_one_half \
            .analyze()["chosen"]
        for key, prob, kelly in (
                ("ambos_marca_exactamente_una_mitad",
                 0.362664, 0.020009),
                ("al_menos_una_mitad_ambos_marca",
                 0.417215, 0.023441),
                ("ambas_mitades_ambos_marca",
                 0.054551, 0.002026),
                ("ninguna_mitad_ambos_marca",
                 0.582785, 0.047895)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["ambos_marca_exactamente_una_mitad"]
            ["breakeven_odds"], 2.757377, places=6)
        self.assertAlmostEqual(
            c["ninguna_mitad_ambos_marca"]
            ["breakeven_odds"], 1.715897, places=6)

    def test_identities(self):
        k = kelly_both_score_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        self.assertAlmostEqual(
            p["ambos_marca_exactamente_una_mitad"]
            + p["ambas_mitades_ambos_marca"]
            + p["ninguna_mitad_ambos_marca"],
            1.0, places=9)
        self.assertAlmostEqual(
            p["ambos_marca_exactamente_una_mitad"]
            + p["ambas_mitades_ambos_marca"],
            p["al_menos_una_mitad_ambos_marca"],
            places=9)
        # Cerrada: BTTS por mitad, independencia supuesta.
        def btts(f):
            return (1.0 - math.exp(-1.55 * f)) \
                * (1.0 - math.exp(-1.15 * f))
        p1, p2 = btts(0.45), btts(0.55)
        self.assertAlmostEqual(
            p["ambos_marca_exactamente_una_mitad"],
            p1 * (1.0 - p2) + p2 * (1.0 - p1), places=9)
        self.assertAlmostEqual(
            p["ambas_mitades_ambos_marca"],
            p1 * p2, places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestPreseasonMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = preseason_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.684211, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.204,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["preseason_match_attentive_cpm"],
            28.218524, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.124032, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               42.892157, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.677245, places=6)

    def test_identities(self):
        t = preseason_match_sponsorship
        a = t.analyze()
        cpms = [r["preseason_match_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Honesto: sobre la referencia, no cierra.
        self.assertGreater(
            a["chosen"]["preseason_match_attentive_cpm"],
            t.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"],
                           t.LEGIBLE)
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["preseason_match_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            t.effective_visibility(1.5)


class TestKitchenStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = kitchen_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.039119,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.010881,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.127816, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.511265, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.058678,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.097797, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.804790, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.009966, places=6)

    def test_identities(self):
        r = kitchen_staff_data_rights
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


class TestCatalogWave86Hub(unittest.TestCase):
    def test_integration_wave86_and_hub(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo95 = [e for e in catalog
                 if e["w"] == 95 and e["r"] == "Deporte"]
        self.assertEqual(len(spo95), 4)
        notes = " ".join(e["n"] + e["t"] + e["k"]
                         for e in spo95)
        for token in ("372", "entropy", "length", "CV",
                      "[0.7,1)", "5.261", "≥1", "4.938",
                      "373", "entry", "level", "opp-hand",
                      "WC", "ATP250", "-5.37", "lefty",
                      "374", "intl", "designated",
                      "surface", "grass", "DiD", "-3.65",
                      "375", "exact", "inning", "score",
                      "half", "winning", "late", "+0.307",
                      "top", "+0.390", "bottom"):
            self.assertIn(token, notes)
        # Finanzas 55 sigue generica: no inventar.
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w86 = [e for e in catalog
               if e["w"] == 86 and e["r"] == "Cruces"]
        self.assertEqual(len(w86), 4)
        for e in w86:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#manos-cuadro",
                       "#kelly-ambos-marcan-"
                       "exactamente-una-mitad",
                       "#patrocinio-partido-pretemporada",
                       "#derechos-datos-personal-cocina"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>93</option><option>94</option>"
                      "<option>95</option><option>96</option>",
                      html)
        for token in ('id="theme-toggle"', 'data-count="893"',
                      'data-count="96"', 'data-count="503"',
                      'id="ticker-track"', 'id="ticker-toggle"',
                      'id="hero-chart"', 'id="hero-toggle"',
                      'id="cat-sort"', 'data-cat-view="cards"',
                      'property="og:image"', 'href="favicon.png"',
                      'id="chart-ehdr"', 'id="ehdr-csv"',
                      'id="ehdr-png"',
                      "favorito R", "+2,43 pp",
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
