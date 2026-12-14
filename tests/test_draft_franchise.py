"""Tests ola 3: draft (datos reales nflverse) + franquicias (método).

Los tests de draft usan un fixture sintético para la lógica y, si la caché
real existe, contrastan titulares contra docs/data/draft.json.
"""
import json
import unittest
from pathlib import Path

from draft import analyse, bucket_stats, fit_log_curve, option_value
from franchise import implied_multiple, present_value, sensitivity, value_from_multiple

REPO = Path(__file__).resolve().parents[1]


def row(season, pick, w_av, dr_av=None, probowls=0, allpro=0, started=0, games=50):
    return {"season": str(season), "pick": str(pick), "round": "1",
            "w_av": "" if w_av is None else str(w_av),
            "dr_av": "" if dr_av is None else str(dr_av),
            "probowls": str(probowls), "allpro": str(allpro),
            "seasons_started": str(started),
            "games": "" if games is None else str(games)}


class TestDraftLogic(unittest.TestCase):
    def test_never_played_counts_as_zero(self):
        rows = [row(2000, 1, 100, 80, probowls=5, started=10),
                row(2000, 1, None, None, games=None)]
        b = bucket_stats(rows, 1, 1)
        self.assertEqual(b["n"], 2)
        self.assertEqual(b["mean_w_av"], 50.0)       # no 100: el que no jugó cuenta
        self.assertEqual(b["p_never_played"], 0.5)
        self.assertEqual(b["p_bust_wav_lt10"], 0.5)
        self.assertEqual(b["capture_ratio"], 0.8)

    def test_fit_declines_with_pick(self):
        rows = [row(2000, p, 80 - 10 * (p.bit_length())) for p in range(1, 65)]
        fit = fit_log_curve(rows)
        self.assertLess(fit["b"], 0)
        self.assertGreater(fit["pred"]["1"], fit["pred"]["32"])

    def test_option_value_breakeven(self):
        r = option_value(0.3, payoff=100, cost=20, discount_rate=0.0, years=5)
        self.assertAlmostEqual(r["ev"], 10.0)
        self.assertAlmostEqual(r["breakeven_p"], 0.2)
        r2 = option_value(0.3, 100, 20, 0.10, 5)
        self.assertLess(r2["ev"], r["ev"])           # descontar castiga la espera
        with self.assertRaises(ValueError):
            option_value(1.5, 100, 20, 0.0, 1)


class TestDraftRealData(unittest.TestCase):
    def test_headlines_match_exported_json(self):
        cache = REPO / "draft" / "cache" / "draft_picks.csv.gz"
        exported = REPO / "docs" / "data" / "draft.json"
        if not cache.exists() or not exported.exists():
            self.skipTest("sin caché local ni JSON exportado")
        res = analyse()
        on_disk = json.loads(exported.read_text())
        self.assertEqual(res["n_cohort"], on_disk["n_cohort"])
        self.assertEqual(res["buckets"], on_disk["buckets"])
        # titulares estables de la cohorte 1980-2015
        self.assertEqual(res["n_cohort"], 10105)
        self.assertEqual(res["buckets"][0]["mean_w_av"], 73.08)
        means = [b["mean_w_av"] for b in res["buckets"]]
        self.assertEqual(means, sorted(means, reverse=True))  # curva decreciente
        self.assertLess(res["buckets"][-1]["median_w_av"], 2)


class TestFranchise(unittest.TestCase):
    def test_multiple_roundtrip(self):
        self.assertEqual(value_from_multiple(500, 8), 4000)
        self.assertEqual(implied_multiple(4000, 500), 8)

    def test_present_value_known(self):
        r = present_value(500, 0.0, 8, 0.0, 10)
        self.assertEqual(r["pv"], 4000)
        r2 = present_value(500, 0.06, 8, 0.08, 10)
        self.assertAlmostEqual(r2["revenue_t"], 500 * 1.06 ** 10)
        self.assertLess(r2["pv"], r2["exit_value"])

    def test_sensitivity_monotone(self):
        t = sensitivity(500, [4, 8], [0.0, 0.06], 0.08, 10)
        self.assertLess(t[4][0.0], t[8][0.0])
        self.assertLess(t[8][0.0], t[8][0.06])


if __name__ == "__main__":
    unittest.main()
