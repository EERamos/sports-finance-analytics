"""Ola 38: brecha de edad (ATP real), Kelly parada
(simulacion), suite lease y cesion con obligacion
(ilustrativos), catalogo 389, glosario 221. Integracion:
finanzas 25 real CIX-CXII, deporte 43 real 164-167;
finanzas 26 y deporte 44 genericas."""
import json
import os
import unittest

from crossover import (ensemble_age_gap,
                       kelly_stopping_floor,
                       loan_obligation, suite_lease)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestAgeGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_age_gap.analyze()
        self.assertEqual(a["label"],
                         "favorito 6-9 años más viejo")
        self.assertEqual(a["rows"][1]["n"], 799)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               -0.0622, places=6)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.231943, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        old = head[("favorito 4+ años más viejo",
                    "test 2022-2026")]
        young = head[("favorito 4+ años más joven",
                      "test 2022-2026")]
        self.assertEqual((old["n"], young["n"]),
                         (2543, 3044))
        self.assertAlmostEqual(old["gap"], -0.0453,
                               places=6)
        self.assertAlmostEqual(young["gap"], 0.0512,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_age_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_age_gap.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_age_gap.REAL["headline"])

    def test_identities(self):
        e = ensemble_age_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            absolute = [r for r in e.REAL["absolute"]
                        if r["period"] == period]
            self.assertEqual(len(signed), 10)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in absolute),
                             total)
            head = {r["label"]: r for r in e.REAL["headline"]
                    if r["period"] == period}
            # El signo replica en ambos periodos.
            self.assertLess(
                head["favorito 4+ años más viejo"]["gap"], 0)
            self.assertGreater(
                head["favorito 4+ años más joven"]["gap"], 0)
            self.assertLess(
                head["favorito 4+ años más joven"]["brier"],
                head["favorito 4+ años más viejo"]["brier"])
        # Magnitud test plana frente al titular firmado.
        abs_test = [abs(r["gap"]) for r in e.REAL["absolute"]
                    if r["period"] == "test 2022-2026"]
        self.assertLess(max(abs_test), 0.02)
        with self.assertRaises(ValueError):
            e.analyze(10)


class TestKellyStoppingFloor(unittest.TestCase):
    def test_headlines(self):
        a = kelly_stopping_floor.analyze()
        self.assertAlmostEqual(a["base"]["stop_prob"],
                               0.079353, places=6)
        self.assertAlmostEqual(a["base"]["mean_stop_bet"],
                               99.9955, places=4)
        self.assertAlmostEqual(
            a["base"]["finish_above_prob"], 0.837385,
            places=6)
        self.assertEqual(
            [r["bankroll"] for r in a["min_bankrolls"]],
            [1130.0, 1630.0, 2590.0])
        self.assertAlmostEqual(
            a["ladder_f"][2]["stop_prob"], 0.382103,
            places=6)
        self.assertAlmostEqual(
            a["ladder_f"][0]["stop_prob"], 0.002194,
            places=6)

    def test_identities(self):
        k = kelly_stopping_floor
        a = k.analyze()
        stops = [r["stop_prob"] for r in a["ladder"]]
        self.assertEqual(stops, sorted(stops, reverse=True))
        fstops = [r["stop_prob"] for r in a["ladder_f"]]
        self.assertEqual(fstops, sorted(fstops))
        for row in a["ladder"]:
            self.assertAlmostEqual(
                row["stop_prob"] + row["survive_prob"], 1.0,
                places=9)
        # El minimo cumple el objetivo y $10 menos no.
        for target, bank in ((0.05, 1130.0),
                             (0.01, 1630.0),
                             (0.001, 2590.0)):
            self.assertLessEqual(
                k.stopping(bank)["stop_prob"], target)
            self.assertGreater(
                k.stopping(bank - 10.0)["stop_prob"], target)
        with self.assertRaises(ValueError):
            k.stopping(500.0)


