"""Ola 11: inflación/deflación Elo (mecánica), precio dinámico de
boletos (ilustrativo), comisiones del agente (metodología),
catálogo 77, glosario 53."""
import json
import os
import unittest

from crossover import agent_fees, elo_inflation, ticket_pricing

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloInflation(unittest.TestCase):
    def test_default_deflation_headlines(self):
        r = elo_inflation.analyze()
        self.assertAlmostEqual(r["drift_first_year"], -35.0, places=9)
        self.assertAlmostEqual(r["mean_after"], 1272.04, places=2)
        self.assertEqual(r["equilibrium_mean"], 1150.0)
        self.assertEqual(r["neutral_entrant"], 1850.0)
        self.assertAlmostEqual(r["injection_per_match"], 3.2, places=9)

    def test_identities(self):
        # Sin recambio no hay deriva; salidas débiles = inflación.
        self.assertEqual(elo_inflation.analyze(turnover=0)["mean_after"],
                         1500.0)
        self.assertGreater(
            elo_inflation.analyze(leaver_offset=-200)["drift_first_year"],
            0)
        # K asimétrico con rating calibrado inyecta cero.
        self.assertEqual(
            elo_inflation.analyze(true_p=0.5)["injection_per_match"], 0.0)
        # Regresión comprime sin mover el centro.
        r = elo_inflation.analyze()
        self.assertEqual((r["top_shrunk"], r["bottom_shrunk"]),
                         (2025.0, 1350.0))
        self.assertEqual(r["spread_after"], 675.0)
        with self.assertRaises(ValueError):
            elo_inflation.analyze(turnover=1.5)


class TestTicketPricing(unittest.TestCase):
    def test_default_clearing_headlines(self):
        r = ticket_pricing.analyze()
        self.assertEqual(r["sales"], 20000.0)
        self.assertEqual(r["turned_away"], 6000.0)
        self.assertEqual(r["revenue"], 1_000_000.0)
        self.assertAlmostEqual(r["clearing_price"], 60.31, places=2)
        self.assertAlmostEqual(r["clearing_revenue"], 1_206_113, delta=1)
        self.assertTrue(r["capacity_binds"])
        self.assertEqual(r["optimal_price"], r["clearing_price"])

    def test_overpricing_and_dynamic(self):
        r = ticket_pricing.analyze(price=80)
        self.assertAlmostEqual(r["sales"], 13465, delta=1)
        self.assertAlmostEqual(r["occupancy"], 0.673, places=3)
        self.assertLess(r["revenue"],
                        ticket_pricing.analyze()["clearing_revenue"])
        # Inventario escaso -> precio dinámico mayor que la referencia.
        self.assertAlmostEqual(ticket_pricing.dynamic_price(5000, 2000),
                               96.21, places=2)
        self.assertAlmostEqual(ticket_pricing.dynamic_price(2000, 2000),
                               50.0, places=9)
        with self.assertRaises(ValueError):
            ticket_pricing.analyze(elasticity=1.0)


class TestAgentFees(unittest.TestCase):
    def test_base_changes_recommendation(self):
        r = agent_fees.analyze()
        self.assertAlmostEqual(r["A"]["pv_expected"], 59.89, places=2)
        self.assertAlmostEqual(r["B"]["pv_expected"], 62.10, places=2)
        self.assertEqual(r["athlete_prefers"], "B")
        self.assertEqual(r["fee_nominal_prefers"], "A")
        self.assertEqual(r["fee_guaranteed_prefers"], "B")
        self.assertEqual(r["fee_pv_prefers"], "B")
        self.assertAlmostEqual(r["A"]["fee_on_nominal"], 3.0, places=9)
        self.assertAlmostEqual(r["B"]["fee_on_guaranteed"], 2.1, places=9)

    def test_identities(self):
        # Sin descuento y cobrando todo: PV = nominal.
        r = agent_fees.analyze(discount=0.0, p_paid=1.0)
        self.assertAlmostEqual(r["A"]["pv_expected"], 100.0, places=9)
        self.assertAlmostEqual(r["B"]["pv_expected"], 80.0, places=9)
        self.assertEqual(r["athlete_prefers"], "A")
        with self.assertRaises(ValueError):
            agent_fees.analyze(p_paid=1.2)


class TestCatalogWave11(unittest.TestCase):
    def test_wave11_entries_en_curso(self):
        with open(os.path.join(DOCS, "catalog.js"), encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        w11 = [e for e in catalog if e["w"] == 11]
        self.assertEqual(len(w11), 11)  # ola 12: hermanas reales x4+x4
        self.assertEqual({e["r"] for e in w11},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w11:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"), encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#inflacion-elo", "#boletos", "#agente"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>10</option><option>11</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
