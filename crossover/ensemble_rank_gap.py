"""Error del ensamble por brecha de ranking (ola 40), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Distinto de
las brechas de edad (ola 38) y altura (ola 39): el ranking
YA es un componente del ensamble, pero con peso 0,05.
Pregunta: ¿ese peso chico deja error sistematico cuando
la brecha de ranking es grande? Brecha firmada
s = log2(ranking_no_favorito / ranking_favorito): s=1 es
favorito con ranking 2x mejor, s=3 es 8x mejor, s<0 es
favorito con peor ranking. Muestra comun 2018-2026 con
ranking y >=10 partidos previos: 19.732.

Titular honesto: el ranking esta infraponderado en las
brechas grandes. En test 2022-2026 favorito 4-8x mejor
ranking (s 2-3): brecha +5,06 pp (n=1.811, Brier
0,188301); validacion +3,60 pp (n=1.297): replica.
Favorito 8x+ (s>=3): test +2,75 pp (n=1.702, Brier
0,149104), validacion +2,71 pp. Cerca (s 0,5-2) la
brecha test es ~0. Favorito con peor ranking: test
-2,25 pp (n=2.153) contra validacion +1,09 pp: no
replica, declarado. Lectura: subir el peso del ranking
ayudaria en brechas grandes y danaria cerca; es
diagnostico, no un modelo nuevo ni un re-peso validado.
Regenerable: python3 -m crossover --export-rank-gap
docs/data/ensemble_rank_gap.json
"""
import collections
import json
import math

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

# s = log2(ranking no favorito / ranking favorito).
SIGNED_BINS = ((-99.0, 0.0, "favorito peor ranking"),
               (0.0, 0.5, "favorito ranking 1-1,4x mejor"),
               (0.5, 1.0, "favorito ranking 1,4-2x mejor"),
               (1.0, 2.0, "favorito ranking 2-4x mejor"),
               (2.0, 3.0, "favorito ranking 4-8x mejor"),
               (3.0, 99.0, "favorito ranking 8x+ mejor"))
