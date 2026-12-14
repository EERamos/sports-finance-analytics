"""Error del ensamble por superficie x brecha de edad (ola 62), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce superficie
(dura/arcilla/hierba, campo real) x brecha de edad
firmada del favorito (4+ mas joven / brecha menor de 4 /
4+ mas viejo, campos reales winner_age/loser_age, sin
proxy). Distinto de edad sola (ola 38), formato x edad
(ola 53) y superficie x manos (ola 61): aqui se pregunta
si la edad firmada vive en alguna superficie. Muestra
comun 19.732, todas las celdas con partidos.

Titular honesto: la edad firmada replica en dura y
arcilla, y hierba es la excepcion del veterano.
Favorito 4+ mas joven: +4,46/+5,88/+2,43 pp en
validacion (dura/arcilla/hierba) y +5,34/+5,12/+4,00 pp
en test, infravalorado en las tres superficies.
Favorito 4+ mas viejo: dura -4,13 a -5,15 pp y arcilla
-4,88 a -7,28 pp (test n=807, Brier 0,238143), pero
hierba +0,49 pp en validacion (n=263) y +8,42 pp en
test (n=242, Brier 0,194434): el veterano de hierba no
sigue el patron, con celdas chicas. La brecha menor de
4 queda cerca de cero en test en dura/arcilla
(+0,94/+0,89 pp) y +2,06 pp en hierba. Confusores:
superficie correlacionada con formato y calendario,
edad con nivel, celdas de hierba chicas, sin intervalos
por celda; diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-age-gap
docs/data/ensemble_surface_age_gap.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
AGE_CATS = (("joven4", "favorito 4+ más joven",
             lambda d: d <= -4.0),
            ("media", "brecha menor de 4 años",
             lambda d: -4.0 < d < 4.0),
            ("viejo4", "favorito 4+ más viejo",
             lambda d: d >= 4.0))
LABELS = tuple(f"{sl} {cl}" for _s, sl in SURFACES
               for _k, cl, _c in AGE_CATS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-age-gap.
REAL = {'bins': [{'age_cat': 'viejo4',
           'brier': 0.218966,
           'fav_win_rate': 0.6116,
           'gap': -0.0413,
           'label': 'dura favorito 4+ más viejo',
           'mean_p_fav': 0.6529,
           'n': 1429,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'age_cat': 'viejo4',
           'brier': 0.224728,
           'fav_win_rate': 0.5917,
           'gap': -0.0488,
           'label': 'arcilla favorito 4+ más viejo',
           'mean_p_fav': 0.6405,
           'n': 676,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'age_cat': 'viejo4',
           'brier': 0.205372,
           'fav_win_rate': 0.6464,
           'gap': 0.0049,
           'label': 'hierba favorito 4+ más viejo',
           'mean_p_fav': 0.6415,
           'n': 263,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'age_cat': 'viejo4',
           'brier': 0.229174,
           'fav_win_rate': 0.5957,
           'gap': -0.0515,
           'label': 'dura favorito 4+ más viejo',
           'mean_p_fav': 0.6472,
           'n': 1494,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'age_cat': 'viejo4',
           'brier': 0.238143,
           'fav_win_rate': 0.5551,
           'gap': -0.0728,
           'label': 'arcilla favorito 4+ más viejo',
           'mean_p_fav': 0.6279,
           'n': 807,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'age_cat': 'viejo4',
           'brier': 0.194434,
           'fav_win_rate': 0.7107,
           'gap': 0.0842,
           'label': 'hierba favorito 4+ más viejo',
           'mean_p_fav': 0.6265,
           'n': 242,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'headline': [{'age_cat': 'joven4',
               'brier': 0.195966,
               'fav_win_rate': 0.7085,
               'gap': 0.0534,
               'label': 'dura favorito 4+ más joven',
               'mean_p_fav': 0.6551,
               'n': 1777,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'age_cat': 'media',
               'brier': 0.21445,
               'fav_win_rate': 0.6543,
               'gap': 0.0094,
               'label': 'dura brecha menor de 4 años',
               'mean_p_fav': 0.6449,
               'n': 3373,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'age_cat': 'viejo4',
               'brier': 0.229174,
               'fav_win_rate': 0.5957,
               'gap': -0.0515,
               'label': 'dura favorito 4+ más viejo',
               'mean_p_fav': 0.6472,
               'n': 1494,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'age_cat': 'joven4',
               'brier': 0.19897,
               'fav_win_rate': 0.6991,
               'gap': 0.0512,
               'label': 'arcilla favorito 4+ más joven',
               'mean_p_fav': 0.6479,
               'n': 934,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'age_cat': 'media',
               'brier': 0.21761,
               'fav_win_rate': 0.6445,
               'gap': 0.0089,
               'label': 'arcilla brecha menor de 4 años',
               'mean_p_fav': 0.6356,
               'n': 1789,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'age_cat': 'viejo4',
               'brier': 0.238143,
               'fav_win_rate': 0.5551,
               'gap': -0.0728,
               'label': 'arcilla favorito 4+ más viejo',
               'mean_p_fav': 0.6279,
               'n': 807,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'age_cat': 'joven4',
               'brier': 0.200384,
               'fav_win_rate': 0.6937,
               'gap': 0.04,
               'label': 'hierba favorito 4+ más joven',
               'mean_p_fav': 0.6537,
               'n': 333,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'age_cat': 'media',
               'brier': 0.220542,
               'fav_win_rate': 0.6468,
               'gap': 0.0206,
               'label': 'hierba brecha menor de 4 años',
               'mean_p_fav': 0.6262,
               'n': 538,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'age_cat': 'viejo4',
               'brier': 0.194434,
               'fav_win_rate': 0.7107,
               'gap': 0.0842,
               'label': 'hierba favorito 4+ más viejo',
               'mean_p_fav': 0.6265,
               'n': 242,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_age/loser_age reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'age_cat': 'joven4',
             'brier': 0.20948,
             'fav_win_rate': 0.6849,
             'gap': 0.0446,
             'label': 'dura favorito 4+ más joven',
             'mean_p_fav': 0.6403,
             'n': 1447,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'age_cat': 'media',
             'brier': 0.210114,
             'fav_win_rate': 0.6687,
             'gap': 0.0273,
             'label': 'dura brecha menor de 4 años',
             'mean_p_fav': 0.6414,
             'n': 2276,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'age_cat': 'viejo4',
             'brier': 0.218966,
             'fav_win_rate': 0.6116,
             'gap': -0.0413,
             'label': 'dura favorito 4+ más viejo',
             'mean_p_fav': 0.6529,
             'n': 1429,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'age_cat': 'joven4',
             'brier': 0.211846,
             'fav_win_rate': 0.6862,
             'gap': 0.0588,
             'label': 'arcilla favorito 4+ más joven',
             'mean_p_fav': 0.6274,
             'n': 647,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'age_cat': 'media',
             'brier': 0.217987,
             'fav_win_rate': 0.6436,
             'gap': 0.0161,
             'label': 'arcilla brecha menor de 4 años',
             'mean_p_fav': 0.6275,
             'n': 1114,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'age_cat': 'viejo4',
             'brier': 0.224728,
             'fav_win_rate': 0.5917,
             'gap': -0.0488,
             'label': 'arcilla favorito 4+ más viejo',
             'mean_p_fav': 0.6405,
             'n': 676,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'age_cat': 'joven4',
             'brier': 0.224158,
             'fav_win_rate': 0.6516,
             'gap': 0.0243,
             'label': 'hierba favorito 4+ más joven',
             'mean_p_fav': 0.6273,
             'n': 221,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'age_cat': 'media',
             'brier': 0.209004,
             'fav_win_rate': 0.6855,
             'gap': 0.0511,
             'label': 'hierba brecha menor de 4 años',
             'mean_p_fav': 0.6344,
             'n': 372,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'age_cat': 'viejo4',
             'brier': 0.205372,
             'fav_win_rate': 0.6464,
             'gap': 0.0049,
             'label': 'hierba favorito 4+ más viejo',
             'mean_p_fav': 0.6415,
             'n': 263,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'age_cat': 'joven4',
             'brier': 0.195966,
             'fav_win_rate': 0.7085,
             'gap': 0.0534,
             'label': 'dura favorito 4+ más joven',
             'mean_p_fav': 0.6551,
             'n': 1777,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'age_cat': 'media',
             'brier': 0.21445,
             'fav_win_rate': 0.6543,
             'gap': 0.0094,
             'label': 'dura brecha menor de 4 años',
             'mean_p_fav': 0.6449,
             'n': 3373,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'age_cat': 'viejo4',
             'brier': 0.229174,
             'fav_win_rate': 0.5957,
             'gap': -0.0515,
             'label': 'dura favorito 4+ más viejo',
             'mean_p_fav': 0.6472,
             'n': 1494,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'age_cat': 'joven4',
             'brier': 0.19897,
             'fav_win_rate': 0.6991,
             'gap': 0.0512,
             'label': 'arcilla favorito 4+ más joven',
             'mean_p_fav': 0.6479,
             'n': 934,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'age_cat': 'media',
             'brier': 0.21761,
             'fav_win_rate': 0.6445,
             'gap': 0.0089,
             'label': 'arcilla brecha menor de 4 años',
             'mean_p_fav': 0.6356,
             'n': 1789,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'age_cat': 'viejo4',
             'brier': 0.238143,
             'fav_win_rate': 0.5551,
             'gap': -0.0728,
             'label': 'arcilla favorito 4+ más viejo',
             'mean_p_fav': 0.6279,
             'n': 807,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'age_cat': 'joven4',
             'brier': 0.200384,
             'fav_win_rate': 0.6937,
             'gap': 0.04,
             'label': 'hierba favorito 4+ más joven',
             'mean_p_fav': 0.6537,
             'n': 333,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'age_cat': 'media',
             'brier': 0.220542,
             'fav_win_rate': 0.6468,
             'gap': 0.0206,
             'label': 'hierba brecha menor de 4 años',
             'mean_p_fav': 0.6262,
             'n': 538,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'age_cat': 'viejo4',
             'brier': 0.194434,
             'fav_win_rate': 0.7107,
             'gap': 0.0842,
             'label': 'hierba favorito 4+ más viejo',
             'mean_p_fav': 0.6265,
             'n': 242,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, superficie,
    edad_g, edad_p) de la muestra comun."""
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = []
    for r in rows:
        t = _ordinal(r["tourney_date"])
        for pid in (r["winner_id"], r["loser_id"]):
            if pid in elo:
                f = 0.5 ** (max(0, t - last[pid])
                            / (365.25 * HALF_LIFE))
                elo[pid] = 1500.0 + (elo[pid] - 1500.0) * f
                for s in surf.get(pid, {}):
                    surf[pid][s] = 1500.0 + (surf[pid][s]
                                             - 1500.0) * f
            last[pid] = t
        wn, ln = r["winner_id"], r["loser_id"]
        s = r["surface"] if r["surface"] in ("Hard", "Clay",
                                             "Grass") else "Hard"
        ew, el = elo.get(wn, 1500.0), elo.get(ln, 1500.0)
        sw = surf.get(wn, {}).get(s, 1500.0)
        sl = surf.get(ln, {}).get(s, 1500.0)
        diff = (1 - W_SURFACE) * (ew - el) \
            + W_SURFACE * (sw - sl)
        p_elo = 1.0 / (1.0 + 10.0 ** (-diff / 400.0))
        p_w = serve_point_prob(serve.get(wn, 0.0),
                               ret.get(ln, 0.0))
        p_l = serve_point_prob(serve.get(ln, 0.0),
                               ret.get(wn, 0.0))
        p_sr = match_prob(0.5 * (p_w + (1.0 - p_l)), BETA_SR)
        year = int(r["tourney_date"][:4])
        if year >= 2018 and played[wn] >= 10 \
                and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
                wa = float(r["winner_age"])
                la = float(r["loser_age"])
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, r["surface"], wa, la))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p_elo)
        elo[ln] = el - K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p_elo)
        played[wn] += 1
        played[ln] += 1
        for pid, opp, pre, expected in (
                (wn, ln, "w", p_w), (ln, wn, "l", p_l)):
            sv = _num(r.get(pre + "_svpt"))
            w1 = _num(r.get(pre + "_1stWon"))
            w2 = _num(r.get(pre + "_2ndWon"))
            if sv and w1 is not None and w2 is not None:
                err = (w1 + w2) / sv - expected
                serve[pid] = serve.get(pid, 0.0) + K_SR * err
                ret[opp] = ret.get(opp, 0.0) - K_SR * err
    return data



