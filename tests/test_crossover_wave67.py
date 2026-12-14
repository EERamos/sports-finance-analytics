"""Ola 67: superficie x indoor proxy (ATP real), Kelly
gol ambas mitades (simulacion), partido despedida y
datos cuerpo tecnico (ilustrativos), catalogo 677,
glosario 389. Integracion: deporte 76 296-299 reales;
finanzas 39 y deporte 77 genericas."""
import json
import os
import unittest

from crossover import (coaching_data_rights,
                       ensemble_surface_indoor_proxy,
                       farewell_match_sponsorship,
                       kelly_goal_both_halves)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceIndoorProxy(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_indoor_proxy.analyze(0)
        self.assertEqual(
            a["label"], "dura indoor proxy (nombre)")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0277,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 1485)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0168,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 1531)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.212948, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["dura resto (proxy outdoor/no clasificado)"]
            ["gap"], 0.0046, places=6)
        self.assertEqual(
            head["dura resto (proxy outdoor/no clasificado)"]
            ["n"], 5113)
        self.assertAlmostEqual(
            head["hierba resto (proxy outdoor/no clasificado)"]
            ["gap"], 0.0403, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_indoor_proxy.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("INDOOR_NAMES", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_surface_indoor_proxy
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_surface_indoor_proxy
                         .REAL["headline"])
        self.assertEqual(exported["bins"],
                         ensemble_surface_indoor_proxy
                         .REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_indoor_proxy
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
        # Celdas vacias declaradas: hierba indoor proxy no
        # existe; arcilla indoor proxy solo n=15 validacion.
        self.assertEqual(e.analyze(4)["rows"], [])
        arcilla = e.analyze(2)["rows"]
        self.assertEqual(len(arcilla), 1)
        self.assertEqual(arcilla[0]["n"], 15)
        self.assertAlmostEqual(arcilla[0]["gap"], -0.0979,
                               places=6)
        head = {r["label"]: r for r in e.REAL["headline"]}
        # La prima indoor vive dentro de dura en test.
        self.assertGreater(
            head["dura indoor proxy (nombre)"]["gap"],
            head["dura resto (proxy outdoor/no clasificado)"]
            ["gap"])
        by = {r["label"]: r for r in e.REAL["signed"]
              if r["period"].startswith("valid")}
        self.assertGreater(
            by["dura indoor proxy (nombre)"]["gap"],
            by["dura resto (proxy outdoor/no clasificado)"]
            ["gap"])
        with self.assertRaises(ValueError):
            e.analyze(6)


class TestKellyGoalBothHalves(unittest.TestCase):
    def test_headlines(self):
        c = kelly_goal_both_halves.analyze()["chosen"]
        for key, prob, kelly in (
                ("gol_ambas", 0.543993, 0.013753),
                ("gol_exactamente_una", 0.388801, 0.006802),
                ("gol_alguna", 0.932794, 0.012171),
                ("sin_gol_ninguna", 0.067206, 0.001516)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["gol_ambas"]["breakeven_odds"],
            1.838258, places=6)
        self.assertAlmostEqual(
            c["sin_gol_ninguna"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_goal_both_halves
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Particion y complementos.
        self.assertAlmostEqual(
            p["gol_ambas"] + p["gol_exactamente_una"]
            + p["sin_gol_ninguna"], 1.0, places=9)
        self.assertAlmostEqual(
            p["gol_alguna"],
            p["gol_ambas"] + p["gol_exactamente_una"],
            places=9)
        self.assertAlmostEqual(
            p["gol_alguna"] + p["sin_gol_ninguna"], 1.0,
            places=9)
        # Simetria; ambas maxima y exactamente una minima
        # al 50 %; alguna/ninguna invariantes a la fraccion.
        for key in p:
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        self.assertGreater(
            k.probabilities(first_half_share=0.50)
            ["gol_ambas"],
            k.probabilities(first_half_share=0.35)
            ["gol_ambas"])
        self.assertLess(
            k.probabilities(first_half_share=0.50)
            ["gol_exactamente_una"],
            k.probabilities(first_half_share=0.35)
            ["gol_exactamente_una"])
        for key in ("gol_alguna", "sin_gol_ninguna"):
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.50)[key],
                places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestFarewellMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = farewell_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.454545, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2432,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["farewell_attentive_cpm"],
            18.690191, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.254144, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               41.118421, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.478469, places=6)

    def test_identities(self):
        g = farewell_match_sponsorship
        a = g.analyze()
        cpms = [r["farewell_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["farewell_attentive_cpm"],
                        g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["farewell_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestCoachingDataRights(unittest.TestCase):
    def test_headlines(self):
        a = coaching_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.443577,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.063577,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.137068, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.428336, places=6)
        self.assertAlmostEqual(a["opt_in_cost"],
                               0.443577, places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.887154, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.849160, places=6)
        self.assertAlmostEqual(a["extension_7_to_9"],
                               0.116618, places=6)

    def test_identities(self):
        r = coaching_data_rights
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


class TestCatalogWave67(unittest.TestCase):
    def test_integration_and_wave67(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo76 = [e for e in catalog
                 if e["w"] == 76 and e["r"] == "Deporte"]
        self.assertEqual(len(spo76), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo76)
        for token in ("296", "entropy", "transition",
                      "def->attack", "5,328",
                      "attack->attack", "4,618", "297",
                      "entry", "opp", "WC", "-5,73", "vs",
                      "Q", "298", "punt", "rest", "diff",
                      "pin", "+3,35", "disadvantage",
                      "299", "weekday", "outs",
                      "interaction", "+0,018"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w67 = [e for e in catalog
               if e["w"] == 67 and e["r"] == "Cruces"]
        self.assertEqual(len(w67), 4)
        for e in w67:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-indoor",
                       "#kelly-gol-ambas-mitades",
                       "#patrocinio-partido-despedida",
                       "#derechos-datos-cuerpo-tecnico"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>75</option><option>76</option>"
                      "<option>77</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