ABS_BINS = ((0.0, 10.0, "0-10 puestos"),
            (10.0, 30.0, "10-30 puestos"),
            (30.0, 75.0, "30-75 puestos"),
            (75.0, 99999.0, "75+ puestos"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-rank-gap (ver docstring).
REAL = {'absolute': [{'brier': 0.236835,
               'fav_win_rate': 0.603,
               'gap': 0.0132,
               'label': '0-10 puestos',
               'mean_p_fav': 0.5898,
               'n': 1214,
               'period': 'validación 2018-2021'},
              {'brier': 0.224687,
               'fav_win_rate': 0.6248,
               'gap': 0.0163,
               'label': '10-30 puestos',
               'mean_p_fav': 0.6085,
               'n': 2423,
               'period': 'validación 2018-2021'},
              {'brier': 0.210456,
               'fav_win_rate': 0.6621,
               'gap': 0.0065,
               'label': '30-75 puestos',
               'mean_p_fav': 0.6556,
               'n': 3090,
               'period': 'validación 2018-2021'},
              {'brier': 0.189242,
               'fav_win_rate': 0.713,
               'gap': 0.0234,
               'label': '75+ puestos',
               'mean_p_fav': 0.6896,
               'n': 1718,
               'period': 'validación 2018-2021'},
              {'brier': 0.231042,
               'fav_win_rate': 0.593,
               'gap': 0.002,
               'label': '0-10 puestos',
               'mean_p_fav': 0.591,
               'n': 1597,
               'period': 'test 2022-2026'},
              {'brier': 0.227319,
               'fav_win_rate': 0.6162,
               'gap': 0.001,
               'label': '10-30 puestos',
               'mean_p_fav': 0.6152,
               'n': 3108,
               'period': 'test 2022-2026'},
              {'brier': 0.207975,
               'fav_win_rate': 0.6722,
               'gap': 0.0132,
               'label': '30-75 puestos',
               'mean_p_fav': 0.659,
               'n': 4122,
               'period': 'test 2022-2026'},
              {'brier': 0.195511,
               'fav_win_rate': 0.7024,
               'gap': 0.0158,
               'label': '75+ puestos',
               'mean_p_fav': 0.6866,
               'n': 2460,
               'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.192497,
               'fav_win_rate': 0.7271,
               'gap': 0.036,
               'label': 'favorito ranking 4-8x mejor',
               'mean_p_fav': 0.6911,
               'n': 1297,
               'period': 'validación 2018-2021'},
              {'brier': 0.140271,
               'fav_win_rate': 0.8145,
               'gap': 0.0271,
               'label': 'favorito ranking 8x+ mejor',
               'mean_p_fav': 0.7874,
               'n': 1170,
               'period': 'validación 2018-2021'},
              {'brier': 0.241448,
               'fav_win_rate': 0.5722,
               'gap': 0.0109,
               'label': 'favorito peor ranking',
               'mean_p_fav': 0.5613,
               'n': 1571,
               'period': 'validación 2018-2021'},
              {'brier': 0.188301,
               'fav_win_rate': 0.746,
               'gap': 0.0506,
               'label': 'favorito ranking 4-8x mejor',
               'mean_p_fav': 0.6954,
               'n': 1811,
               'period': 'test 2022-2026'},
              {'brier': 0.149104,
               'fav_win_rate': 0.8055,
               'gap': 0.0275,
               'label': 'favorito ranking 8x+ mejor',
               'mean_p_fav': 0.778,
               'n': 1702,
               'period': 'test 2022-2026'},
              {'brier': 0.245107,
               'fav_win_rate': 0.5448,
               'gap': -0.0225,
               'label': 'favorito peor ranking',
               'mean_p_fav': 0.5673,
               'n': 2153,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19732,
 'signed': [{'brier': 0.241448,
             'fav_win_rate': 0.5722,
             'gap': 0.0109,
             'label': 'favorito peor ranking',
             'mean_p_fav': 0.5613,
             'n': 1571,
             'period': 'validación 2018-2021'},
            {'brier': 0.243575,
             'fav_win_rate': 0.5854,
             'gap': 0.0034,
             'label': 'favorito ranking 1-1,4x mejor',
             'mean_p_fav': 0.582,
             'n': 1112,
             'period': 'validación 2018-2021'},
            {'brier': 0.232395,
             'fav_win_rate': 0.6047,
             'gap': 0.0052,
             'label': 'favorito ranking 1,4-2x mejor',
             'mean_p_fav': 0.5995,
             'n': 1242,
             'period': 'validación 2018-2021'},
            {'brier': 0.221515,
             'fav_win_rate': 0.643,
             'gap': 0.0052,
             'label': 'favorito ranking 2-4x mejor',
             'mean_p_fav': 0.6378,
             'n': 2053,
             'period': 'validación 2018-2021'},
            {'brier': 0.192497,
             'fav_win_rate': 0.7271,
             'gap': 0.036,
             'label': 'favorito ranking 4-8x mejor',
             'mean_p_fav': 0.6911,
             'n': 1297,
             'period': 'validación 2018-2021'},
            {'brier': 0.140271,
             'fav_win_rate': 0.8145,
             'gap': 0.0271,
             'label': 'favorito ranking 8x+ mejor',
             'mean_p_fav': 0.7874,
             'n': 1170,
             'period': 'validación 2018-2021'},
            {'brier': 0.245107,
             'fav_win_rate': 0.5448,
             'gap': -0.0225,
             'label': 'favorito peor ranking',
             'mean_p_fav': 0.5673,
             'n': 2153,
             'period': 'test 2022-2026'},
            {'brier': 0.236882,
             'fav_win_rate': 0.5944,
             'gap': 0.0082,
             'label': 'favorito ranking 1-1,4x mejor',
             'mean_p_fav': 0.5862,
             'n': 1319,
             'period': 'test 2022-2026'},
            {'brier': 0.235765,
             'fav_win_rate': 0.6035,
             'gap': -0.001,
             'label': 'favorito ranking 1,4-2x mejor',
             'mean_p_fav': 0.6045,
             'n': 1561,
             'period': 'test 2022-2026'},
            {'brier': 0.222813,
             'fav_win_rate': 0.6348,
             'gap': 0.0001,
             'label': 'favorito ranking 2-4x mejor',
             'mean_p_fav': 0.6347,
             'n': 2741,
             'period': 'test 2022-2026'},
            {'brier': 0.188301,
             'fav_win_rate': 0.746,
             'gap': 0.0506,
             'label': 'favorito ranking 4-8x mejor',
             'mean_p_fav': 0.6954,
             'n': 1811,
             'period': 'test 2022-2026'},
            {'brier': 0.149104,
             'fav_win_rate': 0.8055,
             'gap': 0.0275,
             'label': 'favorito ranking 8x+ mejor',
             'mean_p_fav': 0.778,
             'n': 1702,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, rank_g,
    rank_p) de la muestra comun con ranking."""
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
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, wr, lr))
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


def _cell(label, period, ps):
    m = _metrics(ps)
    return {"label": label, "period": period, "n": m["n"],
            "brier": m["brier"],
            "fav_win_rate": m["fav_win_rate"],
            "mean_p_fav": m["mean_p_fav"],
            "gap": round(m["fav_win_rate"]
                         - m["mean_p_fav"], 6)}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data = _collect(rows)
    signed, absolute, headline = [], [], []
    for period, years in PERIODS:
        recs = []
        for year, p, wr, lr in data:
            if year in years:
                fr, dr = (wr, lr) if p >= 0.5 else (lr, wr)
                recs.append((p, math.log2(dr / fr),
                             abs(wr - lr)))
        for lo, hi, label in SIGNED_BINS:
            ps = [p for p, d, _a in recs if lo <= d < hi]
            if ps:
                signed.append(_cell(label, period, ps))
        for lo, hi, label in ABS_BINS:
            ps = [p for p, _d, a in recs if lo <= a < hi]
            if ps:
                absolute.append(_cell(label, period, ps))
        for label, cond in (
                ("favorito ranking 4-8x mejor",
                 lambda d: 2.0 <= d < 3.0),
                ("favorito ranking 8x+ mejor",
                 lambda d: d >= 3.0),
                ("favorito peor ranking",
                 lambda d: d < 0.0)):
            ps = [p for p, d, _a in recs if cond(d)]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "absolute": absolute, "headline": headline}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "sample": data["sample"], "signed": data["signed"],
        "absolute": data["absolute"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=4):
    """Tramo firmado real (0 favorito peor ranking ...
    5 favorito 8x+ mejor; 4 = 4-8x mejor)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(SIGNED_BINS):
        raise ValueError("tramo fuera de la tabla")
    label = SIGNED_BINS[index][2]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "absolute": REAL["absolute"],
            "headline": REAL["headline"]}
