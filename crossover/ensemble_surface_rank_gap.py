"""Error del ensamble por superficie x brecha de ranking (ola 64), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
superficie (dura/arcilla/hierba, campo real) x brecha de
ranking firmada s = log2(ranking_no_favorito /
ranking_favorito) en cuatro tramos (favorito peor ranking
s<0, 1-2x mejor 0<=s<1, 2-4x mejor 1<=s<2, 4x+ mejor
s>=2), campos reales surface y winner_rank/loser_rank,
sin proxy; las doce celdas con partidos en ambos
periodos. Distinto de brecha de ranking sola (ola 40),
formato x ranking (ola 55) y superficie x altura
(ola 63): aqui se pregunta si la infraponderacion del
ranking en brechas grandes vive en alguna superficie.
Titular honesto: la infraponderacion del ranking en
brechas grandes vive en todas las superficies, mas en
hierba y arcilla. Favorito ranking 4x+ mejor: hierba
+3,83 pp en validacion (n=252) y +6,73 pp en test
(n=362, Brier 0,161794), arcilla +3,63 a +5,18 pp
(test n=1.045) y dura +2,87 a +2,85 pp (test n=2.106).
El favorito con peor ranking en test castiga en
arcilla (-4,49 pp, n=712) y dura (-1,85 pp), pero no
en hierba (+3,12 pp, n=204, celda chica); el medio
1-2x/2-4x test queda entre -1,44 y +2,85 pp.
Confusores: ranking correlaciona con siembra, formato y
superficie; celdas de hierba chicas, sin intervalos por
celda; diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-rank-gap
docs/data/ensemble_surface_rank_gap.json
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

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
RANK_BINS = ("fav peor ranking", "fav ranking 1-2x mejor",
             "fav ranking 2-4x mejor",
             "fav ranking 4x+ mejor")
LABELS = tuple(f"{sl} {b}" for _s, sl in SURFACES
               for b in RANK_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))


def _rank_bin(s):
    if s < 0.0:
        return RANK_BINS[0]
    if s < 1.0:
        return RANK_BINS[1]
    if s < 2.0:
        return RANK_BINS[2]
    return RANK_BINS[3]


# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-rank-gap.
REAL = {'bins': [{'brier': 0.169108,
           'fav_win_rate': 0.7688,
           'gap': 0.0287,
           'label': 'dura fav ranking 4x+ mejor',
           'mean_p_fav': 0.7401,
           'n': 1540,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav ranking 4x+ mejor',
           'surface': 'Hard'},
          {'brier': 0.162818,
           'fav_win_rate': 0.7674,
           'gap': 0.0363,
           'label': 'arcilla fav ranking 4x+ mejor',
           'mean_p_fav': 0.7311,
           'n': 675,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav ranking 4x+ mejor',
           'surface': 'Clay'},
          {'brier': 0.17245,
           'fav_win_rate': 0.7698,
           'gap': 0.0383,
           'label': 'hierba fav ranking 4x+ mejor',
           'mean_p_fav': 0.7315,
           'n': 252,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav ranking 4x+ mejor',
           'surface': 'Grass'},
          {'brier': 0.171324,
           'fav_win_rate': 0.7678,
           'gap': 0.0285,
           'label': 'dura fav ranking 4x+ mejor',
           'mean_p_fav': 0.7393,
           'n': 2106,
           'period': 'test 2022-2026',
           'rank_bin': 'fav ranking 4x+ mejor',
           'surface': 'Hard'},
          {'brier': 0.167856,
           'fav_win_rate': 0.7847,
           'gap': 0.0518,
           'label': 'arcilla fav ranking 4x+ mejor',
           'mean_p_fav': 0.7329,
           'n': 1045,
           'period': 'test 2022-2026',
           'rank_bin': 'fav ranking 4x+ mejor',
           'surface': 'Clay'},
          {'brier': 0.161794,
           'fav_win_rate': 0.7873,
           'gap': 0.0673,
           'label': 'hierba fav ranking 4x+ mejor',
           'mean_p_fav': 0.72,
           'n': 362,
           'period': 'test 2022-2026',
           'rank_bin': 'fav ranking 4x+ mejor',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.243769,
               'fav_win_rate': 0.5505,
               'gap': -0.0185,
               'label': 'dura fav peor ranking',
               'mean_p_fav': 0.569,
               'n': 1237,
               'period': 'test 2022-2026',
               'rank_bin': 'fav peor ranking',
               'surface': 'Hard'},
              {'brier': 0.233169,
               'fav_win_rate': 0.6094,
               'gap': 0.0091,
               'label': 'dura fav ranking 1-2x mejor',
               'mean_p_fav': 0.6003,
               'n': 1664,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 1-2x mejor',
               'surface': 'Hard'},
              {'brier': 0.22212,
               'fav_win_rate': 0.6378,
               'gap': -0.0015,
               'label': 'dura fav ranking 2-4x mejor',
               'mean_p_fav': 0.6393,
               'n': 1637,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 2-4x mejor',
               'surface': 'Hard'},
              {'brier': 0.171324,
               'fav_win_rate': 0.7678,
               'gap': 0.0285,
               'label': 'dura fav ranking 4x+ mejor',
               'mean_p_fav': 0.7393,
               'n': 2106,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 4x+ mejor',
               'surface': 'Hard'},
              {'brier': 0.250201,
               'fav_win_rate': 0.5211,
               'gap': -0.0449,
               'label': 'arcilla fav peor ranking',
               'mean_p_fav': 0.566,
               'n': 712,
               'period': 'test 2022-2026',
               'rank_bin': 'fav peor ranking',
               'surface': 'Clay'},
              {'brier': 0.241442,
               'fav_win_rate': 0.5769,
               'gap': -0.0144,
               'label': 'arcilla fav ranking 1-2x mejor',
               'mean_p_fav': 0.5913,
               'n': 943,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 1-2x mejor',
               'surface': 'Clay'},
              {'brier': 0.224207,
               'fav_win_rate': 0.6253,
               'gap': -0.004,
               'label': 'arcilla fav ranking 2-4x mejor',
               'mean_p_fav': 0.6293,
               'n': 830,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 2-4x mejor',
               'surface': 'Clay'},
              {'brier': 0.167856,
               'fav_win_rate': 0.7847,
               'gap': 0.0518,
               'label': 'arcilla fav ranking 4x+ mejor',
               'mean_p_fav': 0.7329,
               'n': 1045,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 4x+ mejor',
               'surface': 'Clay'},
              {'brier': 0.235448,
               'fav_win_rate': 0.5931,
               'gap': 0.0312,
               'label': 'hierba fav peor ranking',
               'mean_p_fav': 0.5619,
               'n': 204,
               'period': 'test 2022-2026',
               'rank_bin': 'fav peor ranking',
               'surface': 'Grass'},
              {'brier': 0.237379,
               'fav_win_rate': 0.6154,
               'gap': 0.0285,
               'label': 'hierba fav ranking 1-2x mejor',
               'mean_p_fav': 0.5869,
               'n': 273,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 1-2x mejor',
               'surface': 'Grass'},
              {'brier': 0.222727,
               'fav_win_rate': 0.646,
               'gap': 0.0231,
               'label': 'hierba fav ranking 2-4x mejor',
               'mean_p_fav': 0.6229,
               'n': 274,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 2-4x mejor',
               'surface': 'Grass'},
              {'brier': 0.161794,
               'fav_win_rate': 0.7873,
               'gap': 0.0673,
               'label': 'hierba fav ranking 4x+ mejor',
               'mean_p_fav': 0.72,
               'n': 362,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 4x+ mejor',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_rank/loser_rank reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.241844,
             'fav_win_rate': 0.5704,
             'gap': 0.0058,
             'label': 'dura fav peor ranking',
             'mean_p_fav': 0.5646,
             'n': 945,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav peor ranking',
             'surface': 'Hard'},
            {'brier': 0.236889,
             'fav_win_rate': 0.5939,
             'gap': -0.0002,
             'label': 'dura fav ranking 1-2x mejor',
             'mean_p_fav': 0.5941,
             'n': 1379,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 1-2x mejor',
             'surface': 'Hard'},
            {'brier': 0.216306,
             'fav_win_rate': 0.6561,
             'gap': 0.0143,
             'label': 'dura fav ranking 2-4x mejor',
             'mean_p_fav': 0.6418,
             'n': 1288,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 2-4x mejor',
             'surface': 'Hard'},
            {'brier': 0.169108,
             'fav_win_rate': 0.7688,
             'gap': 0.0287,
             'label': 'dura fav ranking 4x+ mejor',
             'mean_p_fav': 0.7401,
             'n': 1540,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 4x+ mejor',
             'surface': 'Hard'},
            {'brier': 0.241198,
             'fav_win_rate': 0.5742,
             'gap': 0.0181,
             'label': 'arcilla fav peor ranking',
             'mean_p_fav': 0.5561,
             'n': 465,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav peor ranking',
             'surface': 'Clay'},
            {'brier': 0.242584,
             'fav_win_rate': 0.5959,
             'gap': 0.0087,
             'label': 'arcilla fav ranking 1-2x mejor',
             'mean_p_fav': 0.5872,
             'n': 735,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 1-2x mejor',
             'surface': 'Clay'},
            {'brier': 0.233913,
             'fav_win_rate': 0.6014,
             'gap': -0.0291,
             'label': 'arcilla fav ranking 2-4x mejor',
             'mean_p_fav': 0.6305,
             'n': 562,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 2-4x mejor',
             'surface': 'Clay'},
            {'brier': 0.162818,
             'fav_win_rate': 0.7674,
             'gap': 0.0363,
             'label': 'arcilla fav ranking 4x+ mejor',
             'mean_p_fav': 0.7311,
             'n': 675,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 4x+ mejor',
             'surface': 'Clay'},
            {'brier': 0.239846,
             'fav_win_rate': 0.5776,
             'gap': 0.0202,
             'label': 'hierba fav peor ranking',
             'mean_p_fav': 0.5574,
             'n': 161,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav peor ranking',
             'surface': 'Grass'},
            {'brier': 0.22717,
             'fav_win_rate': 0.6042,
             'gap': 0.017,
             'label': 'hierba fav ranking 1-2x mejor',
             'mean_p_fav': 0.5872,
             'n': 240,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 1-2x mejor',
             'surface': 'Grass'},
            {'brier': 0.220236,
             'fav_win_rate': 0.6749,
             'gap': 0.0428,
             'label': 'hierba fav ranking 2-4x mejor',
             'mean_p_fav': 0.6321,
             'n': 203,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 2-4x mejor',
             'surface': 'Grass'},
            {'brier': 0.17245,
             'fav_win_rate': 0.7698,
             'gap': 0.0383,
             'label': 'hierba fav ranking 4x+ mejor',
             'mean_p_fav': 0.7315,
             'n': 252,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 4x+ mejor',
             'surface': 'Grass'},
            {'brier': 0.243769,
             'fav_win_rate': 0.5505,
             'gap': -0.0185,
             'label': 'dura fav peor ranking',
             'mean_p_fav': 0.569,
             'n': 1237,
             'period': 'test 2022-2026',
             'rank_bin': 'fav peor ranking',
             'surface': 'Hard'},
            {'brier': 0.233169,
             'fav_win_rate': 0.6094,
             'gap': 0.0091,
             'label': 'dura fav ranking 1-2x mejor',
             'mean_p_fav': 0.6003,
             'n': 1664,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 1-2x mejor',
             'surface': 'Hard'},
            {'brier': 0.22212,
             'fav_win_rate': 0.6378,
             'gap': -0.0015,
             'label': 'dura fav ranking 2-4x mejor',
             'mean_p_fav': 0.6393,
             'n': 1637,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 2-4x mejor',
             'surface': 'Hard'},
            {'brier': 0.171324,
             'fav_win_rate': 0.7678,
             'gap': 0.0285,
             'label': 'dura fav ranking 4x+ mejor',
             'mean_p_fav': 0.7393,
             'n': 2106,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 4x+ mejor',
             'surface': 'Hard'},
            {'brier': 0.250201,
             'fav_win_rate': 0.5211,
             'gap': -0.0449,
             'label': 'arcilla fav peor ranking',
             'mean_p_fav': 0.566,
             'n': 712,
             'period': 'test 2022-2026',
             'rank_bin': 'fav peor ranking',
             'surface': 'Clay'},
            {'brier': 0.241442,
             'fav_win_rate': 0.5769,
             'gap': -0.0144,
             'label': 'arcilla fav ranking 1-2x mejor',
             'mean_p_fav': 0.5913,
             'n': 943,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 1-2x mejor',
             'surface': 'Clay'},
            {'brier': 0.224207,
             'fav_win_rate': 0.6253,
             'gap': -0.004,
             'label': 'arcilla fav ranking 2-4x mejor',
             'mean_p_fav': 0.6293,
             'n': 830,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 2-4x mejor',
             'surface': 'Clay'},
            {'brier': 0.167856,
             'fav_win_rate': 0.7847,
             'gap': 0.0518,
             'label': 'arcilla fav ranking 4x+ mejor',
             'mean_p_fav': 0.7329,
             'n': 1045,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 4x+ mejor',
             'surface': 'Clay'},
            {'brier': 0.235448,
             'fav_win_rate': 0.5931,
             'gap': 0.0312,
             'label': 'hierba fav peor ranking',
             'mean_p_fav': 0.5619,
             'n': 204,
             'period': 'test 2022-2026',
             'rank_bin': 'fav peor ranking',
             'surface': 'Grass'},
            {'brier': 0.237379,
             'fav_win_rate': 0.6154,
             'gap': 0.0285,
             'label': 'hierba fav ranking 1-2x mejor',
             'mean_p_fav': 0.5869,
             'n': 273,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 1-2x mejor',
             'surface': 'Grass'},
            {'brier': 0.222727,
             'fav_win_rate': 0.646,
             'gap': 0.0231,
             'label': 'hierba fav ranking 2-4x mejor',
             'mean_p_fav': 0.6229,
             'n': 274,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 2-4x mejor',
             'surface': 'Grass'},
            {'brier': 0.161794,
             'fav_win_rate': 0.7873,
             'gap': 0.0673,
             'label': 'hierba fav ranking 4x+ mejor',
             'mean_p_fav': 0.72,
             'n': 362,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 4x+ mejor',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, superficie,
    wr, lr) de la muestra comun con ranking."""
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
                if wr <= 0 or lr <= 0:
                    raise ValueError("ranking no positivo")
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, r["surface"], wr, lr))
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


def _cell(label, surface, rank_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
            "rank_bin": rank_bin, "period": period,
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
        for year, p, surface, wr, lr in data:
            if year in years:
                fav_rank, dog_rank = (wr, lr) if p >= 0.5 \
                    else (lr, wr)
                s = math.log2(dog_rank / fav_rank)
                recs.append((p, surface, _rank_bin(s)))
        for surface, sl in SURFACES:
            for rank_bin in RANK_BINS:
                ps = [p for p, s, b in recs
                      if s == surface and b == rank_bin]
                if ps:
                    signed.append(_cell(
                        f"{sl} {rank_bin}", surface,
                        rank_bin, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed
                     if r["rank_bin"] == RANK_BINS[3]],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "surface y winner_rank/loser_rank reales "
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


def analyze(index=11):
    """Celda real (0-3 dura, 4-7 arcilla, 8-11 hierba;
    peor a 4x+ mejor en cada superficie)."""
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
