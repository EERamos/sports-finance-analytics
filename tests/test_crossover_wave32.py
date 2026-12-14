"""Ola 32: superficie x brecha (ATP real), Kelly con saltos
(simulación), banda de reventa y make-good (ilustrativos),
catálogo 313, glosario 179. Integración: finanzas 22 con
títulos reales; deporte 37 y finanzas 23 genéricas."""
import json
import math
import os
import unittest

from crossover import (ensemble_surface_gap, kelly_jump_risk,
                       resale_band, sponsorship_makegood)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_gap.analyze()
        row = a["row"]
        self.assertEqual((row["surface"], row["bin"]),
                         ("Grass", "100–200"))
        self.assertEqual(row["n"], 309)
        self.assertAlmostEqual(row["gain_brier"], -0.004285,
                               places=6)
        self.assertAlmostEqual(row["fav_win_rate"], 0.7476,
                               places=4)
        self.assertAlmostEqual(row["mean_p_fav"], 0.6815,
                               places=4)
        clay = a["rows"][5]
        self.assertEqual((clay["surface"], clay["n"]),
                         ("Clay", 558))
        self.assertAlmostEqual(clay["gain_brier"], -0.001954,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_surface_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["rows"],
                         ensemble_surface_gap.REAL["rows"])
        self.assertEqual(exported["totals"],
                         ensemble_surface_gap.REAL["totals"])

    def test_identities(self):
        # Celdas cubren ambos periodos; dura gana en las seis,
        # 0-100 gana en las tres superficies, hierba 100-200
        # y arcilla 200+ pierden en ambos periodos.
        rows = ensemble_surface_gap.REAL["rows"]
        for period, total in (("test 2022-2026", 11287),
                              ("validación 2018-2021", 8445)):
            sel = [r for r in rows if r["period"] == period]
            self.assertEqual(len(sel), 9)
            self.assertEqual(sum(r["n"] for r in sel), total)
            by = {(r["surface"], r["bin"]): r for r in sel}
            for b in ("0–100", "100–200", "200+"):
                self.assertGreater(
                    by[("Hard", b)]["gain_brier"], 0)
            for surf in ("Hard", "Clay", "Grass"):
                self.assertGreater(
                    by[(surf, "0–100")]["gain_brier"], 0)
            self.assertLess(
                by[("Grass", "100–200")]["gain_brier"], 0)
            self.assertLess(
                by[("Clay", "200+")]["gain_brier"], 0)
        with self.assertRaises(ValueError):
            ensemble_surface_gap.analyze(9)


class TestKellyJumpRisk(unittest.TestCase):
    def test_headlines(self):
        a = kelly_jump_risk.analyze()
        self.assertAlmostEqual(a["f_naive"], 2.0, places=9)
        self.assertAlmostEqual(a["f_star"], 0.950728, places=6)
        self.assertAlmostEqual(a["growth_star"], 0.024403,
                               places=6)
        self.assertAlmostEqual(a["growth_naive"], -0.011629,
                               places=6)
        self.assertAlmostEqual(a["wealth_after_jump_star"],
                               0.714782, places=6)
        ladder = {r["lam"]: r for r in a["ladder"]}
        self.assertAlmostEqual(ladder[0.20]["f_star"],
                               1.0 / 3.0, places=9)
        self.assertEqual(ladder[0.30]["f_star"], 0.0)

    def test_identities(self):
        k = kelly_jump_risk
        # lambda=0: Merton puro; derivada cero en f*; f* cae
        # con lambda; desde mu/|J| no se apuesta; ruina en
        # f=1/|J|.
        self.assertAlmostEqual(k.optimal_f(0.0), 2.0, places=9)
        for lam in (0.05, 0.10, 0.20):
            self.assertAlmostEqual(
                k.derivative(k.optimal_f(lam), lam), 0.0,
                places=9)
        fs = [r["f_star"] for r in k.analyze()["ladder"]]
        self.assertEqual(fs, sorted(fs, reverse=True))
        self.assertEqual(k.optimal_f(k.MU / abs(k.JUMP)), 0.0)
        self.assertEqual(k.growth(1.0 / abs(k.JUMP), 0.10),
                         float("-inf"))
        with self.assertRaises(ValueError):
            k.optimal_f(-0.1)


