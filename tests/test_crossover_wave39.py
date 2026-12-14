"""Ola 39: brecha de altura (ATP real), Kelly limite
agregado (simulacion), licencia club y clausula de
rescision (ilustrativos), catalogo 389, glosario 221.
Integracion: deporte 44 real 168-171, deporte 45 real
172-175; finanzas 26 y deporte 46 genericas."""
import json
import os
import unittest

from crossover import (club_seat_license,
                       ensemble_height_gap,
                       kelly_correlated_limit,
                       release_clause)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHeightGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_height_gap.analyze()
        self.assertEqual(a["label"],
                         "favorito 7-10 cm más alto")
        self.assertEqual(a["rows"][1]["n"], 1004)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0211, places=6)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.20802, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        tall = head[("favorito 7+ cm más alto",
                     "test 2022-2026")]
        short = head[("favorito 7+ cm más bajo",
                      "test 2022-2026")]
        self.assertEqual((tall["n"], short["n"]),
                         (3470, 1949))
        self.assertAlmostEqual(tall["gap"], 0.0199,
                               places=6)
        self.assertAlmostEqual(short["gap"], 0.0071,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_height_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19695)
        self.assertEqual(exported["signed"],
                         ensemble_height_gap.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_height_gap.REAL["headline"])

    def test_identities(self):
        e = ensemble_height_gap
        for period, total in (
                ("validación 2018-2021", 8442),
                ("test 2022-2026", 11253)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            absolute = [r for r in e.REAL["absolute"]
                        if r["period"] == period]
            self.assertEqual(len(signed), 8)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in absolute),
                             total)
            head = {r["label"]: r for r in e.REAL["headline"]
                    if r["period"] == period}
            # El alto replica en signo en ambos periodos.
            self.assertGreater(
                head["favorito 7+ cm más alto"]["gap"], 0)
            self.assertLess(
                head["favorito 7+ cm más alto"]["brier"],
                head["favorito 7+ cm más bajo"]["brier"])
        # El bajo NO replica: validacion negativa, test +.
        val = {r["label"]: r for r in e.REAL["headline"]
               if r["period"] == "validación 2018-2021"}
        test = {r["label"]: r for r in e.REAL["headline"]
                if r["period"] == "test 2022-2026"}
        self.assertLess(
            val["favorito 7+ cm más bajo"]["gap"], 0)
        self.assertGreater(
            test["favorito 7+ cm más bajo"]["gap"], 0)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyCorrelatedLimit(unittest.TestCase):
    def test_headlines(self):
        a = kelly_correlated_limit.analyze()
        self.assertAlmostEqual(a["capped"]["f1"], 0.06,
                               places=9)
        self.assertAlmostEqual(a["capped"]["f2"], 0.02,
                               places=9)
        self.assertAlmostEqual(a["capped"]["growth"],
                               0.005003, places=6)
        self.assertAlmostEqual(a["free"]["total"], 0.12,
                               places=9)
        self.assertAlmostEqual(a["free"]["growth"],
                               0.005601, places=6)
        self.assertAlmostEqual(a["naive_scaled"]["growth"],
                               0.004881, places=6)
        self.assertAlmostEqual(a["ladder_rho"][-1]["f2"],
                               0.0, places=9)

    def test_identities(self):
        k = kelly_correlated_limit
        a = k.analyze()
        # El optimo con limite domina a los repartos ingenuos.
        self.assertGreater(a["capped"]["growth"],
                           a["naive_scaled"]["growth"])
        self.assertGreater(a["naive_scaled"]["growth"],
                           a["all_best"]["growth"])
        self.assertGreater(a["all_best"]["growth"],
                           a["equal"]["growth"])
        # Mas rho, mas inclinacion a la apuesta fuerte.
        f1s = [r["f1"] for r in a["ladder_rho"]]
        self.assertEqual(f1s, sorted(f1s))
        # Limite que no muerde = optimo libre.
        self.assertAlmostEqual(a["ladder_limit"][-1]["total"],
                               a["free"]["total"], places=9)
        for row in a["ladder_limit"]:
            self.assertLessEqual(row["total"],
                                 row["limit"] + 1e-9)
        with self.assertRaises(ValueError):
            k.analyze(rho=2.0)


