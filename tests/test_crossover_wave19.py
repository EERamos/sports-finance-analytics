"""Ola 19: calibración Platt/isotónica sobre el Elo final (ATP
real fuera de muestra, nulo honesto), Kelly con límite de
stake (simulación), formato 2-3-2 exacto (hipotético), opción
del jugador Black-Scholes (ilustrativo), catálogo 161,
glosario 101. Integración: deporte 19 con títulos reales;
finanzas 15 y deporte 20 genéricas."""
import json
import os
import unittest

from crossover import (elo_calibration, kelly_limits,
                       player_option, series_format)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEloCalibration(unittest.TestCase):
    def test_real_table_and_export(self):
        a = elo_calibration.analyze(2)
        self.assertEqual(a["best_validation"]["method"],
                         "isotónica (validación)")
        self.assertEqual(a["best_test"]["method"],
                         "cruda (ola 18)")
        self.assertAlmostEqual(a["raw"]["test_brier"], 0.21559,
                               places=5)
        self.assertAlmostEqual(a["raw"]["test_ece"], 0.00557,
                               places=5)
        self.assertAlmostEqual(a["platt"]["a"], 1.03221, places=5)
        self.assertEqual(a["isotonic_blocks"], 51)
        self.assertAlmostEqual(a["test_brier_delta"], 0.00033,
                               places=5)
        self.assertAlmostEqual(a["test_log_loss_delta"], 0.00777,
                               places=5)
        platt = elo_calibration.analyze(1)
        self.assertGreater(platt["test_brier_delta"], 0)
        with open(os.path.join(DOCS, "data",
                               "elo_calibration.json"),
                  encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["rows"],
                         elo_calibration.REAL["rows"])
        self.assertEqual(exported["platt"],
                         elo_calibration.REAL["platt"])

    def test_calibrator_identities(self):
        # Platt identidad y simetría; isotónica monótona.
        self.assertAlmostEqual(
            elo_calibration.platt_apply(0.7, 1.0), 0.7, places=12)
        self.assertAlmostEqual(
            elo_calibration.platt_apply(0.7, 1.03221)
            + elo_calibration.platt_apply(0.3, 1.03221),
            1.0, places=12)
        pairs = [(0.1, 0), (0.2, 1), (0.3, 0), (0.8, 1),
                 (0.9, 1)]
        blocks = elo_calibration.isotonic_fit(pairs)
        values = [v for _, v in blocks]
        self.assertEqual(values, sorted(values))
        self.assertAlmostEqual(
            elo_calibration.isotonic_apply(0.05, blocks),
            values[0], places=12)
        # Platt ajustado sobre datos simétricos: b = 0.
        sym = [(0.8, 1), (0.2, 0), (0.6, 1), (0.4, 0),
               (0.9, 1), (0.1, 0), (0.8, 0), (0.2, 1)]
        _, b = elo_calibration.platt_fit(sym)
        self.assertAlmostEqual(b, 0.0, places=9)
        with self.assertRaises(ValueError):
            elo_calibration.analyze(3)


class TestKellyLimits(unittest.TestCase):
    def test_default_headlines(self):
        a = kelly_limits.analyze()
        self.assertAlmostEqual(a["f_star"], 0.10, places=9)
        self.assertAlmostEqual(a["f_used"], 0.05, places=12)
        self.assertTrue(a["binds"])
        self.assertAlmostEqual(a["ev_used"], 50.0, places=9)
        self.assertAlmostEqual(a["ev_free"], 100.0, places=9)
        self.assertAlmostEqual(a["growth_ratio"], 0.7493, places=4)
        self.assertAlmostEqual(a["bets_to_double_used"], 184.7,
                               places=1)
        self.assertAlmostEqual(a["bets_to_double_free"], 138.4,
                               places=1)

    def test_identities(self):
        # Tope que no muerde: Kelly libre exacto.
        a = kelly_limits.analyze(max_stake=5000.0)
        self.assertFalse(a["binds"])
        self.assertAlmostEqual(a["f_used"], a["f_star"], places=12)
        self.assertAlmostEqual(a["growth_ratio"], 1.0, places=12)
        # Bankroll mitad: el tope deja de morder; doble: aprieta.
        ladder = kelly_limits.analyze()["ladder"]
        self.assertFalse(ladder[0]["binds"])
        self.assertAlmostEqual(ladder[2]["f_used"], 0.025,
                               places=12)
        self.assertLess(ladder[2]["growth"] / ladder[0]["growth"],
                        0.5)
        # Sin ventaja no hay stake que limitar.
        self.assertEqual(kelly_limits.analyze(p=0.50)["f_used"], 0.0)
        with self.assertRaises(ValueError):
            kelly_limits.analyze(max_stake=0)


