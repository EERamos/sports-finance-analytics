"""Ola 59: formato x transicion de superficie (ATP
real), Kelly porteria a cero (simulacion), zona mixta y
datos de lealtad (ilustrativos), catalogo 597, glosario
341. Integracion: deporte 68 264-267 real; finanzas 35
y deporte 69 genericas."""
import json
import math
import os
import unittest

from crossover import (ensemble_bestof_surface_transition,
                       kelly_clean_sheet,
                       loyalty_program_data_rights,
                       mixed_zone_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofSurfaceTransition(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_surface_transition.analyze(5)
        self.assertEqual(a["label"], "Bo5 jun a césped")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0776, places=6)
        self.assertEqual(a["rows"][0]["n"], 120)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0862, places=6)
        self.assertEqual(a["rows"][1]["n"], 219)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.189593, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["Bo5 jul mixto"]["gap"],
                               0.0634, places=6)
        self.assertAlmostEqual(head["Bo5 estable"]["gap"],
                               0.0494, places=6)
        self.assertAlmostEqual(head["Bo3 jul mixto"]["gap"],
                               0.0017, places=6)
        self.assertNotIn("Bo5 abr a arcilla", head)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_surface_transition.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("tourney_date", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_bestof_surface_transition
            .REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_bestof_surface_transition
            .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_surface_transition
        for period, total, cells in (
                ("validación 2018-2021", 8445, 8),
                ("test 2022-2026", 11287, 7)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), cells)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Bo5 (salvo abr casi vacio) sobre Bo3 misma
            # transicion.
            for lab in ("jun a césped", "jul mixto",
                        "estable"):
                self.assertGreater(
                    by[f"Bo5 {lab}"]["gap"],
                    by[f"Bo3 {lab}"]["gap"] + 0.02)
            if period.startswith("valid"):
                # Bo5 abr a arcilla casi vacio; Bo3 jul
                # mixto peor celda Bo3.
                self.assertEqual(
                    by["Bo5 abr a arcilla"]["n"], 9)
                self.assertAlmostEqual(
                    by["Bo3 jul mixto"]["gap"], -0.0176,
                    places=6)
            else:
                # Celda Bo5 abr a arcilla vacia en test.
                self.assertNotIn("Bo5 abr a arcilla", by)
                self.assertLess(
                    abs(by["Bo3 jul mixto"]["gap"]), 0.01)
        self.assertEqual(len(e.analyze(4)["rows"]), 1)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyCleanSheet(unittest.TestCase):
    def test_headlines(self):
        a = kelly_clean_sheet.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["local"]["prob"],
                               0.316637, places=6)
        self.assertAlmostEqual(c["local"]["kelly"],
                               0.019522, places=6)
        self.assertAlmostEqual(c["visitante"]["prob"],
                               0.212248, places=6)
        self.assertAlmostEqual(c["visitante"]["kelly"],
                               0.010260, places=6)
        self.assertAlmostEqual(c["ambas"]["prob"],
                               0.067206, places=6)
        self.assertAlmostEqual(c["ambas"]["kelly"],
                               0.002875, places=6)
        self.assertAlmostEqual(c["ninguna"]["prob"],
                               0.538321, places=6)
        self.assertAlmostEqual(c["ninguna"]["kelly"],
                               0.013685, places=6)
        self.assertAlmostEqual(
            c["local"]["breakeven_odds"], 3.158193,
            places=6)
        self.assertAlmostEqual(
            c["ninguna"]["breakeven_odds"], 1.857628,
            places=6)

    def test_identities(self):
        k = kelly_clean_sheet
        a = k.analyze()
        c = a["chosen"]
        # Particion con solape: local + visitante - ambas
        # + ninguna = 1; ambas = 0-0 = producto.
        self.assertAlmostEqual(
            c["local"]["prob"] + c["visitante"]["prob"]
            - c["ambas"]["prob"] + c["ninguna"]["prob"],
            1.0, places=12)
        self.assertAlmostEqual(
            c["ambas"]["prob"],
            c["local"]["prob"] * c["visitante"]["prob"],
            places=12)
        self.assertAlmostEqual(a["no_goal_prob"],
                               c["ambas"]["prob"],
                               places=12)
        for terms in c.values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Rival mas fuerte: Kelly local/ambas cae, ninguna
        # sube, visitante ni se entera.
        for key, reverse in (("local", True),
                             ("ambas", True),
                             ("ninguna", False)):
            ks = [r[key]["kelly"] for r in a["ladder"]]
            self.assertEqual(ks, sorted(ks,
                                        reverse=reverse))
        vs = [r["visitante"]["kelly"] for r in a["ladder"]]
        self.assertTrue(all(v == vs[0] for v in vs))
        with self.assertRaises(ValueError):
            k.analyze(rival_lambda=-0.1)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestMixedZoneSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = mixed_zone_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.727273, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2852,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["mixed_zone_attentive_cpm"],
            28.578086, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.227447, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               62.871790, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.708737, places=6)

    def test_identities(self):
        g = mixed_zone_sponsorship
        a = g.analyze()
        cpms = [r["mixed_zone_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Sobre la referencia, al reves del fondo de
        # medios (ola 58).
        self.assertGreater(
            a["chosen"]["mixed_zone_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"],
                           g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["mixed_zone_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestLoyaltyProgramDataRights(unittest.TestCase):
    def test_headlines(self):
        a = loyalty_program_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.527875,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.007875,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.177315, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.541795, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.829505, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.169628, places=6)

    def test_identities(self):
        r = loyalty_program_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        # La participacion gana, justo: al reves del
        # retail (ola 58).
        self.assertGreater(a["pv_share"], a["upfront"])
        self.assertLess(a["breakeven_share"], r.SHARE)
        self.assertGreater(a["pv_share"]
                           + a["extension_6_to_8"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave59(unittest.TestCase):
    def test_integration_and_wave59(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo68 = [e for e in catalog
                 if e["w"] == 68 and e["r"] == "Deporte"]
        self.assertEqual(len(spo68), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo68)
        for token in ("264", "entropy", "possession",
                      "width", "40-60", "5,354", "narrow",
                      "4,511", "265", "entry", "hand", "Q",
                      "lefty", "-1,89", "righty", "-3,59",
                      "266", "punt", "conference", "pin",
                      "AFC-NFC", "+0,43", "mapping",
                      "declared", "267", "bases", "count",
                      "interaction", "-0,285"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w59 = [e for e in catalog
               if e["w"] == 59 and e["r"] == "Cruces"]
        self.assertEqual(len(w59), 4)
        for e in w59:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-transicion",
                       "#kelly-porteria-cero",
                       "#patrocinio-zona-mixta",
                       "#derechos-datos-lealtad"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>67</option><option>68</option>"
                      "<option>69</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
