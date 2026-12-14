"""Ola 68: superficie x mes (ATP real), Kelly sin gol
ambas mitades (simulacion), partido aniversario y datos
analitica (ilustrativos), catalogo 689, glosario 395.
Integracion: finanzas 39 CLXXI-CLXXIV y deporte 77
300-303 reales; finanzas 40 y deporte 78 genericas."""
import json
import os
import unittest

from crossover import (analytics_staff_data_rights,
                       anniversary_match_sponsorship,
                       ensemble_surface_month,
                       kelly_no_goal_both_halves)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceMonth(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_month.analyze(30)
        self.assertEqual(a["label"], "hierba jul")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0269,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 301)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0668,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 283)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.194054, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["hierba jun"]["gap"],
                               0.0313, places=6)
        self.assertEqual(head["hierba jun"]["n"], 830)
        self.assertAlmostEqual(head["arcilla may"]["gap"],
                               0.0203, places=6)
        self.assertAlmostEqual(head["dura sep"]["gap"],
                               -0.0321, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_month.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("inicio del torneo",
                      exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_surface_month
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_surface_month
                         .REAL["headline"])
        self.assertEqual(exported["bins"],
                         ensemble_surface_month
                         .REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_month
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
        # Celdas vacias declaradas fuera de temporada:
        # hierba ene y arcilla jun no existen.
        self.assertEqual(e.analyze(24)["rows"], [])
        self.assertEqual(e.analyze(17)["rows"], [])
        # Hierba replica en su ventana en ambos periodos.
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        for label in ("hierba jun", "hierba jul",
                      "arcilla may"):
            self.assertGreater(
                by[(label, "validación 2018-2021")]["gap"],
                0.0)
            self.assertGreater(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        # Arcilla feb voltea de signo entre periodos.
        self.assertGreater(
            by[("arcilla feb",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertLess(
            by[("arcilla feb", "test 2022-2026")]["gap"],
            0.0)
        with self.assertRaises(ValueError):
            e.analyze(36)


class TestKellyNoGoalBothHalves(unittest.TestCase):
    def test_headlines(self):
        c = kelly_no_goal_both_halves.analyze()["chosen"]
        for key, prob, kelly in (
                ("sin_gol_en_ambas", 0.456007, 0.020812),
                ("gol_en_ambas", 0.543993, 0.013753),
                ("exactamente_una_sin_gol", 0.388801,
                 0.006802),
                ("ambas_sin_gol", 0.067206, 0.001516)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["sin_gol_en_ambas"]["breakeven_odds"],
            2.192950, places=6)
        self.assertAlmostEqual(
            c["ambas_sin_gol"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_no_goal_both_halves
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # El NO es el complemento exacto del SI.
        self.assertAlmostEqual(
            p["sin_gol_en_ambas"] + p["gol_en_ambas"],
            1.0, places=9)
        self.assertAlmostEqual(
            p["sin_gol_en_ambas"],
            p["exactamente_una_sin_gol"]
            + p["ambas_sin_gol"], places=9)
        # Simetria; NO minimo y SI maximo al 50 %;
        # ambas sin gol invariante a la fraccion.
        for key in p:
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        self.assertLess(
            k.probabilities(first_half_share=0.50)
            ["sin_gol_en_ambas"],
            k.probabilities(first_half_share=0.35)
            ["sin_gol_en_ambas"])
        self.assertGreater(
            k.probabilities(first_half_share=0.50)
            ["gol_en_ambas"],
            k.probabilities(first_half_share=0.35)
            ["gol_en_ambas"])
        self.assertAlmostEqual(
            k.probabilities(first_half_share=0.35)
            ["ambas_sin_gol"],
            k.probabilities(first_half_share=0.50)
            ["ambas_sin_gol"], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestAnniversaryMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = anniversary_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.541667, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.21,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["anniversary_attentive_cpm"],
            23.423721, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.18144, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               44.973545, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.562169, places=6)

    def test_identities(self):
        g = anniversary_match_sponsorship
        a = g.analyze()
        cpms = [r["anniversary_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(
            a["chosen"]["anniversary_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["anniversary_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestAnalyticsStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = analytics_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.436956,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.076956,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.123582, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.395463, places=6)
        self.assertAlmostEqual(a["opt_in_cost"],
                               0.473369, places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.910325, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.853199, places=6)
        self.assertAlmostEqual(a["extension_7_to_9"],
                               0.119799, places=6)

    def test_identities(self):
        r = analytics_staff_data_rights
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


class TestCatalogWave68(unittest.TestCase):
    def test_integration_and_wave68(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin39 = [e for e in catalog
                 if e["w"] == 39 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin39), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin39)
        for token in ("CLXXI", "health", "hospitals",
                      "45,17", "physicians", "23,51",
                      "CLXXII", "equipment", "info",
                      "45,75", "industrial", "19,63",
                      "transport", "17,26", "CLXXIII",
                      "REM", "1,400x", "2,23", "MORT",
                      "1,394x", "2,20", "CLXXIV", "COWZ",
                      "3,183x", "13,08", "CALF", "2,521x",
                      "10,32"):
            self.assertIn(token, notes)
        spo77 = [e for e in catalog
                 if e["w"] == 77 and e["r"] == "Deporte"]
        self.assertEqual(len(spo77), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo77)
        for token in ("300", "entropy", "channel",
                      "central-central", "5,311", "301",
                      "surface", "opp", "entry", "WC",
                      "clay", "+4,95", "grass", "+0,67",
                      "302", "punt", "start", "window",
                      "morning", "pin", "-5,94", "small",
                      "303", "weekday", "count",
                      "interaction", "-0,007"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w68 = [e for e in catalog
               if e["w"] == 68 and e["r"] == "Cruces"]
        self.assertEqual(len(w68), 4)
        for e in w68:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-mes",
                       "#kelly-sin-gol-ambas-mitades",
                       "#patrocinio-partido-aniversario",
                       "#derechos-datos-analitica"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>76</option><option>77</option>"
                      "<option>78</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
