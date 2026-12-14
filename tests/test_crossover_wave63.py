"""Ola 63: superficie x altura (ATP real), Kelly ambas
mitades (simulacion), partido benefico y datos de
voluntarios (ilustrativos), catalogo 637, glosario
365. Integracion: deporte 72 280-283 real; finanzas
37 y deporte 73 genericas."""
import json
import os
import unittest

from crossover import (charity_match_sponsorship,
                       ensemble_surface_height_gap,
                       kelly_both_halves,
                       volunteer_data_rights)

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")


class TestSurfaceHeightGap(unittest.TestCase):
    def test_real_table_and_export(self):
        a = ensemble_surface_height_gap.analyze(6)
        self.assertEqual(
            a["label"], "hierba favorito 7+ cm más alto")
        self.assertAlmostEqual(a["rows"][0]["gap"],
                               0.0615, places=6)
        self.assertEqual(a["rows"][0]["n"], 269)
        self.assertAlmostEqual(a["rows"][1]["gap"],
                               0.0784, places=6)
        self.assertEqual(a["rows"][1]["n"], 358)
        self.assertAlmostEqual(a["rows"][1]["brier"],
                               0.196953, places=6)
        head = {r["label"]: r for r in a["headline"]}
        self.assertAlmostEqual(
            head["arcilla favorito 7+ cm más alto"]["gap"],
            -0.0007, places=6)
        self.assertEqual(
            head["arcilla favorito 7+ cm más alto"]["n"],
            1024)
        self.assertAlmostEqual(
            head["dura favorito 7+ cm más alto"]["gap"],
            0.02, places=6)
        with open(os.path.join(
                DOCS, "data",
                "ensemble_surface_height_gap.json"),
                encoding="utf-8") as f:
            exported = json.load(f)
        self.assertEqual(exported["matches"], 31860)
        self.assertEqual(exported["cutoff"], "2026-05-25")
        self.assertEqual(exported["sample"], 19695)
        self.assertIn("sin proxy", exported["proxy"])
        self.assertEqual(
            exported["signed"],
            ensemble_surface_height_gap.REAL["signed"])
        self.assertEqual(
            exported["headline"],
            ensemble_surface_height_gap.REAL["headline"])
        self.assertEqual(
            exported["bins"],
            ensemble_surface_height_gap.REAL["bins"])

    def test_identities(self):
        e = ensemble_surface_height_gap
        for period, total in (
                ("validación 2018-2021", 8442),
                ("test 2022-2026", 11253)):
            rows = [r for r in e.REAL["signed"]
                    if r["period"] == period]
            self.assertEqual(len(rows), 9)
            self.assertEqual(sum(r["n"] for r in rows),
                             total)
            by = {r["label"]: r for r in rows}
            # Alto positivo en hierba/dura, no arcilla.
            self.assertGreater(
                by["hierba favorito 7+ cm más alto"]
                ["gap"], 0.06)
            self.assertGreater(
                by["dura favorito 7+ cm más alto"]["gap"],
                0.01)
            self.assertLess(
                abs(by["arcilla favorito 7+ cm más alto"]
                    ["gap"]), 0.01)
            # Bajo castiga en hierba en ambos periodos.
            self.assertLess(
                by["hierba favorito 7+ cm más bajo"]
                ["gap"], -0.04)
        self.assertEqual(len(e.analyze(0)["rows"]), 2)
        with self.assertRaises(ValueError):
            e.analyze(9)


