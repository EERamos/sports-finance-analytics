"""Ola 65: superficie x siembra (ATP real), Kelly marca
alguna mitad (simulacion), partido de leyendas y datos
medicos (ilustrativos), catalogo 657, glosario 377.
Integracion: deporte 74 288-291 reales; finanzas 38 y
deporte 75 genericas."""
import json
import os
import unittest

from crossover import (ensemble_surface_seed_gap,
                       kelly_score_either_half,
                       legends_match_sponsorship,
                       medical_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceSeedGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_seed_gap.analyze(10)
        self.assertEqual(
            a["label"],
            "hierba fav sembrado, rival sin semilla")
        self.assertAlmostEqual(a["rows"][0]["gap"], 0.0112,
                               places=6)
        self.assertEqual(a["rows"][0]["n"], 417)
        self.assertAlmostEqual(a["rows"][1]["gap"], 0.0374,
                               places=6)
        self.assertEqual(a["rows"][1]["n"], 563)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.19112, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["dura fav sembrado, rival sin semilla"]
            ["gap"], 0.014, places=6)
        self.assertEqual(
            head["dura fav sembrado, rival sin semilla"]
            ["n"], 2834)
        self.assertAlmostEqual(
            head["arcilla fav sembrado, rival sin semilla"]
            ["gap"], 0.0132, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_seed_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19732)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(exported["signed"],
                         ensemble_surface_seed_gap
                         .REAL["signed"])
        self.assertEqual(exported["headline"],
                         ensemble_surface_seed_gap
                         .REAL["headline"])
        self.assertEqual(exported["bins"],
                         ensemble_surface_seed_gap
                         .REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_seed_gap
        for period, total in (
                ("validación 2018-2021", 8445),
                ("test 2022-2026", 11287)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 15)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            if period.startswith("test"):
                for surf in ("dura", "arcilla", "hierba"):
                    self.assertGreater(
                        by[f"{surf} fav sembrado, rival "
                           "sin semilla"]["gap"], 0.01)
                self.assertGreater(
                    by["hierba fav sembrado, rival "
                       "sin semilla"]["gap"],
                    by["dura fav sembrado, rival "
                       "sin semilla"]["gap"])
        head = {r["label"]: r for r in e.REAL["headline"]}
        self.assertLess(
            head["arcilla fav sin semilla, rival sembrado"]
            ["gap"], -0.06)
        self.assertLess(
            head["dura fav sin semilla, rival sembrado"]
            ["gap"], -0.04)
        self.assertGreater(
            head["hierba fav sin semilla, rival sembrado"]
            ["gap"], 0.10)
        self.assertEqual(
            head["hierba fav sin semilla, rival sembrado"]
            ["n"], 50)
        self.assertEqual(len(e.analyze(0)["rows"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(15)


class TestKellyScoreEitherHalf(unittest.TestCase):
    def test_headlines(self):
        c = kelly_score_either_half.analyze()["chosen"]
        for key, prob, kelly in (
                ("equipo_marca_alguna", 0.787752, 0.010287),
                ("rival_marca_alguna", 0.683363, 0.023703),
                ("ambos_marcan_alguna", 0.538321, 0.013685),
                ("nadie_marca_alguna", 0.067206, 0.001516)):
            self.assertAlmostEqual(c[key]["prob"], prob,
                                   places=6)
            self.assertAlmostEqual(c[key]["kelly"], kelly,
                                   places=6)
        self.assertAlmostEqual(
            c["equipo_marca_alguna"]["breakeven_odds"],
            1.269435, places=6)
        self.assertAlmostEqual(
            c["nadie_marca_alguna"]["breakeven_odds"],
            14.879732, places=6)

    def test_identities(self):
        k = kelly_score_either_half
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # La fraccion no mueve ninguna linea: solo el total.
        for key in ("equipo_marca_alguna",
                    "rival_marca_alguna",
                    "ambos_marcan_alguna",
                    "nadie_marca_alguna"):
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        # Complementos e independencia entre equipos.
        p = a["all"]
        self.assertAlmostEqual(
            p["equipo_marca_alguna"]
            + (1.0 - p["equipo_marca_alguna"]), 1.0,
            places=12)
        self.assertAlmostEqual(
            p["ambos_marcan_alguna"],
            p["equipo_marca_alguna"]
            * p["rival_marca_alguna"], places=9)
        self.assertAlmostEqual(
            p["nadie_marca_alguna"],
            (1.0 - p["equipo_marca_alguna"])
            * (1.0 - p["rival_marca_alguna"]), places=9)
        for row in a["ladder"]:
            self.assertAlmostEqual(
                row["equipo_marca_alguna"]["prob"],
                p["equipo_marca_alguna"], places=9)
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestLegendsMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = legends_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.387097, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2356,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["legends_attentive_cpm"],
            19.427665, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.270233, places=6)
        self.assertAlmostEqual(a["required_raw_millions"],
                               48.180608, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.481806, places=6)

    def test_identities(self):
        g = legends_match_sponsorship
        a = g.analyze()
        cpms = [r["legends_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        self.assertLess(a["chosen"]["legends_attentive_cpm"],
                        g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["legends_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestMedicalDataRights(unittest.TestCase):
    def test_headlines(self):
        a = medical_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.345258,
                               places=6)
        self.assertAlmostEqual(a["gap"], -0.074742,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.170308, places=6)
        self.assertAlmostEqual(a["breakeven_consent"],
                               0.547417, places=6)
        self.assertAlmostEqual(a["consent_cost"],
                               0.421982, places=6)
        self.assertAlmostEqual(a["pv_no_consent_haircut"],
                               0.767239, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.817528, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.099056, places=6)

    def test_identities(self):
        r = medical_data_rights
        a = r.analyze()
        pvs = [row["pv_share"] for row in a["ladder"]]
        self.assertEqual(pvs, sorted(pvs))
        self.assertAlmostEqual(
            r.share_pv(a["breakeven_share"], a["years"]),
            a["upfront"], places=9)
        self.assertAlmostEqual(
            r.share_pv(r.SHARE, a["years"],
                       consent=a["breakeven_consent"]),
            a["upfront"], places=9)
        self.assertLess(a["pv_share"], a["upfront"])
        self.assertGreater(a["breakeven_consent"],
                           r.CONSENT)
        self.assertGreater(a["pv_no_consent_haircut"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(consent=1.5)


class TestCatalogWave65(unittest.TestCase):
    def test_integration_and_wave65(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(
            js.split("const CATALOG =  ", 1)[1]
            .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo74 = [e for e in catalog
                 if e["w"] == 74 and e["r"] == "Deporte"]
        self.assertEqual(len(spo74), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo74)
        for token in ("288", "entropy", "centroid", "mid",
                      "central", "5,230", "attack",
                      "lateral", "2,8", "289", "entry",
                      "opp", "hand", "WC", "-5,09",
                      "lefty", "290", "punt", "weekday",
                      "Thu", "final", "-0,86", "Mon",
                      "+0,67", "291", "month", "count",
                      "interaction", "-0,057"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w65 = [e for e in catalog
               if e["w"] == 65 and e["r"] == "Cruces"]
        self.assertEqual(len(w65), 4)
        for e in w65:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-siembra",
                       "#kelly-marca-alguna-mitad",
                       "#patrocinio-partido-leyendas",
                       "#derechos-datos-medicos"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>73</option><option>74</option>"
                      "<option>75</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
