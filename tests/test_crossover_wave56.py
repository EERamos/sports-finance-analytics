"""Ola 56: formato x siembra (ATP real), Kelly goleador
(simulacion), banquillo y datos concesiones
(ilustrativos), catalogo 577, glosario 329. Integracion:
finanzas 33 CXLVII-CL y deporte 65 252-255 reales;
finanzas 34 y deporte 66 genericas."""
import json
import os
import unittest

from crossover import (concessions_data_rights,
                       dugout_bench_sponsorship,
                       ensemble_bestof_seed_gap,
                       kelly_anytime_scorer)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofSeedGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_seed_gap.analyze(5)
        self.assertEqual(
            a["label"],
            "Bo5 favorito sembrado, rival sin semilla")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0656, places=6)
        self.assertEqual(a["rows"][0]["n"], 885)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0751, places=6)
        self.assertEqual(a["rows"][1]["n"], 1033)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.153934, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["Bo3 favorito sembrado, rival sin semilla"]
            ["gap"], 0.0013, places=6)
        self.assertAlmostEqual(
            head["Bo5 ambos sembrados, favorito mejor "
                 "semilla"]["gap"], 0.0812, places=6)
        self.assertAlmostEqual(
            head["Bo3 favorito sin semilla, rival sembrado"]
            ["gap"], -0.0448, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_seed_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_seed_gap
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_seed_gap
                         .REAL["headline"])

    def test_identities(self):
        e = ensemble_bestof_seed_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 10)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Donde la siembra confirma (y ninguno), Bo5
            # desplaza hacia arriba en ambos periodos.
            for cat in e.LABELS[0:3]:
                name = cat[4:]
                self.assertGreater(
                    by[f"Bo5 {name}"]["gap"],
                    by[f"Bo3 {name}"]["gap"] + 0.01)
            # Bo3 confirmado queda cerca de cero.
            self.assertLess(
                abs(by["Bo3 favorito sembrado, rival sin "
                       "semilla"]["gap"]), 0.01)
            if period.startswith("test"):
                self.assertLess(
                    by["Bo3 favorito sin semilla, rival "
                       "sembrado"]["gap"], -0.04)
                # Celdas Bo5 contradictorias chicas.
                self.assertLess(
                    by["Bo5 favorito sin semilla, rival "
                       "sembrado"]["n"], 100)
                self.assertLess(
                    by["Bo5 ambos sembrados, favorito peor "
                       "semilla"]["gap"], 0.0)
        with self.assertRaises(ValueError):
            e.analyze(10)


class TestKellyAnytimeScorer(unittest.TestCase):
    def test_headlines(self):
        a = kelly_anytime_scorer.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["delantero"]["prob"],
                               0.371865, places=6)
        self.assertAlmostEqual(c["delantero"]["kelly"],
                               0.002374, places=6)
        self.assertAlmostEqual(c["extremo"]["prob"],
                               0.266553, places=6)
        self.assertAlmostEqual(c["extremo"]["kelly"],
                               0.022071, places=6)
        self.assertAlmostEqual(c["mediocampista"]["kelly"],
                               0.018768, places=6)
        self.assertAlmostEqual(c["defensa"]["kelly"],
                               0.0, places=9)
        self.assertAlmostEqual(
            c["delantero"]["breakeven_odds"], 2.689149,
            places=6)
        self.assertAlmostEqual(
            c["defensa"]["breakeven_odds"], 13.409683,
            places=6)

    def test_identities(self):
        k = kelly_anytime_scorer
        a = k.analyze()
        c = a["chosen"]
        # El que mas marca no es el de mayor Kelly.
        most = max(c.values(), key=lambda t: t["prob"])
        best = max(c.values(), key=lambda t: t["kelly"])
        self.assertEqual(most["key"], "delantero")
        self.assertEqual(best["key"], "extremo")
        for terms in c.values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
            self.assertAlmostEqual(
                terms["player_lambda"],
                a["team_lambda"] * terms["share"],
                places=9)
        # Al subir el lambda de equipo, todo Kelly crece.
        for key in c:
            ks = [r[key]["kelly"] for r in a["ladder"]]
            self.assertEqual(ks, sorted(ks))
        with self.assertRaises(ValueError):
            k.analyze(team_lambda=0.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestDugoutBenchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = dugout_bench_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               1.416667, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.099,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["dugout_attentive_cpm"],
            35.774411, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.594, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               858.585859, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.787037, places=6)

    def test_identities(self):
        g = dugout_bench_sponsorship
        a = g.analyze()
        cpms = [r["dugout_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Sobre la referencia pese al en-cuadro alto.
        self.assertGreater(
            a["chosen"]["dugout_attentive_cpm"],
            g.BENCHMARK_CPM * 1.4)
        self.assertGreater(g.IN_FRAME, 0.15)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["dugout_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestConcessionsDataRights(unittest.TestCase):
    def test_headlines(self):
        a = concessions_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.444370,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.075630,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.234039, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.561694, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.803603, places=6)
        self.assertAlmostEqual(a["extension_5_to_7"],
                               0.183455, places=6)

    def test_identities(self):
        r = concessions_data_rights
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
                           + a["extension_5_to_7"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave56(unittest.TestCase):
    def test_integration_and_wave56(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin33 = [e for e in catalog
                 if e["w"] == 33 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin33), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin33)
        for token in ("CXLVII", "state/local", "exp",
                      "14,00%GDP", "consumption", "65,29",
                      "benefits", "28,74", "CXLVIII",
                      "C/I/G", "+7,49pp", "CXLIX", "QTUM",
                      "5,380x", "22,88%", "QQQ", "17,47",
                      "CL", "VXF", "10,369x", "9,88",
                      "SPTM", "10,081x", "9,75"):
            self.assertIn(token, notes)
        spo65 = [e for e in catalog
                 if e["w"] == 65 and e["r"] == "Deporte"]
        self.assertEqual(len(spo65), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo65)
        for token in ("252", "entropy", "possession",
                      "duration", "<5s", "4,861", "peak",
                      "10-20", "5,286", "253", "entry",
                      "season", "Q", "-3,85", "-2,17",
                      "254", "punt", "surface", "pin",
                      "artificial", "-2,47", "255",
                      "inning", "score", "winning5+",
                      "late", "+0,348"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w56 = [e for e in catalog
               if e["w"] == 56 and e["r"] == "Cruces"]
        self.assertEqual(len(w56), 4)
        for e in w56:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-siembra",
                       "#kelly-goleador",
                       "#patrocinio-banquillo",
                       "#derechos-datos-concesiones"):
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
