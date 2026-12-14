"""Ola 69: superficie x transicion (ATP real), Kelly gol
alguna mitad (simulacion), partido centenario y datos
scouting personal (ilustrativos), catalogo 709 (ola 70),
glosario 407. Integracion: deporte 78 304-307 reales;
finanzas 41 y deporte 80 genericas (ola 70)."""
import json
import os
import unittest

from crossover import (centenary_match_sponsorship,
                       ensemble_surface_x_transition,
                       kelly_goal_either_half,
                       scouting_staff_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceXTransition(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_x_transition.analyze(4)
        self.assertEqual(a["label"], "hierba transición")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0289,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 853)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0403,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 1113)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.208834, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["arcilla transición"]["gap"], 0.0017,
            places=6)
        self.assertAlmostEqual(
            head["dura transición"]["gap"], 0.0029,
            places=6)
        self.assertAlmostEqual(
            head["dura estable"]["gap"], 0.0077, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_x_transition.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("proxy declarado", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_surface_x_transition
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_surface_x_transition
                         .REAL["headline"])
        self.assertEqual(exported["bins"],
                         ensemble_surface_x_transition
                         .REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_x_transition
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
        # Hierba estable degenerada: n=3 validacion,
        # sin fila de test.
        rows = e.analyze(5)["rows"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["n"], 3)
        by = {(r["label"], r["period"]): r
              for r in e.REAL["signed"]}
        # Solo hierba transicion replica positiva grande.
        for period in ("validación 2018-2021",
                       "test 2022-2026"):
            self.assertGreater(
                by[("hierba transición", period)]["gap"],
                0.02)
        # Arcilla transicion voltea de signo.
        self.assertLess(
            by[("arcilla transición",
                "validación 2018-2021")]["gap"], 0.0)
        self.assertGreater(
            by[("arcilla transición",
                "test 2022-2026")]["gap"], 0.0)
        # Dura transicion se apaga en test.
        self.assertLess(
            by[("dura transición", "test 2022-2026")]["gap"],
            by[("dura transición",
                "validación 2018-2021")]["gap"])
        with self.assertRaises(ValueError):
            e.analyze(6)


class TestKellyGoalEitherHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_goal_either_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("gol_en_alguna", 0.932794, 0.012171),
                ("gol_en_ambas", 0.543993, 0.013753),
                ("exactamente_una_con_gol", 0.388801,
                 0.006802),
                ("ninguna_con_gol", 0.067206, 0.001516)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["gol_en_alguna"]["breakeven_odds"],
            1.072048, places=6)
        self.assertAlmostEqual(
            c["ninguna_con_gol"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_goal_either_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Alguna es el complemento exacto de ninguna y
        # la suma de ambas + exactamente una.
        self.assertAlmostEqual(
            p["gol_en_alguna"] + p["ninguna_con_gol"],
            1.0, places=9)
        self.assertAlmostEqual(
            p["gol_en_alguna"],
            p["gol_en_ambas"]
            + p["exactamente_una_con_gol"], places=9)
        # Simetria; alguna/ninguna invariantes a la
        # fraccion; ambas maxima y exactamente una
        # minima al 50 %.
        for key in p:
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        for key in ("gol_en_alguna", "ninguna_con_gol"):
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


class TestCentenaryMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = centenary_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.387097, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.264,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["centenary_attentive_cpm"],
            16.448605, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.319176, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               40.792541, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.434243, places=6)

    def test_identities(self):
        g = centenary_match_sponsorship
        a = g.analyze()
        cpms = [r["centenary_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(
            a["chosen"]["centenary_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["centenary_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestScoutingStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = scouting_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.461045,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.121045,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.110618, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.339229, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.541227,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               1.002273, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.857143, places=6)
        self.assertAlmostEqual(a["extension_7_to_9"],
                               0.131727, places=6)

    def test_identities(self):
        r = scouting_staff_data_rights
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


class TestCatalogWave69(unittest.TestCase):
    def test_integration_and_wave69(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo78 = [e for e in catalog
                 if e["w"] == 78 and e["r"] == "Deporte"]
        self.assertEqual(len(spo78), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo78)
        for token in ("304", "entropy", "switches",
                      "5,141", "5,339", "305", "level",
                      "opp", "entry", "Q", "Slam", "+3,33",
                      "306", "punt", "away-home", "bombazo",
                      "+0,99", "307", "weekday", "score",
                      "interaction", "-0,017"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w69 = [e for e in catalog
               if e["w"] == 69 and e["r"] == "Cruces"]
        self.assertEqual(len(w69), 4)
        for e in w69:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-transicion",
                       "#kelly-gol-alguna-mitad",
                       "#patrocinio-partido-centenario",
                       "#derechos-datos-scouting-personal"):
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
