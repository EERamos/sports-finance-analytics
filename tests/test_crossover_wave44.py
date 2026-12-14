"""Ola 44: ronda del torneo (ATP real), Kelly comision
de retiro (simulacion), shorts y radio (ilustrativos),
catalogo 441, glosario 251. Integracion: deporte 51 real
196-199; finanzas 28 y deporte 52 genericas."""
import json
import os
import unittest

from crossover import (ensemble_tournament_round,
                       kelly_withdrawal_fees,
                       radio_rights,
                       shorts_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestTournamentRound(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_tournament_round.analyze()
        self.assertEqual(a["label"], "F")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0635, places=6)
        self.assertEqual(a["rows"][0]["n"], 227)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0057, places=6)
        self.assertEqual(a["rows"][1]["n"], 290)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        early = head[("temprana (R128+R64)",
                      "test 2022-2026")]
        late = head[("tardía (QF+SF+F)",
                     "test 2022-2026")]
        self.assertEqual((early["n"], late["n"]),
                         (3347, 1916))
        self.assertAlmostEqual(early["gap"], 0.0124,
                               places=6)
        self.assertAlmostEqual(early["brier"], 0.211420,
                               places=6)
        self.assertAlmostEqual(late["gap"], 0.0074,
                               places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_tournament_round.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_tournament_round
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_tournament_round
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_tournament_round
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["round_bins"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
            head = {r["label"]: r
                    for r in e.REAL["headline"]
                    if r["period"] == period}
            # Temprana manda en ambos periodos.
            self.assertGreater(
                head["temprana (R128+R64)"]["gap"],
                head["tardía (QF+SF+F)"]["gap"])
        # La final colapsa; SF negativa en ambos.
        fin = e.analyze(6)["rows"]
        self.assertGreater(fin[0]["gap"], 0.06)
        self.assertLess(fin[1]["gap"], 0.01)
        sf = e.analyze(5)["rows"]
        self.assertTrue(all(r["gap"] < 0 for r in sf))
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyWithdrawalFees(unittest.TestCase):
    def test_headlines(self):
        a = kelly_withdrawal_fees.analyze()
        self.assertEqual(a["best"]["k"], 4)
        self.assertAlmostEqual(a["best"]["pv_net"],
                               5569.145723, places=6)
        self.assertAlmostEqual(a["pv_monthly"],
                               5499.831551, places=6)
        self.assertAlmostEqual(a["pv_annual"],
                               5411.97, places=6)
        self.assertAlmostEqual(
            a["breakeven_monthly_quarterly"],
            5.914754, places=6)

    def test_identities(self):
        k = kelly_withdrawal_fees
        a = k.analyze()
        # Optimo interior: ni 1 ni 52.
        self.assertNotIn(a["best"]["k"], (1, 52))
        # En el equilibrio mensual y trimestral empatan.
        be = a["breakeven_monthly_quarterly"]
        self.assertAlmostEqual(k.pv_net(12, be),
                               k.pv_net(4, be), places=9)
        # Sin comision fija manda retirar seguido (52 > 1);
        # con comision alta manda agrupar (1 > 52).
        self.assertGreater(k.pv_net(52, 0.0),
                           k.pv_net(1, 0.0))
        self.assertGreater(k.pv_net(1, 50.0),
                           k.pv_net(52, 50.0))
        with self.assertRaises(ValueError):
            k.analyze(fixed_fee=-1.0)


class TestShortsSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = shorts_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               4.0, places=9)
        self.assertAlmostEqual(
            a["chosen"]["blended_visibility"], 0.285,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["state_attentive_cpm"],
            25.518341, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.5878125, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               153.110048, places=6)
        self.assertAlmostEqual(a["breakeven_close_share"],
                               0.313131, places=6)

    def test_identities(self):
        s = shorts_sponsorship
        a = s.analyze()
        cpms = [r["state_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Mezcla entre estados, no el mejor estado.
        self.assertLess(a["chosen"]["blended_visibility"],
                        s.CLOSE_VIS)
        self.assertGreater(
            a["chosen"]["blended_visibility"], s.WIDE_VIS)
        req = s.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["state_attentive_cpm"],
            s.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            s.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            s.blended_visibility(1.5)


class TestRadioRights(unittest.TestCase):
    def test_headlines(self):
        a = radio_rights.analyze()
        self.assertAlmostEqual(a["gross_year1"],
                               0.495936, places=9)
        self.assertAlmostEqual(a["pv_share"],
                               0.880150, places=6)
        self.assertAlmostEqual(a["gap"], 0.080150,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.545362, places=6)
        self.assertAlmostEqual(a["breakeven_aqh"],
                               36.357437, places=6)

    def test_identities(self):
        r = radio_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Erosiona: cada ano suma menos que el anterior.
        inc = [pvs[i + 1] - pvs[i] for i in range(4)]
        self.assertEqual(inc, sorted(inc, reverse=True))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       aqh_thousands=a["breakeven_aqh"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave44(unittest.TestCase):
    def test_integration_and_wave44(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 51 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("196", "duration", "1,34", "44,05",
                      "197", "lefty", "7,90", "79,62",
                      "198", "gunner", "3+", "26,85",
                      "199", "entropy", "2,597", "2,968"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w44 = [e for e in catalog
               if e["w"] == 44 and e["r"] == "Cruces"]
        self.assertEqual(len(w44), 4)
        for e in w44:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#ronda-torneo",
                       "#kelly-comision-retiro",
                       "#patrocinio-shorts",
                       "#derechos-radio"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>50</option><option>51</option>"
                      "<option>52</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