class TestClubSeatLicense(unittest.TestCase):
    def test_headlines(self):
        a = club_seat_license.analyze()
        self.assertAlmostEqual(a["csl_pv"], 63646.93,
                               places=2)
        self.assertAlmostEqual(a["csl_eac"], 8242.57,
                               places=2)
        self.assertAlmostEqual(a["psl_pv"], 28022.12,
                               places=2)
        self.assertAlmostEqual(a["per_game_pv"], 36485.20,
                               places=2)
        self.assertAlmostEqual(
            a["amenity_breakeven_vs_psl"], 4393.88,
            places=2)
        self.assertAlmostEqual(
            a["amenity_breakeven_vs_per_game"], 3350.07,
            places=2)

    def test_identities(self):
        c = club_seat_license
        a = c.analyze()
        self.assertGreater(a["csl_pv"], a["per_game_pv"])
        self.assertGreater(a["per_game_pv"], a["psl_pv"])
        # Amenidad de equilibrio: PV iguala a la PSL.
        annuity = c._pv_annual(1.0)
        self.assertAlmostEqual(
            a["csl_pv"]
            - a["amenity_breakeven_vs_psl"] * annuity,
            a["psl_pv"], places=6)
        pvs = [r["csl_pv"] for r in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        with self.assertRaises(ValueError):
            c.analyze(annual=0.0)


class TestReleaseClause(unittest.TestCase):
    def test_headlines(self):
        a = release_clause.analyze()
        self.assertEqual(a["chosen"]["clause"], 25.0)
        self.assertAlmostEqual(a["chosen"]["total_pv"],
                               11.779150, places=6)
        self.assertAlmostEqual(a["chosen"]["loss_pv"],
                               6.001372, places=6)
        self.assertAlmostEqual(a["ladder"][0]["total_pv"],
                               13.071331, places=6)
        self.assertAlmostEqual(a["ladder"][3]["total_pv"],
                               13.481481, places=6)
        self.assertAlmostEqual(a["ladder"][4]["total_pv"],
                               14.444444, places=6)

    def test_identities(self):
        r = release_clause
        a = r.analyze()
        # Optimo interior: ni la mas baja ni blindar.
        self.assertEqual(a["best"]["clause"], 25.0)
        totals = [row["total_pv"] for row in a["ladder"]]
        self.assertEqual(min(totals), totals[1])
        losses = [row["expected_loss"]
                  for row in a["ladder"]]
        self.assertEqual(losses, sorted(losses,
                                        reverse=True))
        wages = [row["wage"] for row in a["ladder"]]
        self.assertEqual(wages, sorted(wages))
        self.assertAlmostEqual(a["ladder"][0]["trigger_prob"],
                               0.6, places=9)
        with self.assertRaises(ValueError):
            r.analyze(5)


class TestCatalogWave39(unittest.TestCase):
    def test_integration_and_wave39(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        for wave, tokens in (
                (44, ("168", "1.940", "78,87", "0,0018",
                      "169", "78,81", "79,47", "170",
                      "10+", "7,4", "0,249", "171",
                      "−4,86", "Q4", "0,340")),
                (45, ("172", "1.454", "52,68", "173",
                      "77,42", "174", "9+", "6,9",
                      "175", "0,356", "0,377"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == "Deporte"]
            self.assertEqual(len(rows), 4)
            notes = " ".join(e["n"] + e["t"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w39 = [e for e in catalog
               if e["w"] == 39 and e["r"] == "Cruces"]
        self.assertEqual(len(w39), 4)
        for e in w39:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#brecha-altura",
                       "#kelly-limite-agregado",
                       "#licencia-club",
                       "#clausula-rescision"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>44</option><option>45</option>"
                      "<option>46</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