class TestKellyBothHalves(unittest.TestCase):
    def test_headlines(self):
        a = kelly_both_halves.analyze()
        c = a["chosen"]
        self.assertAlmostEqual(c["equipo_ambas"]["prob"],
                               0.133481, places=6)
        self.assertAlmostEqual(c["equipo_ambas"]["kelly"],
                               0.006052, places=6)
        self.assertAlmostEqual(c["rival_ambas"]["prob"],
                               0.059624, places=6)
        self.assertAlmostEqual(c["rival_ambas"]["kelly"],
                               0.002631, places=6)
        self.assertAlmostEqual(c["empate_ambas"]["prob"],
                               0.151525, places=6)
        self.assertAlmostEqual(c["empate_ambas"]["kelly"],
                               0.007716, places=6)
        self.assertAlmostEqual(c["marca_ambas"]["prob"],
                               0.288072, places=6)
        self.assertAlmostEqual(c["marca_ambas"]["kelly"],
                               0.014253, places=6)
        self.assertAlmostEqual(
            c["equipo_ambas"]["breakeven_odds"], 7.491695,
            places=6)
        self.assertAlmostEqual(
            c["marca_ambas"]["breakeven_odds"], 3.471355,
            places=6)

    def test_identities(self):
        k = kelly_both_halves
        a = k.analyze()
        for terms in a["chosen"].values():
            be = terms["breakeven_odds"]
            ev = terms["prob"] * (be - 1.0) \
                - (1.0 - terms["prob"])
            self.assertAlmostEqual(ev, 0.0, places=9)
        # Simetria f <-> 1-f y maximo al 50 % (ganar
        # ambas); empate ambas minimo al 50 %.
        for key in ("equipo_ambas", "rival_ambas",
                    "empate_ambas", "marca_ambas"):
            self.assertAlmostEqual(
                k.probabilities(first_half_share=0.35)[key],
                k.probabilities(first_half_share=0.65)[key],
                places=9)
        ps = [r["equipo_ambas"]["prob"]
              for r in a["ladder"]]
        self.assertEqual(ps[3], max(ps))
        self.assertEqual(ps[:4], sorted(ps[:4]))
        self.assertAlmostEqual(ps[2], ps[4], places=9)
        es = [r["empate_ambas"]["prob"]
              for r in a["ladder"]]
        self.assertEqual(es[3], min(es))
        self.assertEqual(es[:4], sorted(es[:4], reverse=True))
        with self.assertRaises(ValueError):
            k.analyze(first_half_share=1.0)
        with self.assertRaises(ValueError):
            k.line_terms("portero")


class TestCharityMatchSponsorship(unittest.TestCase):
    def test_headlines(self):
        a = charity_match_sponsorship.analyze()
        self.assertAlmostEqual(a["chosen"]["raw_cpm"],
                               3.666667, places=6)
        self.assertAlmostEqual(
            a["chosen"]["effective_visibility"], 0.2356,
            places=9)
        self.assertAlmostEqual(
            a["chosen"]["charity_attentive_cpm"],
            21.615418, places=6)
        self.assertAlmostEqual(a["value_at_benchmark"],
                               0.254448, places=9)
        self.assertAlmostEqual(a["required_raw_millions"],
                               51.877004, places=6)
        self.assertAlmostEqual(a["breakeven_legible"],
                               0.536062, places=6)

    def test_identities(self):
        g = charity_match_sponsorship
        a = g.analyze()
        cpms = [r["charity_attentive_cpm"]
                for r in a["ladder"]]
        self.assertEqual(cpms, sorted(cpms, reverse=True))
        # Bajo la referencia, al reves de la fundacion
        # (ola 62); equilibrio bajo la supuesta.
        self.assertLess(
            a["chosen"]["charity_attentive_cpm"],
            g.BENCHMARK_CPM)
        self.assertLess(a["breakeven_legible"], g.LEGIBLE)
        req = g.analyze(
            impressions_millions=a["required_raw_millions"])
        self.assertAlmostEqual(
            req["chosen"]["charity_attentive_cpm"],
            g.BENCHMARK_CPM, places=9)
        with self.assertRaises(ValueError):
            g.analyze(impressions_millions=0.0)
        with self.assertRaises(ValueError):
            g.effective_visibility(1.5)


