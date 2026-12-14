"""Ola 55: formato x ranking (ATP real), Kelly marcador
exacto (simulacion), tunel/entrada y datos boleteria
(ilustrativos), catalogo 557, glosario 317. Integracion:
deporte 64 real 248-251; finanzas 33 y deporte 65
genericas."""
import json
import os
import unittest

from crossover import (ensemble_bestof_rank_gap,
                       kelly_correct_score,
                       ticketing_data_rights,
                       tunnel_entrance_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofRankGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_rank_gap.analyze(7)
        self.assertEqual(a["label"],
                         "Bo5 fav ranking 4x+ mejor")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0729, places=6)
        self.assertEqual(a["rows"][0]["n"], 729)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0916, places=6)
        self.assertEqual(a["rows"][1]["n"], 837)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.131486, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["Bo5 fav peor ranking"]["gap"], 0.0071,
            places=6)
        self.assertAlmostEqual(
            head["Bo3 fav peor ranking"]["gap"], -0.0281,
            places=6)
        self.assertAlmostEqual(
            head["Bo3 fav ranking 2-4x mejor"]["gap"],
            -0.0080, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_rank_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_rank_gap
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_rank_gap
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_rank_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Bo5 desplaza cada celda hacia arriba y es
            # monotono de peor ranking a 4x+ mejor.
            for b in e.RANK_BINS:
                self.assertGreater(by[f"Bo5 {b}"]["gap"],
                                   by[f"Bo3 {b}"]["gap"])
            gaps5 = [by[f"Bo5 {b}"]["gap"]
                     for b in e.RANK_BINS]
            self.assertEqual(gaps5, sorted(gaps5))
            # Bo3 solo despega en 4x+; el medio no.
            self.assertGreater(
                by["Bo3 fav ranking 4x+ mejor"]["gap"],
                by["Bo3 fav ranking 2-4x mejor"]["gap"])
            self.assertLess(
                by["Bo3 fav ranking 2-4x mejor"]["gap"],
                0.0)
            if period.startswith("test"):
                # Desplazamiento Bo5-Bo3 crece con la
                # brecha en test.
                shifts = [by[f"Bo5 {b}"]["gap"]
                          - by[f"Bo3 {b}"]["gap"]
                          for b in e.RANK_BINS]
                self.assertEqual(shifts, sorted(shifts))
                self.assertLess(
                    by["Bo3 fav peor ranking"]["gap"],
                    -0.02)
            else:
                # Validacion: peor ranking Bo3 positivo
                # (no replica en test, declarado).
                self.assertGreater(
                    by["Bo3 fav peor ranking"]["gap"], 0.0)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyCorrectScore(unittest.TestCase):
    def test_headlines(self):
        a = kelly_correct_score.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["1-1"]["prob"],
                               0.119794, places=6)
        self.assertAlmostEqual(c["1-0"]["prob"],
                               0.104169, places=6)
        self.assertAlmostEqual(c["1-0"]["kelly"],
                               0.009870, places=6)
        self.assertAlmostEqual(c["1-1"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(c["2-1"]["kelly"],
                               0.006444, places=6)
        self.assertAlmostEqual(c["0-0"]["kelly"],
                               0.002875, places=6)
        self.assertAlmostEqual(a["top5_prob"],
                               0.464739, places=6)
        self.assertAlmostEqual(
            c["1-0"]["breakeven_odds"], 9.599827,
            places=6)
        self.assertAlmostEqual(
            c["1-1"]["breakeven_odds"], 8.347676,
            places=6)

    def test_identities(self):
        k = kelly_correct_score
        a = k.analyze()
        c = a["chosen"]
        # El mas probable no es el de mayor Kelly.
        most = max(c.values(), key=lambda t: t["prob"])
        best = max(c.values(), key=lambda t: t["kelly"])
        self.assertEqual(most["key"], "1-1")
        self.assertEqual(best["key"], "1-0")
        self.assertLess(a["top5_prob"], 0.5)
        for key, terms in c.items():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Al subir lambda local, el 0-0 muere y el 2-1
        # crece: Kelly no monotono en una sola direccion.
        k00 = [r["0-0"]["kelly"] for r in a["ladder"]]
        self.assertEqual(k00, sorted(k00, reverse=True))
        k21 = [r["2-1"]["kelly"] for r in a["ladder"]]
        self.assertEqual(k21, sorted(k21))
        with self.assertRaises(ValueError):
            k.analyze(lam_home=0.0)
        with self.assertRaises(ValueError):
            k.line_terms("3-3")


class TestTunnelEntranceSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = tunnel_entrance_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               1.20, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.084,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["tunnel_attentive_cpm"],
            25.974026, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.5775, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               519.480519, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.727273, places=6)

    def test_identities(self):
        g = tunnel_entrance_sponsorship
        a = g.analyze()
        cpms = [r["tunnel_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Apenas sobre la referencia a pesar de legible.
        self.assertGreater(a["chosen"]["tunnel_attentive_cpm"],
                           g.BENCHMARK_CPM)
        self.assertLess(a["chosen"]["tunnel_attentive_cpm"],
                        g.BENCHMARK_CPM * 1.05)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["tunnel_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestTicketingDataRights(unittest.TestCase):
    def test_headlines(self):
        a = ticketing_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.645181,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.034819,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.231873, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.579683, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.829505, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.207323, places=6)

    def test_identities(self):
        r = ticketing_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        # La participacion pierde; extender voltea.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_share"], r.SHARE)
        self.assertGreater(a["pv_share"]
                           + a["extension_6_to_8"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave55(unittest.TestCase):
    def test_integration_and_wave55(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo64 = [e for e in catalog
                 if e["w"] == 64 and e["r"] == "Deporte"]
        self.assertEqual(len(spo64), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo64)
        for token in ("248", "entropy", "possession",
                      "outcome", "shot", "5,162", "no",
                      "5,245", "selection", "declared",
                      "249", "entry", "draw", "Q", "hold",
                      "-3,26", "-4,13", "250", "punt",
                      "precip", "text", "rain", "-0,05",
                      "final", "snow", "+5,60", "n82",
                      "confounded", "251", "score", "outs",
                      "winning5+", "+0,247", "0outs"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w55 = [e for e in catalog
               if e["w"] == 55 and e["r"] == "Cruces"]
        self.assertEqual(len(w55), 4)
        for e in w55:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-ranking",
                       "#kelly-marcador-exacto",
                       "#patrocinio-tunel",
                       "#derechos-datos-boleteria"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>64</option><option>65</option>"
                      "<option>66</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
