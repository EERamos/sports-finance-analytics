"""Ola 9: opciones Elo hipotéticas (Bachelier), margen por mercado
(educación sin cuotas reales), equipo como portafolio de contratos
(método ilustrativo), catálogo 67, glosario 45."""
import json
import os
import unittest

from crossover import book_margin, contract_portfolio, elo_options

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloOptions(unittest.TestCase):
    def test_default_headlines(self):
        r = elo_options.analyze()  # 2249,6 citado, K=2300, sigma 35, 6m
        self.assertAlmostEqual(r["call"], 14.7, places=1)
        self.assertAlmostEqual(r["put"], 65.1, places=1)
        self.assertAlmostEqual(r["p_above_strike"], 0.278, places=3)
        self.assertAlmostEqual(r["sigma_t"], 85.7, places=1)
        self.assertEqual(r["futures_expected_payoff"], 0.0)

    def test_parity_and_atm(self):
        for kw in ({}, {"strike": 2000}, {"drift_monthly": 10},
                   {"sigma_monthly": 42, "months": 12}):
            r = elo_options.analyze(**kw)
            self.assertAlmostEqual(r["put"] - r["call"],
                                   kw.get("strike", 2300) - r["forward"],
                                   places=9)
        atm = elo_options.analyze(strike=2249.6)
        self.assertAlmostEqual(atm["call"], atm["put"], places=9)
        self.assertAlmostEqual(atm["p_above_strike"], 0.5, places=12)
        # ATM Bachelier: sigma_T / sqrt(2 pi)
        self.assertAlmostEqual(atm["call"], atm["sigma_t"] / (2 * 3.141592653589793) ** 0.5, places=9)

    def test_volatility_is_the_asset(self):
        lo = elo_options.analyze(sigma_monthly=31)
        hi = elo_options.analyze(sigma_monthly=42)
        self.assertLess(lo["call"], hi["call"])
        self.assertAlmostEqual(hi["call"], 20.7, places=1)
        self.assertGreater(elo_options.analyze(months=12)["call"],
                           elo_options.analyze()["call"])
        with self.assertRaises(ValueError):
            elo_options.analyze(sigma_monthly=0)


class TestBookMargin(unittest.TestCase):
    def test_default_and_futures(self):
        r = book_margin.analyze()
        self.assertAlmostEqual(r["overround"], 0.05, places=12)
        self.assertAlmostEqual(r["margin"], 0.0476, places=4)
        self.assertAlmostEqual(r["expected_loss_per_100"], 4.76, places=2)
        fut = book_margin.analyze(n_outcomes=20)
        self.assertAlmostEqual(fut["overround"], 0.50, places=12)
        self.assertAlmostEqual(fut["margin"], 1 / 3, places=12)
        # El favorito paga lo mismo: el costo extra es de los longshots.
        self.assertAlmostEqual(fut["favorite_odds"], r["favorite_odds"],
                               places=12)

    def test_board_examples_and_zero_shave(self):
        self.assertAlmostEqual(
            book_margin.overround_of(book_margin.EXAMPLES["dos_vias_191"]),
            0.0471, places=4)
        self.assertAlmostEqual(
            book_margin.overround_of(book_margin.EXAMPLES["tres_vias"]),
            0.0733, places=4)
        fair = book_margin.analyze(n_outcomes=20, shave_pp=0.0)
        self.assertEqual(fair["margin"], 0.0)
        self.assertEqual(fair["favorite_expected_return"], 0.0)


class TestContractPortfolio(unittest.TestCase):
    def test_default_headlines(self):
        r = contract_portfolio.analyze()
        self.assertEqual(r["payroll"], 173.0)
        self.assertEqual(r["committed_total"], 578.0)
        self.assertAlmostEqual(r["guaranteed_total"], 462.4, places=9)
        self.assertAlmostEqual(r["effective_contracts"], 7.25, places=2)
        self.assertAlmostEqual(r["top2_share"], 0.462, places=3)
        self.assertAlmostEqual(r["duration_years"], 3.34, places=2)
        self.assertAlmostEqual(r["flexibility_share"], 0.20, places=12)

    def test_equal_contracts_no_concentration(self):
        r = contract_portfolio.analyze(stars=0, rotation=0, young=10,
                                       young_salary=5, guaranteed_share=1.0)
        self.assertAlmostEqual(r["effective_contracts"], 10.0, places=9)
        self.assertEqual(r["flexibility_share"], 0.0)
        exp = contract_portfolio.analyze(young_years=1)
        self.assertGreater(exp["flexibility_share"], 0.20)
        self.assertLessEqual(exp["flexibility_share"], 1.0)


class TestCatalogWave9(unittest.TestCase):
    def test_wave9_entries_en_curso(self):
        with open(os.path.join(DOCS, "catalog.js"), encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG = ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        w9 = [e for e in catalog if e["w"] == 9]
        self.assertEqual(len(w9), 5)
        self.assertEqual({e["r"] for e in w9},
                         {"Finanzas", "Deporte", "Cruces"})
        for e in w9:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"), encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#elo-opciones", "#margen-mercado", "#contratos"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>9</option><option>10</option>", html)
        with open(os.path.join(DOCS, "glosario.html"), encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
