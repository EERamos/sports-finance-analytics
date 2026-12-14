"""Ola 71: transicion x entrada rival (ATP real, proxy
declarado), Kelly gol exactamente una mitad
(simulacion), partido veteranos y datos cancha
(ilustrativos), catalogo 721, glosario 413.
Integracion: finanzas 41 CLXXIX-CLXXXII y deporte 80
312-315 reales; finanzas 42 y deporte 81 genericas."""
import json
import os
import unittest

from crossover import (ensemble_transition_opponent_entry,
                       grounds_staff_data_rights,
                       kelly_goal_exactly_one_half,
                       veterans_match_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestTransitionOpponentEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_transition_opponent_entry.analyze(5)
        self.assertEqual(a["label"], "estable rival Q")
        self.assertAlmostEqual(a["rows"][0]["gap"], -0.0182,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 874)
        self.assertAlmostEqual(a["rows"][1]["gap"], -0.0415,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 1088)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.221075, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["transición rival Q"]["gap"], -0.0018,
            places=6)
        self.assertEqual(head["transición rival Q"]["n"],
                         441)
        self.assertAlmostEqual(
            head["transición rival WC"]["gap"], 0.0796,
            places=6)
        self.assertAlmostEqual(
            head["estable rival WC"]["gap"], -0.0131,
            places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_transition_opponent_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("proxy declarado", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_transition_opponent_entry.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_transition_opponent_entry.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_transition_opponent_entry.REAL["bins"])

    def test_identities(self):
        e = ensemble_transition_opponent_entry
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
        # Rival Q negativo en las cuatro celdas; vive en
        # estable y se apaga en transicion en test.
        for label in ("transición rival Q",
                      "estable rival Q"):
            for period in ("validación 2018-2021",
                           "test 2022-2026"):
                self.assertLess(by[(label, period)]["gap"],
                                0.0)
        self.assertLess(
            by[("estable rival Q", "test 2022-2026")]["gap"],
            -0.04)
        self.assertGreater(
            by[("transición rival Q",
                "test 2022-2026")]["gap"], -0.01)
        # Rival WC parte el signo por transicion, replica.
        for period in ("validación 2018-2021",
                       "test 2022-2026"):
            self.assertGreater(
                by[("transición rival WC", period)]["gap"],
                0.05)
            self.assertLess(
                by[("estable rival WC", period)]["gap"], 0.0)
            self.assertGreater(
                by[("transición rival directo",
                    period)]["gap"], 0.0)
            self.assertGreater(
                by[("estable rival directo",
                    period)]["gap"], 0.0)
        # Ninguna celda vacia; la mas chica es transicion
        # rival LL en validacion (n=79).
        self.assertEqual(
            min(r["n"] for r in e.REAL["signed"]), 79)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyGoalExactlyOneHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_goal_exactly_one_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("exactamente_una_con_gol", 0.388801,
                 0.006802),
                ("sin_gol_en_ninguna", 0.067206, 0.002428),
                ("gol_en_alguna", 0.932794, 0.012171),
                ("gol_en_ambas", 0.543993, 0.013753)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["exactamente_una_con_gol"]["breakeven_odds"],
            2.572008, places=6)
        self.assertAlmostEqual(
            c["gol_en_ambas"]["breakeven_odds"],
            1.838258, places=6)

    def test_identities(self):
        k = kelly_goal_exactly_one_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        p = a["all"]
        # Particion: ninguna + exactamente una + ambas = 1;
        # alguna = exactamente una + ambas.
        self.assertAlmostEqual(
            p["sin_gol_en_ninguna"]
            + p["exactamente_una_con_gol"]
            + p["gol_en_ambas"], 1.0, places=9)
        self.assertAlmostEqual(
            p["gol_en_alguna"],
            p["gol_en_ambas"]
            + p["exactamente_una_con_gol"], places=9)
        # Simetria; ninguna/alguna invariantes a la
        # fraccion; exactamente una minima y ambas maxima
        # al 50 %.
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
        self.assertLess(
            k.probabilities(first_half_share=0.50)
            ["exactamente_una_con_gol"],
            k.probabilities(first_half_share=0.35)
            ["exactamente_una_con_gol"])
        self.assertGreater(
            k.probabilities(first_half_share=0.50)
            ["gol_en_ambas"],
            k.probabilities(first_half_share=0.35)
            ["gol_en_ambas"])
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestVeteransMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = veterans_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.793103, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.1705,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["veterans_attentive_cpm"],
            35.882163, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.076640, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               41.623309, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.789408, places=6)

    def test_identities(self):
        g = veterans_match_sponsorship
        a = g.analyze()
        cpms = [r["veterans_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertGreater(
            a["chosen"]["veterans_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["veterans_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestGroundsStaffDataRights(unittest.TestCase):
    def test_headlines(self):
        a = grounds_staff_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.206617,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.016617, places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.110349, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.496572, places=6)
        self.assertAlmostEqual(a["opt_in_cost"], 0.176007,
                               places=6)
        self.assertAlmostEqual(a["pv_no_opt_in_haircut"],
                               0.382623, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.817528, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.059279, places=6)

    def test_identities(self):
        r = grounds_staff_data_rights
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


class TestCatalogWave71(unittest.TestCase):
    def test_integration_and_wave71(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin41 = [e for e in catalog
                 if e["w"] == 41 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin41), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin41)
        for token in ("CLXXIX", "PCE", "transport",
                      "vehicle", "56,72", "public", "43,28",
                      "CLXXX", "IP", "originals", "6,22",
                      "minimum", "CLXXXI", "PHO", "4,192x",
                      "FIW", "6,509x", "CLXXXII", "QMOM",
                      "2,960x", "SPMO", "5,539x"):
            self.assertIn(token, notes)
        spo80 = [e for e in catalog
                 if e["w"] == 80 and e["r"] == "Deporte"]
        self.assertEqual(len(spo80), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo80)
        for token in ("312", "backward", "share", "peak",
                      "(0,25%]", "5,245", "313", "draw",
                      "opp", "entry", "Q", "+1,62", "+2,91",
                      "314", "international", "pin", "-7,45",
                      "315", "inning", "count",
                      "interaction", "-0,097"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w71 = [e for e in catalog
               if e["w"] == 71 and e["r"] == "Cruces"]
        self.assertEqual(len(w71), 4)
        for e in w71:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#transicion-entrada-rival",
                       "#kelly-gol-exactamente-una-mitad",
                       "#patrocinio-partido-veteranos",
                       "#derechos-datos-cancha"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>80</option><option>81</option>"
                      "<option>82</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
