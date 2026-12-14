"""Ola 26: recalibración del ensamble (ATP real, a de
validación confirmado en test), Kelly con fichas
(simulación), umbral de impuesto de lujo (ilustrativo),
amortización PSL (ilustrativo), catálogo 261, glosario
143. Integración: finanzas 19 y deporte 29 con títulos
reales; finanzas 20 y deporte 30 genéricas."""
import json
import os
import unittest

from crossover import (ensemble_recalibration,
                       kelly_chip_rounding,
                       luxury_tax_threshold,
                       psl_amortization)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEnsembleRecalibration(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_recalibration.analyze(0)
        self.assertEqual(a["period"], "test 2022-2026")
        self.assertAlmostEqual(a["chosen_a"], 1.15, places=9)
        self.assertEqual(a["n"], 11287)
        self.assertAlmostEqual(a["before"]["brier"], 0.21385,
                               places=5)
        self.assertAlmostEqual(a["after"]["brier"], 0.21366,
                               places=5)
        self.assertAlmostEqual(a["after"]["log_loss"], 0.61467,
                               places=5)
        self.assertAlmostEqual(a["before"]["ece_bins"], 0.01535,
                               places=5)
        self.assertAlmostEqual(a["after"]["ece_bins"], 0.01182,
                               places=5)
        # Exactitud intacta: recalibrar es monótono.
        self.assertAlmostEqual(a["before"]["accuracy"],
                               a["after"]["accuracy"], places=9)
        self.assertEqual(a["strong_before"]["n"], 830)
        self.assertAlmostEqual(a["strong_before"]["gap"], 0.0482,
                               places=4)
        self.assertEqual(a["strong_after"]["n"], 1171)
        self.assertAlmostEqual(a["strong_after"]["gap"], 0.0121,
                               places=4)
        with open(os.path.join(DOCS, "data",
                               "ensemble_recalibration.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertAlmostEqual(exported["chosen_a"], 1.15,
                               places=9)
        self.assertEqual(exported["periods"],
                         ensemble_recalibration.REAL["periods"])
        self.assertEqual(exported["ladder"],
                         ensemble_recalibration.REAL["ladder"])

    def test_validation_choice_and_identities(self):
        # a se eligió en validación: su log-loss de
        # validación es el mínimo de la escalera declarada
        # y mejora el test sin haberlo mirado.
        ladder = ensemble_recalibration.REAL["ladder"]
        best_val = min(ladder, key=lambda r: r["val_log_loss"])
        self.assertAlmostEqual(best_val["a"], 1.15, places=9)
        val = ensemble_recalibration.analyze(1)
        self.assertEqual(val["period"], "validación 2018-2021")
        self.assertLess(val["after"]["log_loss"],
                        val["before"]["log_loss"])
        a = ensemble_recalibration.analyze(0)
        self.assertLess(a["after"]["brier"],
                        a["before"]["brier"])
        self.assertLess(a["after"]["ece_bins"],
                        a["before"]["ece_bins"])
        # Simetría e identidad del mapa.
        r = ensemble_recalibration.recalibrate
        self.assertAlmostEqual(r(0.65, 1.0), 0.65, places=12)
        self.assertAlmostEqual(r(0.65, 1.15) + r(0.35, 1.15),
                               1.0, places=12)
        self.assertGreater(r(0.65, 1.15), 0.65)
        self.assertLess(r(0.35, 1.15), 0.35)
        for index in (0, 1):
            block = ensemble_recalibration.analyze(index)
            self.assertEqual(
                sum(row["n"] for row in block["bins_after"]),
                block["n"])
        with self.assertRaises(ValueError):
            ensemble_recalibration.analyze(2)


class TestKellyChipRounding(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_chip_rounding.analyze()
        self.assertAlmostEqual(a["stake_exact"], 85.0, places=9)
        self.assertAlmostEqual(a["main"]["stake"], 75.0,
                               places=9)
        self.assertAlmostEqual(a["main"]["retained"], 0.9861,
                               places=4)
        self.assertAlmostEqual(
            a["policies"]["up"]["stake"], 100.0, places=9)
        self.assertAlmostEqual(
            a["policies"]["up"]["retained"], 0.9685, places=4)
        self.assertTrue(a["down_beats_up"])
        self.assertAlmostEqual(a["max_rel_error"], 0.1471,
                               places=4)

    def test_identities(self):
        # Ficha de $1 con stake entero: sin pérdida.
        a = kelly_chip_rounding.analyze(chip=1.0)
        self.assertAlmostEqual(a["main"]["retained"], 1.0,
                               places=9)
        # Mitad hacia arriba, declarado.
        self.assertEqual(
            kelly_chip_rounding.round_chip(85.0, 10.0,
                                           "nearest"), 90.0)
        # Bankroll grande: la granularidad se desvanece.
        big = kelly_chip_rounding.analyze(bankroll=85000.0)
        self.assertGreater(big["main"]["retained"], 0.999)
        self.assertLess(big["max_rel_error"],
                        a["max_rel_error"])
        with self.assertRaises(ValueError):
            kelly_chip_rounding.analyze(chip=0.0)


class TestLuxuryTaxThreshold(unittest.TestCase):
    def test_default_headlines(self):
        a = luxury_tax_threshold.analyze()
        self.assertAlmostEqual(a["cap_per_team"], 166.6667,
                               places=4)
        self.assertAlmostEqual(a["threshold"], 200.0, places=9)
        self.assertAlmostEqual(a["main"]["tax"], 71.25,
                               places=9)
        self.assertAlmostEqual(a["main"]["total_cost"], 301.25,
                               places=9)
        self.assertAlmostEqual(a["main"]["marginal_cost"], 4.25,
                               places=9)
        self.assertAlmostEqual(a["pool"], 427.5, places=9)
        self.assertAlmostEqual(
            a["rebate_per_nontaxpayer"], 17.8125, places=4)
        self.assertAlmostEqual(a["years_to_comply"], 2.8646,
                               places=4)

    def test_identities(self):
        # Bajo el umbral no hay impuesto ni costo marginal.
        under = luxury_tax_threshold.analyze(payroll=180.0)
        self.assertAlmostEqual(under["main"]["tax"], 0.0,
                               places=12)
        self.assertAlmostEqual(under["main"]["marginal_cost"],
                               1.0, places=12)
        self.assertAlmostEqual(under["years_to_comply"], 0.0,
                               places=12)
        # Impuesto y total crecen con la nómina.
        taxes = [r["tax"] for r in
                 luxury_tax_threshold.analyze()["ladder"]]
        self.assertEqual(taxes, sorted(taxes))
        # El umbral nace del reparto: más parte, más umbral.
        richer = luxury_tax_threshold.analyze(share=0.55)
        self.assertGreater(richer["threshold"],
                           luxury_tax_threshold.analyze()
                           ["threshold"])
        with self.assertRaises(ValueError):
            luxury_tax_threshold.analyze(share=1.0)


class TestPslAmortization(unittest.TestCase):
    def test_default_headlines(self):
        a = psl_amortization.analyze()
        self.assertAlmostEqual(a["main"]["straight_line"],
                               833.3333, places=4)
        self.assertAlmostEqual(a["main"]["equivalent_annual"],
                               1626.2859, places=4)
        self.assertAlmostEqual(a["pv_total"], 68838.62,
                               places=2)
        self.assertAlmostEqual(a["cost_per_game_year1"],
                               362.6286, places=4)
        self.assertAlmostEqual(a["eac_holding"], 1250.0,
                               places=6)
        self.assertAlmostEqual(a["breakeven_resale"],
                               40722.3657, places=4)
        self.assertAlmostEqual(a["loan_payment"], 3725.7372,
                               places=4)

    def test_identities(self):
        # A tasa cero, equivalente = línea recta.
        free = psl_amortization.analyze(rate=0.0)
        self.assertAlmostEqual(
            free["main"]["equivalent_annual"],
            free["main"]["straight_line"], places=9)
        # Plazo más largo, costo anual menor pero sobre la
        # línea recta si la tasa es positiva.
        ladder = psl_amortization.analyze()["ladder"]
        eacs = [r["equivalent_annual"] for r in ladder]
        self.assertEqual(eacs, sorted(eacs, reverse=True))
        for row in ladder:
            self.assertGreater(row["equivalent_annual"],
                               row["straight_line"])
        # Revender al breakeven deja costo neto cero.
        be = psl_amortization.analyze(
            resale_price=a_breakeven())
        self.assertAlmostEqual(be["net_pv_resale"], 0.0,
                               places=6)
        with self.assertRaises(ValueError):
            psl_amortization.analyze(games=0)


def a_breakeven():
    return psl_amortization.analyze()["breakeven_resale"]


class TestCatalogWave26(unittest.TestCase):
    def test_integration_and_wave26(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        for wave, repo, tokens in (
                (19, "Finanzas", ("−0,422", "7,2", "67,5",
                                  "estable", "1,809", "13,44",
                                  "14,38")),
                (29, "Deporte", ("69", "85,7", "paridad",
                                 "+0,230", "−1,15"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(rows), 4)
            notes = " ".join(e["n"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w26 = [e for e in catalog if e["w"] == 26]
        self.assertEqual(len(w26), 12)
        for e in w26:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#recalibracion-ensamble",
                       "#kelly-fichas",
                       "#impuesto-lujo-umbral",
                       "#psl-amortizacion"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>28</option><option>29</option>"
                      "<option>30</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
