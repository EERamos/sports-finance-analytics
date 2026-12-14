"""Ola 40: brecha de ranking (ATP real), Kelly tramos con
comisiones (simulacion), escalador naming y tope comision
agente (ilustrativos), catalogo 405, glosario 227.
Integracion: finanzas 26 real CXIV-CXVII, deporte 46 real
176-179, deporte 47 real 180-183; finanzas 27 y deporte
48 genericas."""
import json
import os
import unittest

from crossover import (agent_commission_cap,
                       ensemble_rank_gap,
                       kelly_tier_fees,
                       naming_escalator)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestRankGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_rank_gap.analyze()
        self.assertEqual(a["label"],
                         "favorito ranking 4-8x mejor")
        self.assertEqual(a["rows"][1]["n"], 1811)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0506, places=6)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.188301, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        big = head[("favorito ranking 8x+ mejor",
                    "test 2022-2026")]
        worse = head[("favorito peor ranking",
                      "test 2022-2026")]
        self.assertEqual((big["n"], worse["n"]),
                         (1702, 2153))
        self.assertAlmostEqual(big["gap"], 0.0275,
                               places=6)
        self.assertAlmostEqual(worse["gap"], -0.0225,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_rank_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_rank_gap.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_rank_gap.REAL["headline"])

    def test_identities(self):
        e = ensemble_rank_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            absolute = [r for r in e.REAL["absolute"]
                        if r["period"] == period]
            self.assertEqual(len(signed), 6)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in absolute),
                             total)
            head = {r["label"]: r for r in e.REAL["headline"]
                    if r["period"] == period}
            # Brechas grandes replican en signo positivo.
            self.assertGreater(
                head["favorito ranking 4-8x mejor"]["gap"], 0)
            self.assertGreater(
                head["favorito ranking 8x+ mejor"]["gap"], 0)
        # Peor ranking NO replica: validacion +, test -.
        val = {r["label"]: r for r in e.REAL["headline"]
               if r["period"] == "validación 2018-2021"}
        test = {r["label"]: r for r in e.REAL["headline"]
                if r["period"] == "test 2022-2026"}
        self.assertGreater(
            val["favorito peor ranking"]["gap"], 0)
        self.assertLess(
            test["favorito peor ranking"]["gap"], 0)
        with self.assertRaises(ValueError):
            e.analyze(6)


class TestKellyTierFees(unittest.TestCase):
    def test_headlines(self):
        a = kelly_tier_fees.analyze()
        self.assertAlmostEqual(a["chosen"]["commission"],
                               0.03, places=9)
        self.assertAlmostEqual(a["chosen"]["f_star"], 0.086,
                               places=9)
        self.assertAlmostEqual(a["chosen"]["stake"], 86.0,
                               places=6)
        self.assertAlmostEqual(a["chosen"]["growth"],
                               0.002601, places=6)
        self.assertAlmostEqual(a["no_fee"]["f_star"], 0.10,
                               places=9)
        self.assertAlmostEqual(a["breakeven_commission"],
                               0.181818, places=6)
        self.assertAlmostEqual(a["cliff_1000"], 0.129739,
                               places=6)

    def test_identities(self):
        k = kelly_tier_fees
        a = k.analyze()
        # Mas bankroll/tramo mejor: f* y g suben en la escalera.
        stakes = [r["stake"] for r in a["ladder"]]
        self.assertEqual(stakes, sorted(stakes))
        self.assertLess(a["ladder"][1]["growth"],
                        a["chosen"]["growth"])
        self.assertLess(a["chosen"]["growth"],
                        a["ladder"][6]["growth"])
        self.assertLess(a["ladder"][6]["growth"],
                        a["no_fee"]["growth"])
        # Comision mortal: f* cero en el equilibrio.
        dead = k.optimal(10000.0,
                         commission=a["breakeven_commission"],
                         fixed=0.0)
        self.assertEqual(dead["f_star"], 0.0)
        with self.assertRaises(ValueError):
            k.analyze(bankroll=0.0)