class TestSeriesFormat(unittest.TestCase):
    def test_default_headlines(self):
        a = series_format.analyze()
        self.assertAlmostEqual(a["rows"]["2-3-2"]["p_win"],
                               0.6723, places=4)
        self.assertAlmostEqual(a["allocation_value_pp"], 1.92,
                               places=2)
        self.assertAlmostEqual(a["order_value_pp"], 0.0, places=9)
        self.assertAlmostEqual(a["duration_gap"], 0.0196, places=4)
        self.assertEqual(a["rows"]["2-3-2"]["venue_switches"], 2)
        self.assertEqual(a["rows"]["2-2-1-1-1"]["venue_switches"],
                         4)

    def test_identities(self):
        # Equipos iguales: asignación +2,3 pp; orden sigue 0.
        a = series_format.analyze(diff=0)
        self.assertAlmostEqual(a["rows"]["neutral"]["p_win"], 0.5,
                               places=12)
        self.assertAlmostEqual(a["allocation_value_pp"], 2.26,
                               places=2)
        self.assertAlmostEqual(a["order_value_pp"], 0.0, places=9)
        # Sin localía, todo formato es neutral.
        b = series_format.analyze(home=0)
        self.assertAlmostEqual(b["rows"]["2-3-2"]["p_win"],
                               b["rows"]["neutral"]["p_win"],
                               places=12)
        # P(juego 7) idéntica entre órdenes con 4 en casa.
        c = series_format.analyze(diff=100)
        self.assertAlmostEqual(c["rows"]["2-3-2"]["p_game7"],
                               c["rows"]["empieza fuera"]["p_game7"],
                               places=12)
        with self.assertRaises(ValueError):
            series_format.analyze(diff=-1)


class TestPlayerOption(unittest.TestCase):
    def test_default_headlines(self):
        a = player_option.analyze()
        self.assertAlmostEqual(a["player_put"], 3.4613, places=4)
        self.assertAlmostEqual(a["team_call"], 2.3240, places=4)
        self.assertAlmostEqual(a["put_share_spot"], 0.1731,
                               places=4)
        self.assertAlmostEqual(a["p_exercise_player"], 0.6304,
                               places=4)
        self.assertAlmostEqual(a["time_value_put"], a["team_call"],
                               places=9)

    def test_identities(self):
        # Paridad put-call exacta; más volatilidad, put más caro.
        a = player_option.analyze()
        self.assertAlmostEqual(a["parity_residual"], 0.0, places=9)
        self.assertLess(player_option.analyze(vol=0.15)
                        ["player_put"], a["player_put"])
        self.assertGreater(player_option.analyze(vol=0.60)
                           ["player_put"], a["player_put"])
        # Muy dentro de dinero para el jugador: ejercer casi seguro.
        deep = player_option.analyze(spot=10.0, strike=30.0)
        self.assertGreater(deep["p_exercise_player"], 0.99)
        self.assertAlmostEqual(
            a["p_exercise_player"] + a["p_exercise_team"], 1.0,
            places=12)
        with self.assertRaises(ValueError):
            player_option.analyze(vol=0)


class TestCatalogWave19(unittest.TestCase):
    def test_integration_and_wave19(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        sp19 = [e for e in catalog
                if e["w"] == 19 and e["r"] == "Deporte"]
        self.assertEqual(len(sp19), 4)
        notes = " ".join(e["n"] for e in sp19)
        for token in ("0,113", "10–20 s", "+3,08/100", "proxy",
                      "+0,140", "−0,081 EPA", "+0,500", "7,4 %",
                      "0,63"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w19 = [e for e in catalog if e["w"] == 19]
        self.assertEqual(len(w19), 12)  # ola 26: finanzas 19 real (4)
        for e in w19:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#calibracion-elo", "#kelly-limites",
                       "#formato-serie", "#opcion-jugador"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>20</option><option>21</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