class TestSuiteLease(unittest.TestCase):
    def test_headlines(self):
        a = suite_lease.analyze()
        self.assertAlmostEqual(a["breakeven_used"],
                               25.230769, places=6)
        self.assertEqual(a["rent_cost"], 195000.0)
        self.assertEqual(a["saving_lease"], 31000.0)
        self.assertAlmostEqual(a["breakeven_used_resale"],
                               18.222222, places=6)
        self.assertEqual(a["lease_net_resale"], 142000.0)
        self.assertAlmostEqual(a["pv_lease_3y"],
                               478206.84, places=2)
        self.assertAlmostEqual(a["pv_rent_3y"],
                               579498.49, places=2)

    def test_identities(self):
        s = suite_lease
        # 25 usos renta gana; 26 arrendar gana.
        self.assertLess(s.analyze(25)["saving_lease"], 0)
        self.assertGreater(s.analyze(26)["saving_lease"], 0)
        self.assertEqual(s.analyze(20)["saving_lease"],
                         -34000.0)
        self.assertLess(s.analyze()["pv_lease_3y"],
                        s.analyze()["pv_rent_3y"])
        savings = [r["saving_lease"]
                   for r in s.analyze()["ladder"]]
        self.assertEqual(savings, sorted(savings))
        with self.assertRaises(ValueError):
            s.analyze(42)


class TestLoanObligation(unittest.TestCase):
    def test_headlines(self):
        a = loan_obligation.analyze()
        self.assertAlmostEqual(a["pv_cost"], 19.142857,
                               places=6)
        self.assertAlmostEqual(a["fair_fee"], 2.857143,
                               places=6)
        self.assertAlmostEqual(a["gain_vs_today"],
                               0.857143, places=6)
        self.assertAlmostEqual(a["expected_overpay_pv"],
                               3.809524, places=6)
        self.assertAlmostEqual(a["net_pv"], 1.047619,
                               places=6)
        self.assertAlmostEqual(a["option_net_pv"],
                               4.857143, places=6)
        self.assertAlmostEqual(a["breakeven_star_prob"],
                               0.153191, places=6)

    def test_identities(self):
        loan = loan_obligation
        a = loan.analyze()
        # Obligacion = opcion gemela - sobrepago esperado.
        self.assertAlmostEqual(
            a["option_net_pv"] - a["net_pv"],
            a["expected_overpay_pv"], places=9)
        # Cuota justa: ganancia cero contra comprar hoy.
        fair = loan.analyze(fee=a["fair_fee"])
        self.assertAlmostEqual(fair["gain_vs_today"], 0.0,
                               places=9)
        overpays = [r["expected_overpay_pv"]
                    for r in a["ladder"]]
        self.assertEqual(overpays, sorted(overpays))
        self.assertEqual(
            [r["name"] for r in a["scenarios"]
             if r["overpay"] > 0], ["fracaso"])
        with self.assertRaises(ValueError):
            loan.analyze(obligation=0.0)


class TestCatalogWave38(unittest.TestCase):
    def test_integration_and_wave38(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin = [e for e in catalog
               if e["w"] == 25 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin)
        for token in ("CIX", "−7,2", "39", "CX", "17,9",
                      "CXI", "CIBR", "5,357", "HACK",
                      "4,397", "CXII", "IQLT", "2,517",
                      "VIGI", "2,320", "VEA", "2,553"):
            self.assertIn(token, notes)
        sp = [e for e in catalog
              if e["w"] == 43 and e["r"] == "Deporte"]
        self.assertEqual(len(sp), 4)
        notes = " ".join(e["n"] + e["t"] for e in sp)
        for token in ("164", "254", "31,89", "3,75",
                      "165", "36,66", "36,21", "166",
                      "45+", "0,029", "167", "Q4", "0,339"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w38 = [e for e in catalog
               if e["w"] == 38 and e["r"] == "Cruces"]
        self.assertEqual(len(w38), 4)
        for e in w38:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#brecha-edad", "#kelly-parada",
                       "#suite-arrendamiento",
                       "#cesion-obligacion"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>42</option><option>43</option>"
                      "<option>44</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
