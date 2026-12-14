"""Error del ensamble por superficie x brecha de altura (ola 63), real.

Misma muestra comun ATP con altura plausible (Sackmann
CC BY-NC-SA 4.0, cache hermana, corte 2026-05-25, 31.860
partidos, muestra comun 19.695), pesos congelados
0,50/0,05/0,45, sin recalibrar, validacion 2018-2021 /
test 2022-2026 declarados. Cruce superficie (dura/
arcilla/hierba, campo real) x brecha de altura firmada
del favorito (7+ cm mas alto / brecha menor de 7 cm /
7+ cm mas bajo, campos reales winner_ht/loser_ht en cm,
plausible 150-220, sin proxy); las nueve celdas con
partidos en ambos periodos. Distinto de altura sola
(ola 39), formato x altura (ola 54) y superficie x edad
(ola 62): aqui se pregunta si la prima del alto vive en
alguna superficie.

Titular honesto: la altura paga donde paga el saque.
Favorito 7+ cm mas alto: hierba +6,15 pp en validacion
(n=269) y +7,84 pp en test (n=358, Brier 0,196953),
dura +4,15 a +2,00 pp, pero arcilla +0,46 a -0,07 pp:
en arcilla el alto no esta infravalorado. Favorito 7+
cm mas bajo: hierba -5,99 a -4,74 pp (test n=202),
dura cerca de cero (-0,40/-0,27 pp) y arcilla voltea
de -2,48 a +4,07 pp (test n=654). La brecha menor de
7 cm queda cerca de cero en dura y negativa en arcilla
test (-1,24 pp), positiva en hierba (+4,76 pp test).
Confusores: altura correlacionada con saque, estilo y
superficie; celdas de hierba chicas, sin intervalos
por celda; diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-height-gap
docs/data/ensemble_surface_height_gap.json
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
HEIGHT_CATS = (("alto7", "favorito 7+ cm más alto",
                lambda d: d >= 7.0),
               ("media", "brecha menor de 7 cm",
                lambda d: -7.0 < d < 7.0),
               ("bajo7", "favorito 7+ cm más bajo",
                lambda d: d <= -7.0))
LABELS = tuple(f"{sl} {cl}" for _s, sl in SURFACES
               for _k, cl, _c in HEIGHT_CATS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-height-gap.
REAL = {'bins': [{'brier': 0.197627,
           'fav_win_rate': 0.7018,
           'gap': 0.0415,
           'height_cat': 'alto7',
           'label': 'dura favorito 7+ cm más alto',
           'mean_p_fav': 0.6603,
           'n': 1640,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.216129,
           'fav_win_rate': 0.6467,
           'gap': 0.0046,
           'height_cat': 'alto7',
           'label': 'arcilla favorito 7+ cm más alto',
           'mean_p_fav': 0.6421,
           'n': 634,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.199156,
           'fav_win_rate': 0.7138,
           'gap': 0.0615,
           'height_cat': 'alto7',
           'label': 'hierba favorito 7+ cm más alto',
           'mean_p_fav': 0.6523,
           'n': 269,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.204308,
           'fav_win_rate': 0.6863,
           'gap': 0.02,
           'height_cat': 'alto7',
           'label': 'dura favorito 7+ cm más alto',
           'mean_p_fav': 0.6663,
           'n': 2088,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.209378,
           'fav_win_rate': 0.6543,
           'gap': -0.0007,
           'height_cat': 'alto7',
           'label': 'arcilla favorito 7+ cm más alto',
           'mean_p_fav': 0.655,
           'n': 1024,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.196953,
           'fav_win_rate': 0.7263,
           'gap': 0.0784,
           'height_cat': 'alto7',
           'label': 'hierba favorito 7+ cm más alto',
           'mean_p_fav': 0.6479,
           'n': 358,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.204308,
               'fav_win_rate': 0.6863,
               'gap': 0.02,
               'height_cat': 'alto7',
               'label': 'dura favorito 7+ cm más alto',
               'mean_p_fav': 0.6663,
               'n': 2088,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.214079,
               'fav_win_rate': 0.6465,
               'gap': 0.0024,
               'height_cat': 'media',
               'label': 'dura brecha menor de 7 cm',
               'mean_p_fav': 0.6441,
               'n': 3454,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.225211,
               'fav_win_rate': 0.624,
               'gap': -0.0027,
               'height_cat': 'bajo7',
               'label': 'dura favorito 7+ cm más bajo',
               'mean_p_fav': 0.6267,
               'n': 1093,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.209378,
               'fav_win_rate': 0.6543,
               'gap': -0.0007,
               'height_cat': 'alto7',
               'label': 'arcilla favorito 7+ cm más alto',
               'mean_p_fav': 0.655,
               'n': 1024,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.223951,
               'fav_win_rate': 0.6218,
               'gap': -0.0124,
               'height_cat': 'media',
               'label': 'arcilla brecha menor de 7 cm',
               'mean_p_fav': 0.6342,
               'n': 1827,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.213634,
               'fav_win_rate': 0.6575,
               'gap': 0.0407,
               'height_cat': 'bajo7',
               'label': 'arcilla favorito 7+ cm más bajo',
               'mean_p_fav': 0.6168,
               'n': 654,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.196953,
               'fav_win_rate': 0.7263,
               'gap': 0.0784,
               'height_cat': 'alto7',
               'label': 'hierba favorito 7+ cm más alto',
               'mean_p_fav': 0.6479,
               'n': 358,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.205782,
               'fav_win_rate': 0.6835,
               'gap': 0.0476,
               'height_cat': 'media',
               'label': 'hierba brecha menor de 7 cm',
               'mean_p_fav': 0.6359,
               'n': 553,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.238244,
               'fav_win_rate': 0.5594,
               'gap': -0.0474,
               'height_cat': 'bajo7',
               'label': 'hierba favorito 7+ cm más bajo',
               'mean_p_fav': 0.6068,
               'n': 202,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_ht/loser_ht reales de la '
          'fuente (cm, plausible 150-220); sin proxy',
 'sample': 19695,
 'signed': [{'brier': 0.197627,
             'fav_win_rate': 0.7018,
             'gap': 0.0415,
             'height_cat': 'alto7',
             'label': 'dura favorito 7+ cm más alto',
             'mean_p_fav': 0.6603,
             'n': 1640,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.217255,
             'fav_win_rate': 0.6426,
             'gap': 0.0014,
             'height_cat': 'media',
             'label': 'dura brecha menor de 7 cm',
             'mean_p_fav': 0.6412,
             'n': 2440,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.223949,
             'fav_win_rate': 0.6228,
             'gap': -0.004,
             'height_cat': 'bajo7',
             'label': 'dura favorito 7+ cm más bajo',
             'mean_p_fav': 0.6268,
             'n': 1071,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.216129,
             'fav_win_rate': 0.6467,
             'gap': 0.0046,
             'height_cat': 'alto7',
             'label': 'arcilla favorito 7+ cm más alto',
             'mean_p_fav': 0.6421,
             'n': 634,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.216723,
             'fav_win_rate': 0.6515,
             'gap': 0.0242,
             'height_cat': 'media',
             'label': 'arcilla brecha menor de 7 cm',
             'mean_p_fav': 0.6273,
             'n': 1320,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.225525,
             'fav_win_rate': 0.6017,
             'gap': -0.0248,
             'height_cat': 'bajo7',
             'label': 'arcilla favorito 7+ cm más bajo',
             'mean_p_fav': 0.6265,
             'n': 482,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.199156,
             'fav_win_rate': 0.7138,
             'gap': 0.0615,
             'height_cat': 'alto7',
             'label': 'hierba favorito 7+ cm más alto',
             'mean_p_fav': 0.6523,
             'n': 269,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.208457,
             'fav_win_rate': 0.6773,
             'gap': 0.0479,
             'height_cat': 'media',
             'label': 'hierba brecha menor de 7 cm',
             'mean_p_fav': 0.6294,
             'n': 406,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.238332,
             'fav_win_rate': 0.5611,
             'gap': -0.0599,
             'height_cat': 'bajo7',
             'label': 'hierba favorito 7+ cm más bajo',
             'mean_p_fav': 0.621,
             'n': 180,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.204308,
             'fav_win_rate': 0.6863,
             'gap': 0.02,
             'height_cat': 'alto7',
             'label': 'dura favorito 7+ cm más alto',
             'mean_p_fav': 0.6663,
             'n': 2088,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.214079,
             'fav_win_rate': 0.6465,
             'gap': 0.0024,
             'height_cat': 'media',
             'label': 'dura brecha menor de 7 cm',
             'mean_p_fav': 0.6441,
             'n': 3454,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.225211,
             'fav_win_rate': 0.624,
             'gap': -0.0027,
             'height_cat': 'bajo7',
             'label': 'dura favorito 7+ cm más bajo',
             'mean_p_fav': 0.6267,
             'n': 1093,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.209378,
             'fav_win_rate': 0.6543,
             'gap': -0.0007,
             'height_cat': 'alto7',
             'label': 'arcilla favorito 7+ cm más alto',
             'mean_p_fav': 0.655,
             'n': 1024,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.223951,
             'fav_win_rate': 0.6218,
             'gap': -0.0124,
             'height_cat': 'media',
             'label': 'arcilla brecha menor de 7 cm',
             'mean_p_fav': 0.6342,
             'n': 1827,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.213634,
             'fav_win_rate': 0.6575,
             'gap': 0.0407,
             'height_cat': 'bajo7',
             'label': 'arcilla favorito 7+ cm más bajo',
             'mean_p_fav': 0.6168,
             'n': 654,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.196953,
             'fav_win_rate': 0.7263,
             'gap': 0.0784,
             'height_cat': 'alto7',
             'label': 'hierba favorito 7+ cm más alto',
             'mean_p_fav': 0.6479,
             'n': 358,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.205782,
             'fav_win_rate': 0.6835,
             'gap': 0.0476,
             'height_cat': 'media',
             'label': 'hierba brecha menor de 7 cm',
             'mean_p_fav': 0.6359,
             'n': 553,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.238244,
             'fav_win_rate': 0.5594,
             'gap': -0.0474,
             'height_cat': 'bajo7',
             'label': 'hierba favorito 7+ cm más bajo',
             'mean_p_fav': 0.6068,
             'n': 202,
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
    ht_g, ht_p) de la muestra comun con altura plausible."""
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
                wa = float(r["winner_ht"])
                la = float(r["loser_ht"])
                if not (150.0 <= wa <= 220.0
                        and 150.0 <= la <= 220.0):
                    raise ValueError("altura implausible")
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



def _cell(label, surface, height_cat, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
            "height_cat": height_cat, "period": period,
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
            for key, cl, cond in HEIGHT_CATS:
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
                     if r["height_cat"] == "alto7"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "surface y winner_ht/loser_ht reales de "
                 "la fuente (cm, plausible 150-220); "
                 "sin proxy",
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
    alto/media/bajo en cada superficie)."""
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
