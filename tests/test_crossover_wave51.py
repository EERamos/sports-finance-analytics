"""Ola 51: formato x entrada (ATP real), Kelly doble
oportunidad (simulacion), brazalete y datos biometricos
(ilustrativos), catalogo 517, glosario 293. Integracion:
finanzas 30 real CXXXIV-CXXXVII y deporte 60 real
232-235; finanzas 31 y deporte 61 genericas."""
import json
import os
import unittest

from crossover import (biometric_data_rights,
                       captain_armband_sponsorship,
                       ensemble_bestof_entry,
                       kelly_double_chance)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestBestofEntry(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_bestof_entry.analyze(5)
        self.assertEqual(a["label"], "Bo5 Q")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0635, places=6)
        self.assertEqual(a["rows"][0]["n"], 32)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.1193, places=6)
        self.assertEqual(a["rows"][1]["n"], 33)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.237172, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(head["Bo3 Q"]["gap"],
                               0.0778, places=6)
        self.assertEqual(head["Bo3 Q"]["n"], 330)
        self.assertAlmostEqual(head["Bo3 WC"]["gap"],
                               -0.0531, places=6)
        self.assertAlmostEqual(head["Bo5 directo"]["gap"],
                               0.0564, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_bestof_entry.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_bestof_entry
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_bestof_entry
                         .REAL["headline"])
        self.assertEqual(exported["excluded_other"],
                         {"validación 2018-2021": 73,
                          "test 2022-2026": 164})

    def test_identities(self):
        e = ensemble_bestof_entry
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 8)
            # Celdas + otros codigos excluidos = periodo.
            self.assertEqual(
                sum(r["n"] for r in rows)
                + e.REAL["excluded_other"][period], total)
            by = {r["label"]: r for r in rows}
            # Q positivo en ambos formatos, ambos periodos.
            self.assertGreater(by["Bo3 Q"]["gap"], 0.05)
            self.assertGreater(by["Bo5 Q"]["gap"], 0.05)
            # WC Bo3 negativo; directo Bo5 grande, Bo3 plano.
            self.assertLess(by["Bo3 WC"]["gap"], -0.02)
            self.assertGreater(by["Bo5 directo"]["gap"],
                               0.05)
            self.assertLess(abs(by["Bo3 directo"]["gap"]),
                            0.01)
            # Celdas Bo5 Q/WC/LL chicas declaradas.
            for label in ("Bo5 Q", "Bo5 WC", "Bo5 LL"):
                self.assertLess(by[label]["n"], 40)
        # LL Bo5 voltea de signo: ruido, no titular.
        ll = {r["period"]: r for r in e.REAL["signed"]
              if r["label"] == "Bo5 LL"}
        self.assertGreater(
            ll["validación 2018-2021"]["gap"], 0.0)
        self.assertLess(ll["test 2022-2026"]["gap"], -0.2)
        with self.assertRaises(ValueError):
            e.analyze(8)


class TestKellyDoubleChance(unittest.TestCase):
    def test_headlines(self):
        a = kelly_double_chance.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["prob_away"], 0.27,
                               places=9)
        self.assertAlmostEqual(c["home"]["kelly"],
                               0.026923, places=6)
        self.assertAlmostEqual(
            c["double_chance"]["kelly"], 0.055, places=9)
        self.assertAlmostEqual(c["draw_no_bet"]["kelly"],
                               0.089286, places=6)
        self.assertAlmostEqual(c["home"]["breakeven_odds"],
                               2.222222, places=6)
        self.assertAlmostEqual(
            c["double_chance"]["breakeven_odds"],
            1.369863, places=6)
        self.assertAlmostEqual(
            c["draw_no_bet"]["breakeven_odds"], 1.60,
            places=9)

    def test_identities(self):
        k = kelly_double_chance
        a = k.analyze()
        c = a["chosen"]
        # Orden de empaques: DNB > doble > local sola.
        self.assertGreater(c["draw_no_bet"]["kelly"],
                           c["double_chance"]["kelly"])
        self.assertGreater(c["double_chance"]["kelly"],
                           c["home"]["kelly"])
        # Probabilidades suman uno en cada empaque.
        for name in ("home", "double_chance",
                     "draw_no_bet"):
            r = c[name]
            self.assertAlmostEqual(
                r["prob_win"] + r["prob_push"]
                + r["prob_lose"], 1.0, places=9)
            # En la cuota de equilibrio, EV cero.
            be = k.package_terms(r["prob_win"],
                                 r["prob_push"],
                                 r["prob_lose"],
                                 r["breakeven_odds"])
            self.assertAlmostEqual(be["ev_per_unit"], 0.0,
                                   places=9)
        kellys = [r["draw_no_bet"]["kelly"]
                  for r in a["ladder"]]
        self.assertEqual(kellys, sorted(kellys))
        with self.assertRaises(ValueError):
            k.analyze(prob_home=0.80)
        with self.assertRaises(ValueError):
            k.package_terms(0.5, 0.0, 0.4, 2.0)


class TestCaptainArmbandSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = captain_armband_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               2.0, places=9)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.125,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["armband_attentive_cpm"],
            35.555556, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.421875, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               426.666667, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.711111, places=6)

    def test_identities(self):
        g = captain_armband_sponsorship
        a = g.analyze()
        cpms = [r["armband_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["effective_visibility"],
                        g.IN_FRAME)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["armband_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestBiometricDataRights(unittest.TestCase):
    def test_headlines(self):
        a = biometric_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.859343,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.159343,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.244373, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.407288, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.844150, places=6)
        self.assertAlmostEqual(a["extension_6_to_10"],
                               0.653464, places=6)

    def test_identities(self):
        r = biometric_data_rights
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
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave51(unittest.TestCase):
    def test_integration_and_wave51(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin30 = [e for e in catalog
                 if e["w"] == 30 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin30), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin30)
        for token in ("CXXXIV", "state/local", "taxes",
                      "8,51", "GDP", "property", "29,34",
                      "CXXXV", "trade", "prices", "X",
                      "goods", "+9,95", "M", "+8,94",
                      "CXXXVI", "MSOS", "0,157x", "CAGR",
                      "-25,93", "DD", "-95,0", "YOLO",
                      "0,236x", "CXXXVII", "VTV", "8,173x",
                      "9,64", "IVE", "7,023x", "8,91"):
            self.assertIn(token, notes)
        spo60 = [e for e in catalog
                 if e["w"] == 60 and e["r"] == "Deporte"]
        self.assertEqual(len(spo60), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo60)
        for token in ("232", "entropy", "minute", "90+",
                      "5,322", "bits", "233", "fingerprint",
                      "level", "hold", "G/M", "79,32", "F",
                      "82,78", "234", "punt", "origin",
                      "41-50", "inside-10", "51,10", "235",
                      "weekday", "Mon", "2,864",
                      "weekend-weekday", "+0,003"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w51 = [e for e in catalog
               if e["w"] == 51 and e["r"] == "Cruces"]
        self.assertEqual(len(w51), 4)
        for e in w51:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#formato-entrada",
                       "#kelly-doble-oportunidad",
                       "#patrocinio-brazalete",
                       "#derechos-datos-biometricos"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>59</option><option>60</option>"
                      "<option>61</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