class TestVolunteerDataRights(unittest.TestCase):
    def test_headlines(self):
        a = volunteer_data_rights.analyze()
        self.assertAlmostEqual(a["pv_share"], 0.183636,
                               places=6)
        self.assertAlmostEqual(a["gap"], 0.003636,
                               places=6)
        self.assertAlmostEqual(a["breakeven_share"],
                               0.127426, places=6)
        self.assertAlmostEqual(a["breakeven_opt_in"],
                               0.646933, places=6)
        self.assertAlmostEqual(a["opt_in_cost"],
                               0.094600, places=6)
        self.assertAlmostEqual(
            a["pv_no_opt_in_haircut"], 0.278236, places=6)
        self.assertAlmostEqual(a["tail_share_after_year1"],
                               0.821603, places=6)
        self.assertAlmostEqual(a["extension_6_to_8"],
                               0.054747, places=6)

    def test_identities(self):
        r = volunteer_data_rights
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
        # Con adhesion declarada la participacion gana
        # justo; equilibrio bajo el declarado.
        self.assertGreater(a["pv_share"], a["upfront"])
        self.assertLess(a["breakeven_opt_in"], r.OPT_IN)
        self.assertGreater(a["pv_no_opt_in_haircut"],
                           a["upfront"])
        with self.assertRaises(ValueError):
            r.analyze(upfront=0.0)
        with self.assertRaises(ValueError):
            r.analyze(opt_in=1.5)


class TestCatalogWave63(unittest.TestCase):
    def test_integration_and_wave63(self):
        with open(os.path.join(DOCS, "catalog.js"),
                  encoding="utf-8") as f:
            js = f.read()
        catalog = json.loads(js.split("const CATALOG =  ", 1)[1]
                             .split(";\nfunction", 1)[0])
        self.assertEqual(len(catalog), 893)
        spo72 = [e for e in catalog
                 if e["w"] == 72 and e["r"] == "Deporte"]
        self.assertEqual(len(spo72), 4)
        notes = " ".join(e["n"] + e["t"] for e in spo72)
        for token in ("280", "entropy", "perimeter",
                      "<120", "4,500", "peak", "120-200",
                      "5,295", "281", "entry", "opp",
                      "age", "vs33+", "Q", "-4,12", "WC",
                      "-4,27", "LL", "-4,31", "282",
                      "punt", "playoff", "round",
                      "late-early", "medio", "+5,37",
                      "small", "283", "month", "bases",
                      "interaction", "0,000"):
            self.assertIn(token, notes)
        for wave, repo in ((55, "Finanzas"),
                           (96, "Deporte")):
            gen = [e for e in catalog
                   if e["w"] == wave and e["r"] == repo]
            self.assertEqual(len(gen), 1)
            self.assertIn("en construcción", gen[0]["t"])
        w63 = [e for e in catalog
               if e["w"] == 63 and e["r"] == "Cruces"]
        self.assertEqual(len(w63), 4)
        for e in w63:
            self.assertIn("en curso", e["s"].lower(), e["t"])
        with open(os.path.join(DOCS, "index.html"),
                  encoding="utf-8") as f:
            html = f.read()
        for anchor in ("#superficie-altura",
                       "#kelly-ambas-mitades",
                       "#patrocinio-partido-benefico",
                       "#derechos-datos-voluntarios"):
            self.assertIn(f'id="{anchor[1:]}"', html)
            self.assertGreaterEqual(
                html.count(f'href="{anchor}"'), 2)
        self.assertIn("893 piezas", html)
        self.assertIn("olas 3–86", html)
        self.assertIn("<option>71</option><option>72</option>"
                      "<option>73</option>", html)
        with open(os.path.join(DOCS, "glosario.html"),
                  encoding="utf-8") as f:
            gloss = f.read()
        self.assertEqual(gloss.count("gloss-item"), 503)
        self.assertIn("503 entradas", gloss)


if __name__ == "__main__":
    unittest.main()
