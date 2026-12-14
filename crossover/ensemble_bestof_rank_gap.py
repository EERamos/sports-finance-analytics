"""Error del ensamble por formato x brecha de ranking
(ola 55), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce completo
best_of (Bo3/Bo5) x brecha de ranking firmada
s = log2(ranking_no_favorito / ranking_favorito) en
cuatro tramos (favorito peor ranking s<0, 1-2x mejor
0<=s<1, 2-4x mejor 1<=s<2, 4x+ mejor s>=2), campos
reales best_of y winner_rank/loser_rank, sin proxy;
muestra comun 19.732. Distinto de brecha de ranking sola
(ola 40, seis tramos) y de formato x altura (ola 54):
aqui se pregunta si la infraponderacion del ranking en
brechas grandes (ola 40) y la timidez Bo5 se suman o
interactuan. Titular honesto: formato y brecha de ranking se
refuerzan. Bo5 monotono en ambos periodos: validacion
+1,84/+4,59/+6,06/+7,29 pp de peor ranking a 4x+ mejor;
test +0,71/+3,67/+3,93/+9,16 pp (4x+ n=837, Brier
0,131486). Bo3 en cambio solo despega en 4x+ (test
+2,31 pp, validacion +1,46 pp) y el medio esta plano o
negativo (test -0,21/-0,80 pp). El desplazamiento
Bo5-Bo3 en test crece con la brecha: +3,52/+3,88/+4,73/
+6,85 pp. El favorito con peor ranking en Bo3 test
(-2,81 pp, n=1.811) no replica validacion (+0,96 pp),
declarado; en Bo5 esa celda es chica y positiva en
ambos. Lectura: la infraponderacion del ranking de la
ola 40 vive sobre todo en Bo5, donde el favorito grande
gana aun mas de lo que el ensamble dice; subir el peso
del ranking sin tocar formato ayudaria Bo5 4x+ y
danaria el medio Bo3. Confusores: Bo5 casi todo Grand
Slam, ranking correlaciona con siembra y superficie,
celdas Bo5 chicas salvo 4x+, sin intervalos;
diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-rank-gap
docs/data/ensemble_bestof_rank_gap.json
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
RANK_BINS = ("fav peor ranking", "fav ranking 1-2x mejor",
             "fav ranking 2-4x mejor",
             "fav ranking 4x+ mejor")
LABELS = tuple(f"Bo{fmt} {b}" for fmt in (3, 5)
               for b in RANK_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-rank-gap.
REAL = {'bins': [{'brier': 0.236591,
           'fav_win_rate': 0.582,
           'format': 5,
           'gap': 0.0184,
           'label': 'Bo5 fav peor ranking',
           'mean_p_fav': 0.5636,
           'n': 244,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav peor ranking'},
          {'brier': 0.22386,
           'fav_win_rate': 0.6463,
           'format': 5,
           'gap': 0.0459,
           'label': 'Bo5 fav ranking 1-2x mejor',
           'mean_p_fav': 0.6004,
           'n': 376,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav ranking 1-2x mejor'},
          {'brier': 0.204186,
           'fav_win_rate': 0.7013,
           'format': 5,
           'gap': 0.0606,
           'label': 'Bo5 fav ranking 2-4x mejor',
           'mean_p_fav': 0.6407,
           'n': 385,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav ranking 2-4x mejor'},
          {'brier': 0.134849,
           'fav_win_rate': 0.8285,
           'format': 5,
           'gap': 0.0729,
           'label': 'Bo5 fav ranking 4x+ mejor',
           'mean_p_fav': 0.7556,
           'n': 729,
           'period': 'validación 2018-2021',
           'rank_bin': 'fav ranking 4x+ mejor'},
          {'brier': 0.237687,
           'fav_win_rate': 0.5731,
           'format': 5,
           'gap': 0.0071,
           'label': 'Bo5 fav peor ranking',
           'mean_p_fav': 0.566,
           'n': 342,
           'period': 'test 2022-2026',
           'rank_bin': 'fav peor ranking'},
          {'brier': 0.223383,
           'fav_win_rate': 0.6352,
           'format': 5,
           'gap': 0.0367,
           'label': 'Bo5 fav ranking 1-2x mejor',
           'mean_p_fav': 0.5985,
           'n': 392,
           'period': 'test 2022-2026',
           'rank_bin': 'fav ranking 1-2x mejor'},
          {'brier': 0.206165,
           'fav_win_rate': 0.6815,
           'format': 5,
           'gap': 0.0393,
           'label': 'Bo5 fav ranking 2-4x mejor',
           'mean_p_fav': 0.6422,
           'n': 471,
           'period': 'test 2022-2026',
           'rank_bin': 'fav ranking 2-4x mejor'},
          {'brier': 0.131486,
           'fav_win_rate': 0.8459,
           'format': 5,
           'gap': 0.0916,
           'label': 'Bo5 fav ranking 4x+ mejor',
           'mean_p_fav': 0.7543,
           'n': 837,
           'period': 'test 2022-2026',
           'rank_bin': 'fav ranking 4x+ mejor'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.246509,
               'fav_win_rate': 0.5395,
               'format': 3,
               'gap': -0.0281,
               'label': 'Bo3 fav peor ranking',
               'mean_p_fav': 0.5676,
               'n': 1811,
               'period': 'test 2022-2026',
               'rank_bin': 'fav peor ranking'},
              {'brier': 0.238308,
               'fav_win_rate': 0.5936,
               'format': 3,
               'gap': -0.0021,
               'label': 'Bo3 fav ranking 1-2x mejor',
               'mean_p_fav': 0.5957,
               'n': 2488,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 1-2x mejor'},
              {'brier': 0.226267,
               'fav_win_rate': 0.6251,
               'format': 3,
               'gap': -0.008,
               'label': 'Bo3 fav ranking 2-4x mejor',
               'mean_p_fav': 0.6331,
               'n': 2270,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 2-4x mejor'},
              {'brier': 0.181141,
               'fav_win_rate': 0.7526,
               'format': 3,
               'gap': 0.0231,
               'label': 'Bo3 fav ranking 4x+ mejor',
               'mean_p_fav': 0.7295,
               'n': 2676,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 4x+ mejor'},
              {'brier': 0.237687,
               'fav_win_rate': 0.5731,
               'format': 5,
               'gap': 0.0071,
               'label': 'Bo5 fav peor ranking',
               'mean_p_fav': 0.566,
               'n': 342,
               'period': 'test 2022-2026',
               'rank_bin': 'fav peor ranking'},
              {'brier': 0.223383,
               'fav_win_rate': 0.6352,
               'format': 5,
               'gap': 0.0367,
               'label': 'Bo5 fav ranking 1-2x mejor',
               'mean_p_fav': 0.5985,
               'n': 392,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 1-2x mejor'},
              {'brier': 0.206165,
               'fav_win_rate': 0.6815,
               'format': 5,
               'gap': 0.0393,
               'label': 'Bo5 fav ranking 2-4x mejor',
               'mean_p_fav': 0.6422,
               'n': 471,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 2-4x mejor'},
              {'brier': 0.131486,
               'fav_win_rate': 0.8459,
               'format': 5,
               'gap': 0.0916,
               'label': 'Bo5 fav ranking 4x+ mejor',
               'mean_p_fav': 0.7543,
               'n': 837,
               'period': 'test 2022-2026',
               'rank_bin': 'fav ranking 4x+ mejor'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y winner_rank/loser_rank reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.242341,
             'fav_win_rate': 0.5705,
             'format': 3,
             'gap': 0.0096,
             'label': 'Bo3 fav peor ranking',
             'mean_p_fav': 0.5609,
             'n': 1327,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav peor ranking'},
            {'brier': 0.240303,
             'fav_win_rate': 0.5859,
             'format': 3,
             'gap': -0.0036,
             'label': 'Bo3 fav ranking 1-2x mejor',
             'mean_p_fav': 0.5895,
             'n': 1978,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 1-2x mejor'},
            {'brier': 0.225514,
             'fav_win_rate': 0.6295,
             'format': 3,
             'gap': -0.0076,
             'label': 'Bo3 fav ranking 2-4x mejor',
             'mean_p_fav': 0.6371,
             'n': 1668,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 2-4x mejor'},
            {'brier': 0.181519,
             'fav_win_rate': 0.7434,
             'format': 3,
             'gap': 0.0146,
             'label': 'Bo3 fav ranking 4x+ mejor',
             'mean_p_fav': 0.7288,
             'n': 1738,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 4x+ mejor'},
            {'brier': 0.236591,
             'fav_win_rate': 0.582,
             'format': 5,
             'gap': 0.0184,
             'label': 'Bo5 fav peor ranking',
             'mean_p_fav': 0.5636,
             'n': 244,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav peor ranking'},
            {'brier': 0.22386,
             'fav_win_rate': 0.6463,
             'format': 5,
             'gap': 0.0459,
             'label': 'Bo5 fav ranking 1-2x mejor',
             'mean_p_fav': 0.6004,
             'n': 376,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 1-2x mejor'},
            {'brier': 0.204186,
             'fav_win_rate': 0.7013,
             'format': 5,
             'gap': 0.0606,
             'label': 'Bo5 fav ranking 2-4x mejor',
             'mean_p_fav': 0.6407,
             'n': 385,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 2-4x mejor'},
            {'brier': 0.134849,
             'fav_win_rate': 0.8285,
             'format': 5,
             'gap': 0.0729,
             'label': 'Bo5 fav ranking 4x+ mejor',
             'mean_p_fav': 0.7556,
             'n': 729,
             'period': 'validación 2018-2021',
             'rank_bin': 'fav ranking 4x+ mejor'},
            {'brier': 0.246509,
             'fav_win_rate': 0.5395,
             'format': 3,
             'gap': -0.0281,
             'label': 'Bo3 fav peor ranking',
             'mean_p_fav': 0.5676,
             'n': 1811,
             'period': 'test 2022-2026',
             'rank_bin': 'fav peor ranking'},
            {'brier': 0.238308,
             'fav_win_rate': 0.5936,
             'format': 3,
             'gap': -0.0021,
             'label': 'Bo3 fav ranking 1-2x mejor',
             'mean_p_fav': 0.5957,
             'n': 2488,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 1-2x mejor'},
            {'brier': 0.226267,
             'fav_win_rate': 0.6251,
             'format': 3,
             'gap': -0.008,
             'label': 'Bo3 fav ranking 2-4x mejor',
             'mean_p_fav': 0.6331,
             'n': 2270,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 2-4x mejor'},
            {'brier': 0.181141,
             'fav_win_rate': 0.7526,
             'format': 3,
             'gap': 0.0231,
             'label': 'Bo3 fav ranking 4x+ mejor',
             'mean_p_fav': 0.7295,
             'n': 2676,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 4x+ mejor'},
            {'brier': 0.237687,
             'fav_win_rate': 0.5731,
             'format': 5,
             'gap': 0.0071,
             'label': 'Bo5 fav peor ranking',
             'mean_p_fav': 0.566,
             'n': 342,
             'period': 'test 2022-2026',
             'rank_bin': 'fav peor ranking'},
            {'brier': 0.223383,
             'fav_win_rate': 0.6352,
             'format': 5,
             'gap': 0.0367,
             'label': 'Bo5 fav ranking 1-2x mejor',
             'mean_p_fav': 0.5985,
             'n': 392,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 1-2x mejor'},
            {'brier': 0.206165,
             'fav_win_rate': 0.6815,
             'format': 5,
             'gap': 0.0393,
             'label': 'Bo5 fav ranking 2-4x mejor',
             'mean_p_fav': 0.6422,
             'n': 471,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 2-4x mejor'},
            {'brier': 0.131486,
             'fav_win_rate': 0.8459,
             'format': 5,
             'gap': 0.0916,
             'label': 'Bo5 fav ranking 4x+ mejor',
             'mean_p_fav': 0.7543,
             'n': 837,
             'period': 'test 2022-2026',
             'rank_bin': 'fav ranking 4x+ mejor'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _rank_bin(s):
    if s < 0.0:
        return RANK_BINS[0]
    if s < 1.0:
        return RANK_BINS[1]
    if s < 2.0:
        return RANK_BINS[2]
    return RANK_BINS[3]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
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
                try:
                    best_of = int(r.get("best_of") or 3)
                except (TypeError, ValueError):
                    best_of = 3
                data.append((year, p, best_of, wr, lr))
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


def _cell(label, fmt, rank_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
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
        for year, p, bo, wr, lr in data:
            if year in years:
                fav_rank, dog_rank = (wr, lr) if p >= 0.5 \
                    else (lr, wr)
                s = math.log2(dog_rank / fav_rank)
                recs.append((p, bo, _rank_bin(s)))
        for fmt in (3, 5):
            for rank_bin in RANK_BINS:
                ps = [p for p, bo, b in recs
                      if bo == fmt and b == rank_bin]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {rank_bin}", fmt,
                        rank_bin, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed
                     if r["format"] == 5],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "best_of y winner_rank/loser_rank reales "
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


def analyze(index=7):
    """Celda real (0-3 Bo3, 4-7 Bo5; peor a 4x+ mejor)."""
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
