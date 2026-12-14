"""Ola 62: superficie x edad (ATP real), Kelly
descanso/final (simulacion), fundacion y datos
comunitarios (ilustrativos), catalogo 629, glosario
359. Integracion: finanzas 36 CLIX-CLXII y deporte 71
276-279 reales; finanzas 37 y deporte 72 genericas."""
import json
import os
import unittest

from crossover import (community_data_rights,
                       ensemble_surface_age_gap,
                       foundation_sponsorship,
                       kelly_half_full)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceAgeGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_age_gap.analyze(8)
        self.assertEqual(
            a["label"], "hierba favorito 4+ más viejo")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0049, places=6)
        self.assertEqual(a["rows"][0]["n"], 263)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0842, places=6)
        self.assertEqual(a["rows"][1]["n"], 242)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.194434, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["arcilla favorito 4+ más viejo"]["gap"],
            -0.0728, places=6)
        self.assertEqual(
            head["arcilla favorito 4+ más viejo"]["n"], 807)
        self.assertAlmostEqual(
            head["dura favorito 4+ más joven"]["gap"],
            0.0534, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_age_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_surface_age_gap.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_surface_age_gap.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_surface_age_gap.REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_age_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 9)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Joven positivo en las tres superficies.
            for surf in ("dura", "arcilla", "hierba"):
                self.assertGreater(
                    by[f"{surf} favorito 4+ más joven"]
                    ["gap"], 0.02)
            # Viejo negativo en dura/arcilla, no hierba.
            self.assertLess(
                by["dura favorito 4+ más viejo"]["gap"], 0)
            self.assertLess(
                by["arcilla favorito 4+ más viejo"]["gap"],
                0)
            self.assertGreater(
                by["hierba favorito 4+ más viejo"]["gap"],
                0)
        self.assertEqual(len(e.analyze(0)["rows"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(9)


class TestKellyHalfFull(unittest.TestCase):
    def test_headlines(self):
        a = kelly_half_full.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["uno_uno"]["prob"],
                               0.281955, places=6)
        self.assertAlmostEqual(c["uno_uno"]["kelly"],
                               0.016013, places=6)
        self.assertAlmostEqual(c["equis_uno"]["prob"],
                               0.157900, places=6)
        self.assertAlmostEqual(c["equis_uno"]["kelly"],
                               0.007525, places=6)
        self.assertAlmostEqual(c["equis_equis"]["prob"],
                               0.151525, places=6)
        self.assertAlmostEqual(c["equis_equis"]["kelly"],
                               0.007716, places=6)
        self.assertAlmostEqual(c["dos_dos"]["prob"],
                               0.160316, places=6)
        self.assertAlmostEqual(c["dos_dos"]["kelly"],
                               0.007646, places=6)
        self.assertAlmostEqual(
            c["uno_uno"]["breakeven_odds"], 3.546662,
            places=6)
        self.assertAlmostEqual(
            c["dos_dos"]["breakeven_odds"], 6.237678,
            places=6)

    def test_identities(self):
        k = kelly_half_full
        a = k.analyze()
        # Los nueve pares suman uno (salvo truncamiento).
        self.assertAlmostEqual(sum(a["all"].values()),
                               1.0, places=9)
        self.assertEqual(len(a["all"]), 9)
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Mas primer tiempo: 1/1 y 2/2 suben, X/1 cae.
        for key, reverse in (("uno_uno", False),
                             ("dos_dos", False),
                             ("equis_uno", True)):
            ps = [r[key]["prob"] for r in a["ladder"]]
            self.assertEqual(
                ps, sorted(ps, reverse=reverse))
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestFoundationSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = foundation_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.333333, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.165,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["foundation_attentive_cpm"],
            29.708853, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.126225, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               53.475936, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.653595, places=6)

    def test_identities(self):
        g = foundation_sponsorship
        a = g.analyze()
        cpms = [r["foundation_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Sobre la referencia, al reves de la academia
        # (ola 61); equilibrio sobre la supuesta.
        self.assertGreater(
            a["chosen"]["foundation_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertGreater(a["breakeven_legible"],
                           g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["foundation_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestCommunityDataRights(unittest.TestCase):
    def test_headlines(self):
        a = community_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.269159,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.010841,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.145639, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.603360, places=6)
        self.assertAlmostEqual(a["opt_in_cost"],
                               0.194909, places=6)
        self.assertAlmostEqual(
            a["pv_no_opt_in_haircut"], 0.464068,
            places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.849160, places=6)
        self.assertAlmostEqual(a["extension_7_to_9"],
                               0.070763, places=6)

    def test_identities(self):
        r = community_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       opt_in=a["breakeven_opt_in"]),
            a["upfront"], places=9)
        # Con adhesion declarada la participacion pierde
        # justo; sin recorte ganaria.
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave62(unittest.TestCase):
    def test_integration_and_wave62(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        fin36 = [e for e in catalog
                 if e["w"] == 36 and e["r"] == "Finanzas"]
        self.assertEqual(len(fin36), 4)
        notes = " ".join(e["n"] + e["t"] for e in fin36)
        for token in ("CLIX", "PCE", "food", "7,03",
                      "motor", "3,58", "CLX", "equipment",
                      "41,40%", "PNFI", "IP", "38,94",
                      "CLXI", "KIE", "5,458x", "8,63",
                      "IAK", "4,578x", "7,70", "CLXII",
                      "IVV", "8,524x", "14,17", "VOO",
                      "8,536x", "14,18"):
            self.assertIn(token, notes)
        spo71 = [e for e in catalog
                 if e["w"] == 71 and e["r"] == "Deporte"]
        self.assertEqual(len(spo71), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo71)
        for token in ("276", "entropy", "compactness",
                      "<100", "4,213", "1000+", "5,421",
                      "277", "entry", "opp", "rank", "LL",
                      "Top10", "-6,73", "278", "punt",
                      "playoff", "pin", "-1,04", "bombazo",
                      "+1,11", "279", "month", "inning",
                      "interaction", "+0,010"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w62 = [e for e in catalog
               if e["w"] == 62 and e["r"] == "Cruces"]
        self.assertEqual(len(w62), 4)
        for e in w62:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-edad",
                       "#kelly-descanso-final",
                       "#patrocinio-fundacion",
                       "#derechos-datos-comunitarios"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>70</option><option>71</option>"
                      "<option>72</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
