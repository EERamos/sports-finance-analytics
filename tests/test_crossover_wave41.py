"""Ola 41: brecha de siembra (ATP real), Kelly slippage
(simulacion), CPM camiseta y buyout imagen (ilustrativos),
catalogo 413, glosario 233. Integracion: deporte 48 real
184-187; finanzas 27 y deporte 49 genericas."""
import json
import os
import unittest

from crossover import (ensemble_seed_gap,
                       image_rights_buyout,
                       jersey_sponsorship_cpm,
                       kelly_slippage)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSeedGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_seed_gap.analyze()
        self.assertEqual(
            a["label"],
            "favorito sembrado, rival sin semilla")
        self.assertEqual(a["rows"][1]["n"], 5028)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0163, places=6)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.194531, places=6)
        head = {(r["label"], r["period"]): r
                for r in a["headline"]}
        both = head[("ambos sembrados, favorito mejor "
                     "semilla", "test 2022-2026")]
        unseeded = head[("favorito sin semilla, rival "
                         "sembrado", "test 2022-2026")]
        self.assertEqual((both["n"], unseeded["n"]),
                         (1142, 581))
        self.assertAlmostEqual(both["gap"], 0.0207,
                               places=6)
        self.assertAlmostEqual(unseeded["gap"], -0.0377,
                               places=6)
        with open(os.path.join(
                DOCS, "data", "ensemble_seed_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertEqual(exported["signed"],
                         ensemble_seed_gap.REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_seed_gap.REAL["headline"])

    def test_identities(self):
        e = ensemble_seed_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            signed = [r for r in e.REAL["signed"]
                      if r["period"] == period]
            gap_bins = [r for r in e.REAL["gap_bins"]
                        if r["period"] == period]
            self.assertEqual(len(signed), 5)
            self.assertEqual(sum(r["n"] for r in signed),
                             total)
            # Ambos sembrados: categorias = tramos brecha.
            both_n = sum(r["n"] for r in signed
                         if r["label"].startswith(
                             "ambos sembrados"))
            self.assertEqual(sum(r["n"] for r in gap_bins),
                             both_n)
            head = {r["label"]: r for r in e.REAL["headline"]
                    if r["period"] == period}
            # Siembra que confirma: replica en positivo.
            self.assertGreater(
                head["favorito sembrado, rival sin "
                     "semilla"]["gap"], 0)
            self.assertGreater(
                head["ambos sembrados, favorito mejor "
                     "semilla"]["gap"], 0)
        # Sin semilla contra sembrado NO replica.
        val = {r["label"]: r for r in e.REAL["headline"]
               if r["period"] == "validación 2018-2021"}
        test = {r["label"]: r for r in e.REAL["headline"]
                if r["period"] == "test 2022-2026"}
        self.assertGreater(
            val["favorito sin semilla, rival sembrado"]
            ["gap"], 0)
        self.assertLess(
            test["favorito sin semilla, rival sembrado"]
            ["gap"], 0)
        with self.assertRaises(ValueError):
            e.analyze(5)


class TestKellySlippage(unittest.TestCase):
    def test_headlines(self):
        a = kelly_slippage.analyze()
        self.assertAlmostEqual(
            a["chosen"]["effective_odds"], 1.98, places=9)
        self.assertAlmostEqual(a["chosen"]["f_star"],
                               0.090816, places=6)
        self.assertAlmostEqual(a["chosen"]["growth"],
                               0.004049, places=6)
        self.assertAlmostEqual(a["no_slippage"]["f_star"],
                               0.10, places=9)
        self.assertAlmostEqual(a["breakeven_slippage"],
                               0.181818, places=6)

    def test_identities(self):
        k = kelly_slippage
        a = k.analyze()
        # Mas slippage: f* y g caen en la escalera.
        f_stars = [r["f_star"] for r in a["ladder"]]
        self.assertEqual(f_stars,
                         sorted(f_stars, reverse=True))
        growths = [r["growth"] for r in a["ladder"]]
        self.assertEqual(growths,
                         sorted(growths, reverse=True))
        # Ingenuo nunca supera al optimo; a 10% destruye.
        for r in a["ladder"]:
            self.assertLessEqual(r["naive_growth"],
                                 r["growth"] + 1e-12)
        self.assertLess(a["ladder"][4]["naive_growth"], 0)
        self.assertGreater(a["ladder"][4]["edge"], 0)
        # Slippage mortal: ventaja cero.
        dead = k.optimal(a["breakeven_slippage"])
        self.assertAlmostEqual(dead["edge"], 0.0, places=9)
        self.assertEqual(dead["f_star"], 0.0)
        with self.assertRaises(ValueError):
            k.analyze(slippage=1.0)


class TestJerseyCpm(unittest.TestCase):
    def test_headlines(self):
        a = jersey_sponsorship_cpm.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               20.0, places=9)
        self.assertAlmostEqual(a["chosen"]["attentive_cpm"],
                               30.769231, places=6)
        self.assertAlmostEqual(
            a["required_attentive_millions"], 320.0,
            places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               492.307692, places=6)
        self.assertAlmostEqual(a["shortfall_pct"],
                               0.230769, places=6)

    def test_identities(self):
        j = jersey_sponsorship_cpm
        a = j.analyze()
        # Mas impresiones: CPM atento cae.
        cpms = [r["attentive_cpm"] for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Atento = crudo / atencion, siempre mayor.
        for r in a["ladder"]:
            self.assertAlmostEqual(
                r["attentive_cpm"],
                r["raw_cpm"] / j.ATTENTION, places=9)
            self.assertGreater(r["attentive_cpm"],
                               r["raw_cpm"])
        # A las impresiones requeridas, CPM atento = ref.
        req = j.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(req["chosen"]["attentive_cpm"],
                               j.BENCHMARK_CPM, places=9)
        self.assertAlmostEqual(req["shortfall_pct"], 0.0,
                               places=9)
        with self.assertRaises(ValueError):
            j.analyze(impressions_millions=0.0)


class TestImageBuyout(unittest.TestCase):
    def test_headlines(self):
        a = image_rights_buyout.analyze()
        self.assertAlmostEqual(a["pv_royalty"], 5.730497,
                               places=6)
        self.assertAlmostEqual(a["pv_no_hazard"], 6.484012,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.730497, places=6)
        self.assertAlmostEqual(a["breakeven_royalty"],
                               0.523515, places=6)
        self.assertEqual(a["breakeven_years"], 13)

    def test_identities(self):
        i = image_rights_buyout
        a = i.analyze()
        # Mas plazo: PV de la regalia sube.
        pvs = [r["pv_royalty"] for r in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        # Hazard resta; regalia de equilibrio empata.
        self.assertLess(a["pv_royalty"], a["pv_no_hazard"])
        self.assertAlmostEqual(
            i.royalty_pv(a["breakeven_royalty"], a["years"]),
            a["buyout"], places=9)
        # Antes del equilibrio gana el buyout; despues, no.
        self.assertLess(
            i.royalty_pv(i.ROYALTY,
                         a["breakeven_years"] - 1),
            a["buyout"])
        self.assertGreaterEqual(
            i.royalty_pv(i.ROYALTY, a["breakeven_years"]),
            a["buyout"])
        with self.assertRaises(ValueError):
            i.analyze(buyout=0.0)


class TestCatalogWave41(unittest.TestCase):
    def test_integration_and_wave41(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        rows = [e for e in catalog
                if e["w"] == 48 and e["r"] == "Deporte"]
        self.assertEqual(len(rows), 4)
        notes = " ".join(e["n"] + e["t"] for e in rows)
        for token in ("184", "61,45", "diagonal", "0,0035",
                      "185", "fingerprint", "0,902",
                      "186", "OL 75+", "sack", "5,99",
                      "187", "3-0", "60,82", "1,574"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w41 = [e for e in catalog
               if e["w"] == 41 and e["r"] == "Cruces"]
        self.assertEqual(len(w41), 4)
        for e in w41:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#brecha-siembra",
                       "#kelly-slippage",
                       "#cpm-camiseta",
                       "#buyout-imagen"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>47</option><option>48</option>"
                      "<option>49</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
