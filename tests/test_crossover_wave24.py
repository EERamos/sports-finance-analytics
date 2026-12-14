"""Ola 24: desglose del gran ensamble por superficie/nivel
(ATP real), Kelly fraccional tabla de robustez (simulación),
arbitraje salarial de oferta final (ilustrativo), precio
dinámico de renovación de abonos (ilustrativo), catálogo
222, glosario 131. Integración: finanzas 17 y deporte
25-26 con títulos reales; finanzas 18-19 y deporte 27
genéricas."""
import json
import os
import unittest

from crossover import (ensemble_breakdown, kelly_fractional,
                       salary_arbitration,
                       season_ticket_renewal)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEnsembleBreakdown(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_breakdown.analyze(0)
        self.assertEqual(a["period"], "test 2022-2026")
        self.assertEqual(a["cut"], "superficie")
        hard, clay, grass = a["rows"]
        self.assertEqual((hard["n"], clay["n"], grass["n"]),
                         (6644, 3530, 1113))
        self.assertAlmostEqual(hard["gain_vs_elo"], 0.001960,
                               places=6)
        self.assertAlmostEqual(clay["gain_vs_sr"], 0.000224,
                               places=6)
        self.assertAlmostEqual(grass["gain_vs_sr"], -0.000165,
                               places=6)
        self.assertEqual(a["best_contribution"]["group"], "Hard")
        level = ensemble_breakdown.analyze(1)
        slam = [r for r in level["rows"]
                if r["group"] == "G"][0]
        self.assertEqual(slam["n"], 2002)
        self.assertAlmostEqual(slam["gain_vs_sr"], -0.000148,
                               places=6)
        self.assertEqual(level["worst_gain_vs_sr"]["group"],
                         "G")
        with open(os.path.join(DOCS, "data",
                               "ensemble_breakdown.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         ensemble_breakdown.REAL["rows"])
        self.assertEqual(
            exported["totals"]["test 2022-2026"]["n"], 11287)

    def test_contributions_reconcile(self):
        # Cada corte suma la ganancia agregada de la ola 22/23.
        for index, total in ((0, 0.001704), (1, 0.001704),
                             (2, 0.001987), (3, 0.001987)):
            a = ensemble_breakdown.analyze(index)
            self.assertAlmostEqual(
                sum(r["contribution_vs_elo"]
                    for r in a["rows"]), total, places=5)
            self.assertAlmostEqual(
                sum(r["share"] for r in a["rows"]), 1.0,
                places=3)
        # En test, gana vs Elo en las tres superficies.
        for row in ensemble_breakdown.analyze(0)["rows"]:
            self.assertGreater(row["gain_vs_elo"], 0.0)
        with self.assertRaises(ValueError):
            ensemble_breakdown.analyze(4)


class TestKellyFractional(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_fractional.analyze()
        self.assertAlmostEqual(a["f_full"], 0.10, places=12)
        self.assertLess(a["full"]["g_true"], 0.0)
        self.assertAlmostEqual(a["full"]["g_true"],
                               -0.001012, places=6)
        self.assertAlmostEqual(a["half"]["g_true"], 0.000750,
                               places=6)
        self.assertAlmostEqual(
            a["half"]["share_of_max_if_right"], 0.7493,
            places=4)
        self.assertAlmostEqual(
            a["quarter"]["share_of_max_if_right"], 0.4369,
            places=4)
        self.assertGreater(a["half"]["g_true"],
                           a["quarter"]["g_true"])

    def test_identities(self):
        # Sin error, completo es el máximo y g decrece en lambda.
        a = kelly_fractional.analyze(error=0.0)
        gs = [r["g_true"] for r in a["rows"]]
        self.assertEqual(gs, sorted(gs, reverse=True))
        self.assertAlmostEqual(a["full"]["share_of_max_true"],
                               1.0, places=12)
        # La tabla: a más error, peor g para cada lambda.
        table = kelly_fractional.analyze()["table"]
        for j in range(len(kelly_fractional.LAMBDAS)):
            col = [row["g_by_lambda"][j] for row in table]
            self.assertEqual(col, sorted(col, reverse=True))
        # SD proporcional a lambda (aprox. exacta a f chico).
        rows = kelly_fractional.analyze()["rows"]
        self.assertAlmostEqual(rows[2]["sd_true"] * 2,
                               rows[0]["sd_true"], delta=0.001)
        with self.assertRaises(ValueError):
            kelly_fractional.analyze(error=0.55)


class TestSalaryArbitration(unittest.TestCase):
    def test_default_headlines(self):
        a = salary_arbitration.analyze()
        self.assertAlmostEqual(a["eq_high"], 12.5066, places=4)
        self.assertAlmostEqual(a["eq_low"], 7.4934, places=4)
        self.assertAlmostEqual(a["expected"], 10.0, places=9)
        self.assertAlmostEqual(a["p_player"], 0.5, places=12)
        self.assertAlmostEqual(a["eq_sd"], 2.5066, places=4)
        # En equilibrio nadie mejora moviéndose (rejilla).
        self.assertAlmostEqual(a["best_high"], 12.51, places=9)
        self.assertAlmostEqual(a["best_low"], 7.49, places=9)

    def test_identities(self):
        # Brecha chica: cada parte mejora alejándose.
        narrow = salary_arbitration.analyze(gap_sigma=2.0)
        self.assertGreater(narrow["best_high"], 12.0)
        self.assertLess(narrow["best_low"], 8.0)
        self.assertGreater(narrow["best_high_expected"], 10.0)
        self.assertLess(narrow["best_low_expected"], 10.0)
        # Brecha enorme: cada parte mejora concediendo.
        wide = salary_arbitration.analyze(gap_sigma=5.0)
        self.assertLess(wide["best_high"], 15.0)
        self.assertGreater(wide["best_low"], 5.0)
        # Simétrico: esperado = mu a cualquier brecha; SD crece.
        sds = [r["sd_outcome"] for r in wide["ladder"]]
        self.assertEqual(sds, sorted(sds))
        for row in wide["ladder"]:
            self.assertAlmostEqual(row["expected"], 10.0,
                                   places=9)
        with self.assertRaises(ValueError):
            salary_arbitration.analyze(sigma=0.0)


class TestSeasonTicketRenewal(unittest.TestCase):
    def test_default_headlines(self):
        a = season_ticket_renewal.analyze()
        self.assertAlmostEqual(a["base"]["renewal"], 0.832,
                               places=12)
        self.assertAlmostEqual(a["base"]["pv_per_holder"],
                               2885.46, places=2)
        self.assertAlmostEqual(a["uniform"]["pv_per_holder"],
                               2771.86, places=2)
        self.assertAlmostEqual(a["dynamic"]["pv_per_holder"],
                               3029.67, places=2)
        self.assertAlmostEqual(a["dynamic"]["renewal"],
                               0.8351, places=4)
        # Uniforme: más ingreso año 1, menos PV que la base.
        self.assertGreater(a["uniform"]["revenue_per_holder"],
                           a["base"]["revenue_per_holder"])
        self.assertLess(a["uniform_pv_vs_base"], 0.0)
        self.assertGreater(a["dynamic_pv_gain"], 0.0)

    def test_identities(self):
        # Sin cambios, dinámico = uniforme = base.
        a = season_ticket_renewal.analyze(
            loyal_change=0.0, risk_change=0.0,
            uniform_change=0.0)
        self.assertAlmostEqual(a["dynamic"]["pv_per_holder"],
                               a["base"]["pv_per_holder"],
                               places=12)
        self.assertAlmostEqual(a["uniform"]["renewal"],
                               a["base"]["renewal"], places=12)
        # Renovar decrece en precio y crece en rendimiento.
        seg = season_ticket_renewal.SEGMENTS[1]
        self.assertGreater(
            season_ticket_renewal.renewal_prob(seg, 0.9),
            season_ticket_renewal.renewal_prob(seg, 1.1))
        self.assertGreater(
            season_ticket_renewal.renewal_prob(
                seg, 1.0, performance=0.5),
            season_ticket_renewal.renewal_prob(seg, 1.0))
        with self.assertRaises(ValueError):
            season_ticket_renewal.analyze(loyal_change=-1.0)


class TestCatalogWave24(unittest.TestCase):
    def test_integration_and_wave24(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin17 = [e for e in catalog
                 if e["w"] == 17 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin17), 4)
        notes = " ".join(e["n"] for e in fin17)
        for token in ("5,224", "0,558", "12,12", "−1,105",
                      "−62,4", "0,466"):
            self.assertIn(token, notes)
        for wave, tokens in (
                (25, ("66,3", "12,2", "0,936", "+0,404",
                      "0,198")),
                (26, ("0 tiros", "42,3", "0,888", "+0,042",
                      "6,06"))):
            rows = [e for e in catalog
                    if e["w"] == wave and e["r"] == "Deporte"]
            self.assertEqual(len(rows), 4)
            notes = " ".join(e["n"] for e in rows)
            for token in tokens:
                self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w24 = [e for e in catalog if e["w"] == 24]
        self.assertEqual(len(w24), 12)  # ola 37: finanzas 24 real CIV-CVII
        for e in w24:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#desglose-ensamble",
                       "#kelly-fraccional",
                       "#arbitraje-salarial",
                       "#renovacion-abonos"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'),
                                    2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>27</option><option>28</option>"
                      "<option>29</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
