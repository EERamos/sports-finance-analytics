"""Ola 23: incertidumbre del gran ensamble (ATP real,
bootstrap pareado), Kelly con retiros fijos (simulación),
agente libre como subasta de valor común (ilustrativo),
financiamiento público de estadio (ilustrativo), catálogo
205, glosario 125. Integración: deporte 24 con títulos
reales; finanzas 17 y deporte 25 genéricas."""
import json
import os
import unittest

from crossover import (ensemble_uncertainty, free_agent_auction,
                       kelly_withdrawals, stadium_financing)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEnsembleUncertainty(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_uncertainty.analyze()
        self.assertEqual(a["index"], 1)
        elo, sr = a["test_vs_elo"], a["test_vs_sr"]
        self.assertEqual(elo["n"], 11287)
        self.assertAlmostEqual(elo["gain"], 0.001704, places=6)
        self.assertGreater(elo["ci95"][0], 0.0)
        self.assertEqual(elo["p_gain_le_zero"], 0.0)
        self.assertAlmostEqual(sr["gain"], 0.000079, places=6)
        self.assertLess(sr["ci95"][0], 0.0)
        self.assertGreater(sr["ci95"][1], 0.0)
        self.assertAlmostEqual(sr["p_gain_le_zero"], 0.0458,
                               places=4)
        self.assertAlmostEqual(a["val_vs_sr"]["gain"], 0.000004,
                               places=6)
        self.assertGreater(a["val_vs_sr"]["p_gain_le_zero"], 0.4)
        with open(os.path.join(DOCS, "data",
                               "ensemble_uncertainty.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         ensemble_uncertainty.REAL["rows"])
        self.assertEqual(exported["bootstrap"]["b"], 5000)

    def test_bootstrap_identities(self):
        # Diferencia constante: el bootstrap colapsa en ella.
        b = ensemble_uncertainty.bootstrap_gain([0.001] * 50,
                                                b=200)
        self.assertAlmostEqual(b["gain"], 0.001, places=12)
        self.assertEqual(b["ci95"], [0.001, 0.001])
        self.assertEqual(b["p_gain_le_zero"], 0.0)
        c = ensemble_uncertainty.bootstrap_gain([-0.001] * 50,
                                                b=200)
        self.assertEqual(c["p_gain_le_zero"], 1.0)
        # IC anidados: 90 dentro de 95 dentro de 99.
        for row in ensemble_uncertainty.REAL["rows"]:
            self.assertLessEqual(row["ci99"][0], row["ci95"][0])
            self.assertLessEqual(row["ci95"][0], row["ci90"][0])
            self.assertLessEqual(row["ci90"][1], row["ci95"][1])
            self.assertLessEqual(row["ci95"][1], row["ci99"][1])
        with self.assertRaises(ValueError):
            ensemble_uncertainty.analyze(4)
        with self.assertRaises(ValueError):
            ensemble_uncertainty.bootstrap_gain([])


class TestKellyWithdrawals(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_withdrawals.analyze()
        self.assertEqual(a["base"]["ruin_prob"], 0.0)
        self.assertAlmostEqual(a["main"]["ruin_prob"], 0.017,
                               places=4)
        self.assertAlmostEqual(a["main"]["median_final"],
                               17568.40, places=2)
        self.assertAlmostEqual(a["base"]["median_final"],
                               24305.32, places=2)
        self.assertLess(a["main"]["median_total"],
                        a["base"]["median_final"])
        self.assertAlmostEqual(a["kelly_full"], 0.10, places=12)

    def test_identities(self):
        # Sin retiro: la principal ES la base pareada.
        a = kelly_withdrawals.analyze(withdrawal=0.0)
        self.assertEqual(a["main"], a["base"])
        # Ruina no decreciente y mediana no creciente en W.
        ladder = kelly_withdrawals.analyze()["ladder"]
        ruins = [r["ruin_prob"] for r in ladder]
        medians = [r["median_final"] for r in ladder]
        self.assertEqual(ruins, sorted(ruins))
        self.assertEqual(medians, sorted(medians, reverse=True))
        self.assertGreater(ladder[-1]["ruin_prob"], 0.10)
        # f=0: solo salen los 9 retiros, determinista.
        z = kelly_withdrawals.simulate(f=0.0, withdrawal=500.0)
        self.assertEqual(z["median_final"], 5500.0)
        self.assertEqual(z["ruin_prob"], 0.0)
        with self.assertRaises(ValueError):
            kelly_withdrawals.simulate(f=1.0)


class TestFreeAgentAuction(unittest.TestCase):
    def test_default_headlines(self):
        a = free_agent_auction.analyze()
        self.assertAlmostEqual(a["main"]["p_win"], 0.163,
                               places=3)
        self.assertAlmostEqual(a["main"]["mean_profit_if_win"],
                               -2.8278, places=4)
        self.assertAlmostEqual(a["main"]["total_if_win"],
                               -14.139, places=3)
        self.assertLess(a["main"]["expected_profit"], 0.0)
        self.assertAlmostEqual(a["best_shade"], 4.0, places=12)
        self.assertLess(a["best_p_win"], 0.01)

    def test_identities(self):
        a = free_agent_auction.analyze()
        # Sombrear más: gana menos, esperanza no decreciente.
        ladder = a["ladder"]
        p_wins = [r["p_win"] for r in ladder]
        exps = [r["expected_profit"] for r in ladder]
        self.assertEqual(p_wins, sorted(p_wins, reverse=True))
        self.assertEqual(exps, sorted(exps))
        # Más postores: maldición condicional más profunda.
        few = free_agent_auction.analyze(n_bidders=2)
        many = free_agent_auction.analyze(n_bidders=10)
        self.assertLess(many["main"]["mean_profit_if_win"],
                        few["main"]["mean_profit_if_win"])
        self.assertGreater(few["main"]["p_win"],
                           many["main"]["p_win"])
        with self.assertRaises(ValueError):
            free_agent_auction.analyze(n_bidders=1)


class TestStadiumFinancing(unittest.TestCase):
    def test_default_headlines(self):
        a = stadium_financing.analyze()
        self.assertAlmostEqual(a["pv_benefit"], 286.9129,
                               places=4)
        self.assertAlmostEqual(a["npv"], -13.0871, places=4)
        self.assertAlmostEqual(a["breakeven_benefit"], 15.6842,
                               places=4)
        self.assertAlmostEqual(a["public_share"], 0.6, places=12)
        npvs = [r["npv"] for r in a["ladder"]]
        self.assertGreater(npvs[0], 0.0)
        self.assertLess(npvs[-1], 0.0)

    def test_identities(self):
        a = stadium_financing.analyze()
        # En el beneficio de equilibrio, VPN = 0 exacto.
        b = stadium_financing.analyze(
            benefit=a["breakeven_benefit"])
        self.assertAlmostEqual(b["npv"], 0.0, places=9)
        # Sin aporte público, VPN = PV de beneficios.
        c = stadium_financing.analyze(public=0.0)
        self.assertAlmostEqual(c["npv"], c["pv_benefit"],
                               places=12)
        # VPN decreciente en la tasa de descuento.
        npvs = [r["npv"] for r in a["ladder"]]
        self.assertEqual(npvs, sorted(npvs, reverse=True))
        with self.assertRaises(ValueError):
            stadium_financing.analyze(public=-1.0)


class TestCatalogWave23(unittest.TestCase):
    def test_integration_and_wave23(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        sp24 = [e for e in catalog
                if e["w"] == 24 and e["r"] == "Deporte"]
        self.assertEqual(len(sp24), 4)
        notes = " ".join(e["n"] for e in sp24)
        for token in ("0,150", "0,562", "+0,036", "3,86"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w23 = [e for e in catalog if e["w"] == 23]
        self.assertEqual(len(w23), 12)  # ola 34: finanzas 23 real (4)
        for e in w23:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#incertidumbre-ensamble",
                       "#kelly-retiros",
                       "#agente-libre-subasta",
                       "#financiamiento-estadio"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'),
                                    2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>23</option><option>24</option>"
                      "<option>25</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
