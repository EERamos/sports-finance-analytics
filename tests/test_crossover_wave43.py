"""Ola 43: cruce de manos (ATP real), Kelly rezago
(simulacion), manga y podcast (ilustrativos), catalogo
433, glosario 245. Integracion: deporte 50 real 192-195;
finanzas 28 y deporte 51 genericas."""
import json
import os
import unittest

from crossover import (ensemble_handedness,
                       kelly_settlement_lag,
                       podcast_rights,
                       sleeve_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestHandedness(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_handedness.analyze()
        self.assertEqual(a["label"], "favorito L, rival L")
        self.assertEqual(a["rows"][1]["n"], 171)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               -0.0376, places=6)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.224095, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        fav_l = head[("favorito L, rival R",
                      "test 2022-2026")]
        fav_r = head[("favorito R, rival L",
                      "test 2022-2026")]
        self.assertEqual((fav_l["n"], fav_r["n"]),
                         (1196, 1379))
        self.assertAlmostEqual(fav_l["gap"], 0.0045,
                               places=6)
        self.assertAlmostEqual(fav_r["gap"], 0.0102,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_handedness.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_handedness.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_handedness.REAL["headline"])

    def test_identities(self):
        e = ensemble_handedness
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["hand_bins"]
                    if r["period"] == period]
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
            head = {r["label"]: r for r in e.REAL["headline"]
                    if r["period"] == period}
            # Zurdo contra diestro: ya en el precio (chico).
            self.assertLess(
                abs(head["favorito L, rival R"]["gap"]),
                0.01)
            # Entre zurdos: sobrevalorado, replica.
            self.assertLess(
                head["favorito L, rival L"]["gap"], -0.03)
        # Resto U/vacio solo en test, n chico declarado.
        resto = e.analyze(4)["rows"]
        self.assertEqual(len(resto), 1)
        self.assertEqual(resto[0]["n"], 32)
        with self.assertRaises(ValueError):
            e.analyze(5)


class TestKellySettlementLag(unittest.TestCase):
    def test_headlines(self):
        a = kelly_settlement_lag.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["f_star"], 0.10, places=9)
        self.assertAlmostEqual(c["f_used"], 1.0 / 14.0,
                               places=9)
        self.assertAlmostEqual(c["locked_free"], 1.40,
                               places=9)
        self.assertAlmostEqual(c["growth"], 0.004597,
                               places=6)
        self.assertAlmostEqual(c["growth_free"], 0.005008,
                               places=6)
        self.assertAlmostEqual(a["breakeven_lag"], 10.0,
                               places=6)

    def test_identities(self):
        k = kelly_settlement_lag
        a = k.analyze()
        f_used = [r["f_used"] for r in a["ladder"]]
        self.assertEqual(f_used, sorted(f_used,
                                        reverse=True))
        for r in a["ladder"]:
            self.assertLessEqual(r["locked_used"],
                                 1.0 + 1e-9)
            self.assertLessEqual(r["growth"],
                                 r["growth_free"] + 1e-12)
        # Hasta el equilibrio el rezago no muerde.
        self.assertFalse(k.optimal(7)["binds"])
        self.assertTrue(k.optimal(14)["binds"])
        with self.assertRaises(ValueError):
            k.analyze(lag_days=0)


class TestSleeveSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = sleeve_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               7.5, places=9)
        self.assertAlmostEqual(
            a["chosen"]["union_visibility"], 0.55,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["union_attentive_cpm"],
            20.979021, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               1.0725, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               100.699301, places=6)
        self.assertAlmostEqual(a["separate_overstatement"],
                               0.181818, places=6)

    def test_identities(self):
        s = sleeve_sponsorship
        a = s.analyze()
        cpms = [r["union_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Union < suma: vender por separado sobrevalora.
        self.assertLess(a["chosen"]["union_visibility"],
                        a["chosen"]["summed_visibility"])
        req = s.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["union_attentive_cpm"],
            s.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            s.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            s.union_visibility(0.4, 0.25, 0.30)


class TestPodcastRights(unittest.TestCase):
    def test_headlines(self):
        a = podcast_rights.analyze()
        self.assertAlmostEqual(a["gross_year1"], 0.864,
                               places=9)
        self.assertAlmostEqual(a["pv_share"], 1.479056,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.279056,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.486797, places=6)
        self.assertAlmostEqual(a["breakeven_downloads"],
                               1.216992, places=6)

    def test_identities(self):
        p = podcast_rights
        a = p.analyze()
        pvs = [r["pv_share"] for r in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Crece, no decae: el ano 3 aporta mas que el 1.
        self.assertGreater(pvs[2] - pvs[1], pvs[0])
        self.assertAlmostEqual(
            p.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            p.share_pv(p.SHARE, a["years"],
                       downloads=a["breakeven_downloads"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            p.analyze(upfront=0.0)


class TestCatalogWave43(unittest.TestCase):
    def test_integration_and_wave43(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 50 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("192", "pass", "13,41",
                      "193", "196+", "13,94", "85,07",
                      "194", "returner", "4+", "13,52",
                      "195", "entropy", "Harper", "3,114"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w43 = [e for e in catalog
               if e["w"] == 43 and e["r"] == "Cruces"]
        self.assertEqual(len(w43), 4)
        for e in w43:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#cruce-manos",
                       "#kelly-rezago",
                       "#patrocinio-manga",
                       "#derechos-podcast"):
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