def _cell(label, surface, age_cat, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
            "age_cat": age_cat, "period": period,
            "n": m["n"], "brier": m["brier"],
            "fav_win_rate": m["fav_win_rate"],
            "mean_p_fav": m["mean_p_fav"],
            "gap": round(m["fav_win_rate"]
                         - m["mean_p_fav"], 6)}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data = _collect(rows)
    signed = []
    for period, years in PERIODS:
        recs = []
        for year, p, surface, wa, la in data:
            if year in years:
                d = (wa - la) if p >= 0.5 else (la - wa)
                recs.append((p, surface, d))
        for surface, sl in SURFACES:
            for key, cl, cond in AGE_CATS:
                ps = [p for p, s, d in recs
                      if s == surface and cond(d)]
                if ps:
                    signed.append(_cell(
                        f"{sl} {cl}", surface, key,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed
                     if r["age_cat"] == "viejo4"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "surface y winner_age/loser_age reales "
                 "de la fuente; sin proxy",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "sample": data["sample"], "signed": data["signed"],
        "bins": data["bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=8):
    """Celda real (0-2 dura, 3-5 arcilla, 6-8 hierba;
    joven/media/viejo en cada superficie)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(LABELS):
        raise ValueError("celda fuera de la tabla")
    label = LABELS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
