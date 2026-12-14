"""Ola 70: superficie x entrada rival (ATP real), Kelly
sin gol ninguna mitad (simulacion), partido exalumnos y
datos equipamiento (ilustrativos), catalogo 709,
glosario 407. Integracion: finanzas 40 CLXXV-CLXXVIII y
deporte 79 308-311 reales; finanzas 41 y deporte 80
genericas."""
import json
import os
import unittest

from crossover import (alumni_match_sponsorship,
                       ensemble_surface_opponent_entry,
                       equipment_staff_data_rights,
                       kelly_no_goal_either_half)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_opponent_entry.analyze(5)
        self.assertEqual(a["label"], "arcilla rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.0326,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 352)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0312,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 499)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.227192, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["dura rival Q"]["gap"], -0.0366, places=6)
        self.assertEqual(head["dura rival Q"]["n"], 881)
        self.assertAlmostEqual(
            head["hierba rival directo"]["gap"], 0.0478,
            places=6)
        self.assertAlmostEqual(
            head["hierba rival LL"]["gap"], -0.1132,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_surface_opponent_entry.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_surface_opponent_entry.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_surface_opponent_entry.REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_opponent_entry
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
        # Rival Q negativo y replicado en dura y arcilla;
        # positivo chico en hierba en ambos periodos.
        for label in ("dura rival Q", "arcilla rival Q"):
            for period in ("validación 2018-2021",
                           "test 2022-2026"):
                self.assertLess(by[(label, period)]["gap"],
                                -0.01)
        for period in ("validación 2018-2021",
                       "test 2022-2026"):
            self.assertGreater(
                by[("hierba rival Q", period)]["gap"], 0.0)
            self.assertLess(
                by[("hierba rival Q", period)]["n"], 200)
        # Ninguna celda vacia; la mas chica es hierba
        # rival LL en validacion (n=24) y voltea de signo.
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 24)
        self.assertGreater(
            by[("hierba rival LL",
                "validación 2018-2021")]["gap"], 0.1)
        self.assertLess(
            by[("hierba rival LL", "test 2022-2026")]["gap"],
            -0.1)
        # Rival directo positivo en test en las tres.
        for label in ("dura rival directo",
                      "arcilla rival directo",
                      "hierba rival directo"):
            self.assertGreater(
                by[(label, "test 2022-2026")]["gap"], 0.0)
        with self.assertRaises(ValueError):
            e.analyze(12)


class TestKellyNoGoalEitherHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_no_goal_either_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("sin_gol_en_ninguna", 0.067206, 0.002428),
                ("gol_en_alguna", 0.932794, 0.012171),
                ("exactamente_una_con_gol", 0.388801,
                 0.006802),
                ("gol_en_ambas", 0.543993, 0.013753)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["sin_gol_en_ninguna"]["breakeven_odds"],
            14.879732, places=6)
        self.assertAlmostEqual(
            c["gol_en_alguna"]["breakeven_odds"],
            1.072048, places=6)

    def test_identities(self):
        k = kelly_no_goal_either_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Ninguna es el complemento exacto de alguna.
        self.assertAlmostEqual(
            p["sin_gol_en_ninguna"] + p["gol_en_alguna"],
            1.0, places=9)
        self.assertAlmostEqual(
            p["gol_en_alguna"],
            p["gol_en_ambas"]
            + p["exactamente_una_con_gol"], places=9)
        # Simetria; ninguna/alguna invariantes a la
        # fraccion; ambas maxima y exactamente una
        # minima al 50 %.
        for key in p:
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        for key in ("sin_gol_en_ninguna", "gol_en_alguna"):
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.50)[key],
                places=9)
        self.assertGreater(
            k.probabilities(first_half_share=0.50)
            ["gol_en_ambas"],
            k.probabilities(first_half_share=0.35)
            ["gol_en_ambas"])
        self.assertLess(
            k.probabilities(first_half_share=0.50)
            ["exactamente_una_con_gol"],
            k.probabilities(first_half_share=0.35)
            ["exactamente_una_con_gol"])
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestAlumniMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = alumni_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.823529, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.1914,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["alumni_attentive_cpm"],
            31.213504, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.104122, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               42.450366, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.724153, places=6)

    def test_identities(self):
        g = alumni_match_sponsorship
        a = g.analyze()
        cpms = [r["alumni_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["alumni_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["alumni_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestEquipmentStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = equipment_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.248027,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.028027, places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.115310, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.461239, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.228948,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.476976, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.821603, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.073944, places=6)

    def test_identities(self):
        r = equipment_staff_data_rights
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


class TestCatalogWave70(unittest.TestCase):
    def test_integration_and_wave70(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin40 = [e for e in catalog
                 if e["w"] == 40 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin40), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin40)
        for token in ("CLXXV", "PCE", "housing", "owner",
                      "66,12", "tenant", "20,23",
                      "utilities", "12,79", "CLXXVI",
                      "structures", "energy", "20,01",
                      "mining", "11,89", "CLXXVII", "WOOD",
                      "1,881x", "CUT", "2,184x", "CLXXVIII",
                      "SYLD", "3,454x", "FYLD", "2,583x"):
            self.assertIn(token, notes)
        spo79 = [e for e in catalog
                 if e["w"] == 79 and e["r"] == "Deporte"]
        self.assertEqual(len(spo79), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo79)
        for token in ("308", "switch", "rate", ">20%",
                      "5,447", "309", "round", "opp",
                      "entry", "Q", "+2,81", "+1,34", "310",
                      "neutral", "pin", "-7,45", "small",
                      "311", "month", "score",
                      "interaction", "+0,045"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w70 = [e for e in catalog
               if e["w"] == 70 and e["r"] == "Cruces"]
        self.assertEqual(len(w70), 4)
        for e in w70:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-entrada-rival",
                       "#kelly-sin-gol-ninguna-mitad",
                       "#patrocinio-partido-exalumnos",
                       "#derechos-datos-equipamiento"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>78</option><option>79</option>"
                      "<option>80</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