class TestResaleBand(unittest.TestCase):
    def test_headlines(self):
        a = resale_band.analyze()
        self.assertAlmostEqual(a["floor"], 40.0, places=9)
        self.assertAlmostEqual(a["cap"], 120.0, places=9)
        self.assertAlmostEqual(a["seller_ev"], 95.0, places=9)
        self.assertAlmostEqual(a["static_seller_ev"], 60.0,
                               places=9)
        self.assertAlmostEqual(a["buyer_ev"], 20.0, places=9)
        self.assertAlmostEqual(a["trade_prob"], 1.0, places=9)
        self.assertAlmostEqual(a["cap_transfer_high"], 40.0,
                               places=9)
        self.assertAlmostEqual(a["uncapped_seller_ev"], 115.0,
                               places=9)

    def test_identities(self):
        r = resale_band
        # Piso dinámico: facial a 30 días, 40 % a 0, cruza el
        # valor bajo supuesto ($70) a los 15 días; vendedor +
        # comprador = valor esperado cuando siempre vende.
        self.assertAlmostEqual(r.dynamic_floor(30), 100.0,
                               places=9)
        self.assertAlmostEqual(r.dynamic_floor(15), 70.0,
                               places=9)
        self.assertAlmostEqual(r.dynamic_floor(0), 40.0,
                               places=9)
        a = r.analyze()
        expected_value = sum(p * v for p, v in r.STATES)
        self.assertAlmostEqual(
            a["seller_ev"] + a["buyer_ev"], expected_value,
            places=9)
        evs = [x["seller_ev"] for x in a["ladder"]]
        self.assertEqual(evs, sorted(evs))
        with self.assertRaises(ValueError):
            r.analyze(31)


class TestSponsorshipMakegood(unittest.TestCase):
    def test_headlines(self):
        a = sponsorship_makegood.analyze()
        self.assertAlmostEqual(a["rebate"], 3.0, places=9)
        self.assertAlmostEqual(a["shortfall"], 60.0, places=9)
        self.assertAlmostEqual(a["in_kind_cost"], 1.2,
                               places=9)
        self.assertAlmostEqual(a["expected_rebate"], 0.90,
                               places=9)
        self.assertAlmostEqual(a["expected_in_kind"], 0.36,
                               places=9)
        self.assertAlmostEqual(a["expected_fee_retained"],
                               9.10, places=9)
        self.assertAlmostEqual(
            a["effective_cpm_no_clause"], 71.428571, places=6)

    def test_identities(self):
        s = sponsorship_makegood
        # Sin faltante no hay rebate; rebate + retenido = fee
        # en cada estado; en especie = oportunidad x rebate;
        # probabilidades supuestas suman 1.
        self.assertEqual(s.rebate(s.GUARANTEE), 0.0)
        self.assertEqual(s.rebate(260.0), 0.0)
        self.assertAlmostEqual(
            sum(p for p, _ in s.STATES), 1.0, places=12)
        for _, aud in s.STATES:
            self.assertAlmostEqual(
                s.in_kind_cost(aud),
                s.OPPORTUNITY * s.rebate(aud), places=12)
        rebates = [x["rebate"] for x in s.analyze()["ladder"]]
        self.assertEqual(rebates, sorted(rebates, reverse=True))
        with self.assertRaises(ValueError):
            s.analyze(-1)


class TestCatalogWave32(unittest.TestCase):
    def test_integration_and_wave32(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 22 and e["r"] == "Finanzas"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("XCIV", "5,365k", "1,567k", "XCV",
                      "6/8", "3 %", "97,5", "XCVI", "PAVE",
                      "3.776x", "IGF", "2.07x", "XCVII",
                      "MTUM", "5.573x", "QUAL", "5.262x",
                      "SPY", "5.431x"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"), (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w32 = [e for e in catalog
               if e["w"] == 32 and e["r"] == "Cruces"]
        self.assertEqual(len(w32), 4)
        for e in w32:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-brecha", "#kelly-saltos",
                       "#banda-reventa", "#make-good"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>35</option><option>36</option>"
                      "<option>37</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
