"""Ola 45: tamano del cuadro (ATP real), Kelly bono de
deposito (simulacion), calcetines y archivo
(ilustrativos), catalogo 453, glosario 257. Integracion:
finanzas 28 real CXXIV-CXXVII; deporte 52 real 200-203;
finanzas 29 y deporte 53 genericas."""
import json
import os
import unittest

from crossover import (archive_footage_rights,
                       ensemble_draw_size,
                       kelly_deposit_bonus,
                       socks_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestDrawSize(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_draw_size.analyze()
        self.assertEqual(a["label"], "128")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0307, places=6)
        self.assertEqual(a["rows"][0]["n"], 2227)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0387, places=6)
        self.assertEqual(a["rows"][1]["n"], 2967)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        grande = head[("grande (96+128)",
                       "test 2022-2026")]
        chico = head[("chico (28+32)",
                      "test 2022-2026")]
        self.assertEqual((grande["n"], chico["n"]),
                         (4026, 5179))
        self.assertAlmostEqual(grande["gap"], 0.0213,
                               places=6)
        self.assertAlmostEqual(grande["brier"], 0.202111,
                               places=6)
        self.assertAlmostEqual(chico["gap"], 0.0016,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_draw_size.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_draw_size.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_draw_size.REAL["headline"])

    def test_identities(self):
        e = ensemble_draw_size
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["draw_bins"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
            head = {r["label"]: r
                    for r in e.REAL["headline"]
                    if r["period"] == period}
            # Grande manda sobre chico en ambos periodos.
            self.assertGreater(head["grande (96+128)"]["gap"],
                               head["chico (28+32)"]["gap"])
        # 96 solo en test y arrastra; resto voltea.
        n96 = e.analyze(1)["rows"]
        self.assertEqual(len(n96), 1)
        self.assertLess(n96[0]["gap"], -0.02)
        resto = e.analyze(6)["rows"]
        self.assertGreater(resto[0]["gap"], 0.03)
        self.assertLess(resto[1]["gap"], 0)
        with self.assertRaises(ValueError):
            e.analyze(7)


class TestKellyDepositBonus(unittest.TestCase):
    def test_headlines(self):
        a = kelly_deposit_bonus.analyze()
        self.assertAlmostEqual(a["chosen"]["bonus"], 500.0,
                               places=9)
        self.assertAlmostEqual(
            a["chosen"]["required_turnover"], 5000.0,
            places=9)
        self.assertAlmostEqual(a["chosen"]["net_value"],
                               250.0, places=9)
        self.assertAlmostEqual(a["breakeven_multiple"],
                               20.0, places=9)
        self.assertAlmostEqual(
            a["breakeven_multiple_deposit_plus_bonus"],
            10.0, places=9)

    def test_identities(self):
        k = kelly_deposit_bonus
        a = k.analyze()
        vals = [r["net_value"] for r in a["ladder"]]
        self.assertEqual(vals, sorted(vals, reverse=True))
        # En el equilibrio el bono vale cero; a 30x, negativo.
        self.assertAlmostEqual(
            k.bonus_value(a["breakeven_multiple"])
            ["net_value"], 0.0, places=9)
        self.assertLess(k.bonus_value(30.0)["net_value"], 0)
        self.assertAlmostEqual(
            k.bonus_value(10.0,
                          on_deposit_plus_bonus=True)
            ["net_value"], 0.0, places=9)
        with self.assertRaises(ValueError):
            k.analyze(multiple=-1.0)


class TestSocksSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = socks_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               1.666667, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.12,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["occluded_attentive_cpm"],
            34.722222, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.18, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               208.333333, places=6)
        self.assertAlmostEqual(a["breakeven_occlusion"],
                               0.583333, places=6)

    def test_identities(self):
        s = socks_sponsorship
        a = s.analyze()
        cpms = [r["occluded_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Oclusion multiplica, no suma: bajo legibilidad.
        self.assertLess(a["chosen"]["effective_visibility"],
                        s.LEGIBILITY)
        req = s.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["occluded_attentive_cpm"],
            s.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            s.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            s.effective_visibility(1.5)


class TestArchiveFootageRights(unittest.TestCase):
    def test_headlines(self):
        a = archive_footage_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 1.538322,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.538322,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.325029, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               0.390035, places=6)
        self.assertAlmostEqual(a["tail_share_after_year5"],
                               0.324533, places=6)

    def test_identities(self):
        r = archive_footage_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Cola larga: cada tramo suma menos que el anterior.
        inc = [pvs[i + 1] - pvs[i] for i in range(4)]
        self.assertTrue(all(x > 0 for x in inc))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)


class TestCatalogWave45(unittest.TestCase):
    def test_integration_and_wave45(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin = [e for e in catalog
               if e["w"] == 28 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin)
        for token in ("CXXIV", "margin", "15,20", "p99,7",
                      "CXXV", "PNFI", "15,01", "IP", "5,85",
                      "CXXVI", "ARKG", "1,318", "IDNA",
                      "1,597", "CXXVII", "XMHQ", "5,870",
                      "DON", "5,226", "IJH", "6,013"):
            self.assertIn(token, notes)
        spo = [e for e in catalog
               if e["w"] == 52 and e["r"] == "Deporte"]
        self.assertEqual(len(spo), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo)
        for token in ("200", "recipient", "attack-central",
                      "xT", "0,0160", "201", "fingerprint",
                      "YoY", "ace", "hard", "0,887", "202",
                      "snapper", "proxy", "flat", "203",
                      "pitcher", "entropy", "ahead",
                      "2,968"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w45 = [e for e in catalog
               if e["w"] == 45 and e["r"] == "Cruces"]
        self.assertEqual(len(w45), 4)
        for e in w45:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#tamano-cuadro",
                       "#kelly-bono-deposito",
                       "#patrocinio-calcetines",
                       "#derechos-archivo"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>54</option><option>55</option>"
                      "<option>56</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