class TestNamingEscalator(unittest.TestCase):
    def test_headlines(self):
        a = naming_escalator.analyze()
        self.assertAlmostEqual(a["expected_inflation"], 0.033,
                               places=9)
        self.assertAlmostEqual(a["expected_escalator"], 0.029,
                               places=9)
        self.assertAlmostEqual(a["pv_collared"], 131.285077,
                               places=6)
        self.assertAlmostEqual(a["pv_uncapped"], 135.412179,
                               places=6)
        self.assertAlmostEqual(a["pv_fixed_3"], 132.300448,
                               places=6)

    def test_identities(self):
        n = naming_escalator
        a = n.analyze()
        # Collar entre deflacion protegida e inflacion alta.
        self.assertLess(a["pv_collared"], a["pv_uncapped"])
        self.assertGreater(a["scenarios"][0]["pv_collared"],
                           a["scenarios"][0]["pv_uncapped"])
        self.assertLess(a["scenarios"][3]["pv_collared"],
                        a["scenarios"][3]["pv_uncapped"])
        pvs = [r["pv"] for r in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Sin collar (piso -1, techo 10): escalador = E[pi]
        # salvo el piso; con piso bajo la inflacion minima
        # y techo sobre la maxima, identidad exacta.
        self.assertAlmostEqual(
            n.expected_escalator(-0.02, 0.10),
            a["expected_inflation"], places=12)
        with self.assertRaises(ValueError):
            n.analyze(cap=0.005)


class TestAgentCommissionCap(unittest.TestCase):
    def test_headlines(self):
        a = agent_commission_cap.analyze()
        self.assertAlmostEqual(a["fee"], 1.5, places=9)
        self.assertAlmostEqual(a["effective_rate"], 0.0375,
                               places=9)
        self.assertAlmostEqual(a["fee_rate_cap"], 1.2,
                               places=9)
        self.assertAlmostEqual(a["fee_uncapped"], 2.4,
                               places=9)
        self.assertAlmostEqual(a["threshold"], 25.0,
                               places=9)

    def test_identities(self):
        c = agent_commission_cap
        a = c.analyze()
        fees = [r["fee_abs_cap"] for r in a["ladder"]]
        self.assertEqual(fees, sorted(fees))
        # Sobre el umbral: marginal cero, tasa efectiva cae.
        self.assertEqual(c.fee(40.0), c.fee(100.0))
        rates = [r["effective_rate"] for r in a["ladder"]]
        self.assertEqual(rates, sorted(rates, reverse=True))
        # Tope de tasa cruza al absoluto entre 40 y 60.
        self.assertLess(a["ladder"][4]["fee_rate_cap"],
                        a["ladder"][4]["fee_abs_cap"])
        self.assertGreater(a["ladder"][5]["fee_rate_cap"],
                           a["ladder"][5]["fee_abs_cap"])
        with self.assertRaises(ValueError):
            c.analyze(value=0.0)


class TestCatalogWave40(unittest.TestCase):
    def test_integration_and_wave40(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        for wave, repo, tokens in (
                (26, "Finanzas",
                 ("CXIV", "+0,1", "CXV", "10,82", "17,9",
                  "CXVI", "SKYY", "2,658", "WCLD", "1,768",
                  "CXVII", "QEMM", "1,805", "DGRE",
                  "1,827")),
                (46, "Deporte",
                 ("176", "37,66", "93,44", "177", "0,942",
                  "178", "4+", "2,37", "179", "0,372",
                  "0,353", "tempo")),
                (47, "Deporte",
                 ("180", "53,32", "0,0023", "181", "0,957",
                  "182", "3+", "1,64", "targets",
                  "183", "25,61", "17,88"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == repo]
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
        w40 = [e for e in catalog
               if e["w"] == 40 and e["r"] == "Cruces"]
        self.assertEqual(len(w40), 4)
        for e in w40:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#brecha-ranking",
                       "#kelly-tramos-comisiones",
                       "#naming-escalador",
                       "#tope-comision-agente"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>46</option><option>47</option>"
                      "<option>48</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
