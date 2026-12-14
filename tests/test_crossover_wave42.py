"""Ola 42: tipo de entrada (ATP real), Kelly pago maximo
(simulacion), ropa de entrenamiento y documental
(ilustrativos), catalogo 425, glosario 239. Integracion:
finanzas 27 real CXIX-CXXII, deporte 49 real 188-191;
finanzas 28 y deporte 50 genericas."""
import json
import os
import unittest

from crossover import (documentary_rights,
                       ensemble_entry_type,
                       kelly_max_payout,
                       training_kit_sponsorship)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestEntryType(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_entry_type.analyze()
        self.assertEqual(a["label"],
                         "favorito Q, rival directo")
        self.assertEqual(a["rows"][1]["n"], 226)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0978, places=6)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.238915, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        dog_q = head[("favorito directo, rival Q",
                      "test 2022-2026")]
        fav_wc = head[("favorito WC, rival directo",
                       "test 2022-2026")]
        self.assertEqual((dog_q["n"], fav_wc["n"]),
                         (1365, 193))
        self.assertAlmostEqual(dog_q["gap"], -0.0302,
                               places=6)
        self.assertAlmostEqual(fav_wc["gap"], -0.0383,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_entry_type.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_entry_type.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_entry_type.REAL["headline"])

    def test_identities(self):
        e = ensemble_entry_type
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            bins = [r for r in e.REAL["entry_bins"]
                    if r["period"] == period]
            self.assertEqual(len(signed), 6)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            self.assertEqual(sum(r["n"] for r in bins),
                             total)
            head = {r["label"]: r for r in e.REAL["headline"]
                    if r["period"] == period}
            # Qualifier en forma: replica en ambos espejos.
            self.assertGreater(
                head["favorito Q, rival directo"]["gap"], 0)
            self.assertLess(
                head["favorito directo, rival Q"]["gap"], 0)
            # Wildcard: lo contrario del qualifier.
            self.assertLess(
                head["favorito WC, rival directo"]["gap"], 0)
        with self.assertRaises(ValueError):
            e.analyze(6)


class TestKellyMaxPayout(unittest.TestCase):
    def test_headlines(self):
        a = kelly_max_payout.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["f_star"], 0.022222,
                               places=6)
        self.assertAlmostEqual(c["f_used"], 0.011111,
                               places=6)
        self.assertAlmostEqual(c["stake_cap"], 111.111111,
                               places=6)
        self.assertAlmostEqual(c["growth"], 0.001605,
                               places=6)
        self.assertAlmostEqual(c["growth_free"], 0.002102,
                               places=6)
        self.assertAlmostEqual(c["naive_effective_odds"],
                               5.5, places=6)
        self.assertAlmostEqual(c["naive_growth"],
                               -0.008339, places=6)
        self.assertAlmostEqual(a["breakeven_payout"],
                               2000.0, places=6)

    def test_identities(self):
        k = kelly_max_payout
        a = k.analyze()
        # Mas tope: f usada y g suben en la escalera.
        f_used = [r["f_used"] for r in a["ladder"]]
        self.assertEqual(f_used, sorted(f_used))
        growths = [r["growth"] for r in a["ladder"]]
        self.assertEqual(growths, sorted(growths))
        # Ingenuo nunca supera al optimo con tope.
        for r in a["ladder"]:
            self.assertLessEqual(r["naive_growth"],
                                 r["growth"] + 1e-12)
            self.assertLessEqual(r["f_used"],
                                 r["f_star"] + 1e-12)
        # Desde el equilibrio el tope no muerde.
        free = k.optimal(a["breakeven_payout"])
        self.assertFalse(free["binds"])
        self.assertAlmostEqual(free["f_used"],
                               free["f_star"], places=9)
        self.assertAlmostEqual(
            k.optimal(4000.0)["naive_effective_odds"],
            k.ODDS, places=9)
        with self.assertRaises(ValueError):
            k.analyze(max_payout=0.0)


class TestTrainingKit(unittest.TestCase):
    def test_headlines(self):
        a = training_kit_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               12.0, places=9)
        self.assertAlmostEqual(
            a["chosen"]["incremental_attentive_cpm"],
            30.0, places=9)
        self.assertAlmostEqual(
            a["chosen"]["attentive_millions"], 60.0,
            places=9)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               1.5, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               180.0, places=9)
        self.assertAlmostEqual(a["shortfall_pct"], 0.20,
                               places=9)

    def test_identities(self):
        t = training_kit_sponsorship
        a = t.analyze()
        # Mas impresiones: CPM incremental atento cae.
        cpms = [r["incremental_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Incremental = crudo / ((1-solape) x atencion).
        for r in a["ladder"]:
            self.assertAlmostEqual(
                r["incremental_attentive_cpm"],
                r["raw_cpm"]
                / ((1.0 - t.OVERLAP) * t.ATTENTION),
                places=9)
            self.assertGreater(
                r["incremental_attentive_cpm"],
                r["raw_cpm"])
        # A las impresiones requeridas, CPM = referencia.
        req = t.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["incremental_attentive_cpm"],
            t.BENCHMARK_CPM, places=9)
        self.assertAlmostEqual(req["shortfall_pct"], 0.0,
                               places=9)
        with self.assertRaises(ValueError):
            t.analyze(impressions_millions=0.0)


class TestDocumentaryRights(unittest.TestCase):
    def test_headlines(self):
        a = documentary_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 2.923380,
                               places=6)
        self.assertAlmostEqual(a["pv_gross"], 19.489199,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.423380,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.128276, places=6)
        self.assertAlmostEqual(a["breakeven_gross_year1"],
                               6.841396, places=6)

    def test_identities(self):
        d = documentary_rights
        a = d.analyze()
        # Mas plazo: PV sube, pero la cola pesa poco.
        pvs = [r["pv_share"] for r in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertLess(pvs[-1] - pvs[2], 0.5)
        # Equilibrios: participacion e ingreso empatan.
        self.assertAlmostEqual(
            d.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            d.share_pv(d.SHARE, a["years"],
                       gross_year1=a["breakeven_gross_year1"]),
            a["upfront"], places=9)
        with self.assertRaises(ValueError):
            d.analyze(upfront=0.0)


class TestCatalogWave42(unittest.TestCase):
    def test_integration_and_wave42(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 27 and e["r"] == "Finanzas"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("CXIX", "48,94", "18,90",
                      "CXX", "196,26", "810,5", "DPI",
                      "CXXI", "ROBO", "2,482", "BOTZ",
                      "2,124", "CXXII", "DGRS", "2,143",
                      "XSHD", "0,864"):
            self.assertIn(token, notes)
        rows = [e for e in catalog
                if e["w"] == 49 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("188", "62,21", "0,0047",
                      "189", "fingerprint", "33+", "9,33",
                      "190", "kicker", "12+", "84,96",
                      "191", "0,127", "Lugo", "2,885"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w42 = [e for e in catalog
               if e["w"] == 42 and e["r"] == "Cruces"]
        self.assertEqual(len(w42), 4)
        for e in w42:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#tipo-entrada",
                       "#kelly-pago-maximo",
                       "#patrocinio-entrenamiento",
                       "#derechos-documental"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>48</option><option>49</option>"
                      "<option>50</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
