"""Error del ensamble por formato x brecha de altura
(ola 54), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce completo
best_of (Bo3/Bo5) x brecha de altura firmada del
favorito (altura favorito - altura rival, cm: 7+ mas
bajo, 0-7 mas bajo, 0-7 mas alto, 7+ mas alto), campos
reales best_of y winner_ht/loser_ht, sin proxy; altura
plausible 150-220 cm como en la ola 39 (muestra comun
con altura plausible 19.695; 37 partidos de la muestra
comun sin altura plausible quedan fuera, declarado).
Distinto de brecha de altura sola (ola 39) y de formato
x edad (ola 53): aqui se pregunta si la prima del alto
y la timidez Bo5 se suman o interactuan.

Titular honesto: en test la prima de altura vive en
Bo5 y Bo3 esta plano. Test Bo3: favorito 7+ bajo
+0,16 pp, 0-7 bajo -0,66 pp, 0-7 alto -0,92 pp, 7+
alto +0,84 pp, sin gradiente. Test Bo5 monotono:
+3,44/+4,77/+5,14/+6,91 pp de bajo a alto (favorito
7+ alto n=662, Brier 0,173999). La prima Bo5 del alto
replica en validacion (+7,17 pp) contra test
(+6,91 pp); en cambio el castigo Bo3 del bajo de
validacion (-4,32 pp contra +2,41 pp del alto;
medio Bo3 de validacion no monotono, declarado)
no replica en test (+0,16 pp), y el Bo5 7+ bajo cae
de +9,18 pp validacion a +3,44 pp test. Lectura: no
hay suma limpia como en edad (ola 53); hay prima del
alto concentrada en Bo5 en test y ruido/cambio en el
extremo bajo. Confusores: Bo5 casi todo Grand Slam,
altura correlaciona con saque y superficie, celdas
Bo5 chicas, sin intervalos; diagnostico, no
recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-height-gap
docs/data/ensemble_bestof_height_gap.json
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

# Brecha firmada = altura del favorito - rival (cm).
HEIGHT_BINS = ("fav 7+ bajo", "fav 0-7 bajo",
               "fav 0-7 alto", "fav 7+ alto")
LABELS = tuple(f"Bo{fmt} {b}" for fmt in (3, 5)
               for b in HEIGHT_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-height-gap.
REAL = {'bins': [{'brier': 0.184649,
           'fav_win_rate': 0.7437,
           'format': 5,
           'gap': 0.0918,
           'height_bin': 'fav 7+ bajo',
           'label': 'Bo5 fav 7+ bajo',
           'mean_p_fav': 0.6519,
           'n': 355,
           'period': 'validación 2018-2021'},
          {'brier': 0.206516,
           'fav_win_rate': 0.6642,
           'format': 5,
           'gap': 0.0211,
           'height_bin': 'fav 0-7 bajo',
           'label': 'Bo5 fav 0-7 bajo',
           'mean_p_fav': 0.6431,
           'n': 271,
           'period': 'validación 2018-2021'},
          {'brier': 0.189995,
           'fav_win_rate': 0.714,
           'format': 5,
           'gap': 0.0366,
           'height_bin': 'fav 0-7 alto',
           'label': 'Bo5 fav 0-7 alto',
           'mean_p_fav': 0.6774,
           'n': 556,
           'period': 'validación 2018-2021'},
          {'brier': 0.166055,
           'fav_win_rate': 0.7572,
           'format': 5,
           'gap': 0.0717,
           'height_bin': 'fav 7+ alto',
           'label': 'Bo5 fav 7+ alto',
           'mean_p_fav': 0.6855,
           'n': 552,
           'period': 'validación 2018-2021'},
          {'brier': 0.206633,
           'fav_win_rate': 0.6707,
           'format': 5,
           'gap': 0.0344,
           'height_bin': 'fav 7+ bajo',
           'label': 'Bo5 fav 7+ bajo',
           'mean_p_fav': 0.6363,
           'n': 334,
           'period': 'test 2022-2026'},
          {'brier': 0.184148,
           'fav_win_rate': 0.7081,
           'format': 5,
           'gap': 0.0477,
           'height_bin': 'fav 0-7 bajo',
           'label': 'Bo5 fav 0-7 bajo',
           'mean_p_fav': 0.6604,
           'n': 346,
           'period': 'test 2022-2026'},
          {'brier': 0.183626,
           'fav_win_rate': 0.7211,
           'format': 5,
           'gap': 0.0514,
           'height_bin': 'fav 0-7 alto',
           'label': 'Bo5 fav 0-7 alto',
           'mean_p_fav': 0.6697,
           'n': 692,
           'period': 'test 2022-2026'},
          {'brier': 0.173999,
           'fav_win_rate': 0.7523,
           'format': 5,
           'gap': 0.0691,
           'height_bin': 'fav 7+ alto',
           'label': 'Bo5 fav 7+ alto',
           'mean_p_fav': 0.6832,
           'n': 662,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.225996,
               'fav_win_rate': 0.6198,
               'format': 3,
               'gap': 0.0016,
               'height_bin': 'fav 7+ bajo',
               'label': 'Bo3 fav 7+ bajo',
               'mean_p_fav': 0.6182,
               'n': 1615,
               'period': 'test 2022-2026'},
              {'brier': 0.22445,
               'fav_win_rate': 0.6251,
               'format': 3,
               'gap': -0.0066,
               'height_bin': 'fav 0-7 bajo',
               'label': 'Bo3 fav 0-7 bajo',
               'mean_p_fav': 0.6317,
               'n': 1603,
               'period': 'test 2022-2026'},
              {'brier': 0.222927,
               'fav_win_rate': 0.6267,
               'format': 3,
               'gap': -0.0092,
               'height_bin': 'fav 0-7 alto',
               'label': 'Bo3 fav 0-7 alto',
               'mean_p_fav': 0.6359,
               'n': 3193,
               'period': 'test 2022-2026'},
              {'brier': 0.212365,
               'fav_win_rate': 0.6642,
               'format': 3,
               'gap': 0.0084,
               'height_bin': 'fav 7+ alto',
               'label': 'Bo3 fav 7+ alto',
               'mean_p_fav': 0.6558,
               'n': 2808,
               'period': 'test 2022-2026'},
              {'brier': 0.206633,
               'fav_win_rate': 0.6707,
               'format': 5,
               'gap': 0.0344,
               'height_bin': 'fav 7+ bajo',
               'label': 'Bo5 fav 7+ bajo',
               'mean_p_fav': 0.6363,
               'n': 334,
               'period': 'test 2022-2026'},
              {'brier': 0.184148,
               'fav_win_rate': 0.7081,
               'format': 5,
               'gap': 0.0477,
               'height_bin': 'fav 0-7 bajo',
               'label': 'Bo5 fav 0-7 bajo',
               'mean_p_fav': 0.6604,
               'n': 346,
               'period': 'test 2022-2026'},
              {'brier': 0.183626,
               'fav_win_rate': 0.7211,
               'format': 5,
               'gap': 0.0514,
               'height_bin': 'fav 0-7 alto',
               'label': 'Bo5 fav 0-7 alto',
               'mean_p_fav': 0.6697,
               'n': 692,
               'period': 'test 2022-2026'},
              {'brier': 0.173999,
               'fav_win_rate': 0.7523,
               'format': 5,
               'gap': 0.0691,
               'height_bin': 'fav 7+ alto',
               'label': 'Bo5 fav 7+ alto',
               'mean_p_fav': 0.6832,
               'n': 662,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y winner_ht/loser_ht reales de la fuente; sin proxy',
 'sample': 19695,
 'signed': [{'brier': 0.236503,
             'fav_win_rate': 0.5762,
             'format': 3,
             'gap': -0.0432,
             'height_bin': 'fav 7+ bajo',
             'label': 'Bo3 fav 7+ bajo',
             'mean_p_fav': 0.6194,
             'n': 1378,
             'period': 'validación 2018-2021'},
            {'brier': 0.227382,
             'fav_win_rate': 0.6348,
             'format': 3,
             'gap': 0.0132,
             'height_bin': 'fav 0-7 bajo',
             'label': 'Bo3 fav 0-7 bajo',
             'mean_p_fav': 0.6216,
             'n': 1243,
             'period': 'validación 2018-2021'},
            {'brier': 0.217829,
             'fav_win_rate': 0.6379,
             'format': 3,
             'gap': 0.0059,
             'height_bin': 'fav 0-7 alto',
             'label': 'Bo3 fav 0-7 alto',
             'mean_p_fav': 0.632,
             'n': 2096,
             'period': 'validación 2018-2021'},
            {'brier': 0.212478,
             'fav_win_rate': 0.6705,
             'format': 3,
             'gap': 0.0241,
             'height_bin': 'fav 7+ alto',
             'label': 'Bo3 fav 7+ alto',
             'mean_p_fav': 0.6464,
             'n': 1991,
             'period': 'validación 2018-2021'},
            {'brier': 0.184649,
             'fav_win_rate': 0.7437,
             'format': 5,
             'gap': 0.0918,
             'height_bin': 'fav 7+ bajo',
             'label': 'Bo5 fav 7+ bajo',
             'mean_p_fav': 0.6519,
             'n': 355,
             'period': 'validación 2018-2021'},
            {'brier': 0.206516,
             'fav_win_rate': 0.6642,
             'format': 5,
             'gap': 0.0211,
             'height_bin': 'fav 0-7 bajo',
             'label': 'Bo5 fav 0-7 bajo',
             'mean_p_fav': 0.6431,
             'n': 271,
             'period': 'validación 2018-2021'},
            {'brier': 0.189995,
             'fav_win_rate': 0.714,
             'format': 5,
             'gap': 0.0366,
             'height_bin': 'fav 0-7 alto',
             'label': 'Bo5 fav 0-7 alto',
             'mean_p_fav': 0.6774,
             'n': 556,
             'period': 'validación 2018-2021'},
            {'brier': 0.166055,
             'fav_win_rate': 0.7572,
             'format': 5,
             'gap': 0.0717,
             'height_bin': 'fav 7+ alto',
             'label': 'Bo5 fav 7+ alto',
             'mean_p_fav': 0.6855,
             'n': 552,
             'period': 'validación 2018-2021'},
            {'brier': 0.225996,
             'fav_win_rate': 0.6198,
             'format': 3,
             'gap': 0.0016,
             'height_bin': 'fav 7+ bajo',
             'label': 'Bo3 fav 7+ bajo',
             'mean_p_fav': 0.6182,
             'n': 1615,
             'period': 'test 2022-2026'},
            {'brier': 0.22445,
             'fav_win_rate': 0.6251,
             'format': 3,
             'gap': -0.0066,
             'height_bin': 'fav 0-7 bajo',
             'label': 'Bo3 fav 0-7 bajo',
             'mean_p_fav': 0.6317,
             'n': 1603,
             'period': 'test 2022-2026'},
            {'brier': 0.222927,
             'fav_win_rate': 0.6267,
             'format': 3,
             'gap': -0.0092,
             'height_bin': 'fav 0-7 alto',
             'label': 'Bo3 fav 0-7 alto',
             'mean_p_fav': 0.6359,
             'n': 3193,
             'period': 'test 2022-2026'},
            {'brier': 0.212365,
             'fav_win_rate': 0.6642,
             'format': 3,
             'gap': 0.0084,
             'height_bin': 'fav 7+ alto',
             'label': 'Bo3 fav 7+ alto',
             'mean_p_fav': 0.6558,
             'n': 2808,
             'period': 'test 2022-2026'},
            {'brier': 0.206633,
             'fav_win_rate': 0.6707,
             'format': 5,
             'gap': 0.0344,
             'height_bin': 'fav 7+ bajo',
             'label': 'Bo5 fav 7+ bajo',
             'mean_p_fav': 0.6363,
             'n': 334,
             'period': 'test 2022-2026'},
            {'brier': 0.184148,
             'fav_win_rate': 0.7081,
             'format': 5,
             'gap': 0.0477,
             'height_bin': 'fav 0-7 bajo',
             'label': 'Bo5 fav 0-7 bajo',
             'mean_p_fav': 0.6604,
             'n': 346,
             'period': 'test 2022-2026'},
            {'brier': 0.183626,
             'fav_win_rate': 0.7211,
             'format': 5,
             'gap': 0.0514,
             'height_bin': 'fav 0-7 alto',
             'label': 'Bo5 fav 0-7 alto',
             'mean_p_fav': 0.6697,
             'n': 692,
             'period': 'test 2022-2026'},
            {'brier': 0.173999,
             'fav_win_rate': 0.7523,
             'format': 5,
             'gap': 0.0691,
             'height_bin': 'fav 7+ alto',
             'label': 'Bo5 fav 7+ alto',
             'mean_p_fav': 0.6832,
             'n': 662,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _height_bin(diff):
    if diff <= -7.0:
        return HEIGHT_BINS[0]
    if diff < 0.0:
        return HEIGHT_BINS[1]
    if diff < 7.0:
        return HEIGHT_BINS[2]
    return HEIGHT_BINS[3]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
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
                wh = float(r["winner_ht"])
                lh = float(r["loser_ht"])
                if not (150.0 <= wh <= 220.0
                        and 150.0 <= lh <= 220.0):
                    raise ValueError("altura implausible")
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
                data.append((year, p, best_of, wh, lh))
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


def _cell(label, fmt, height_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "height_bin": height_bin, "period": period,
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
        for year, p, bo, wh, lh in data:
            if year in years:
                diff = (wh - lh) if p >= 0.5 else (lh - wh)
                recs.append((p, bo, _height_bin(diff)))
        for fmt in (3, 5):
            for height_bin in HEIGHT_BINS:
                ps = [p for p, bo, b in recs
                      if bo == fmt and b == height_bin]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {height_bin}", fmt,
                        height_bin, period, ps))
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
        "proxy": "best_of y winner_ht/loser_ht reales "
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


def analyze(index=3):
    """Celda real (0-3 Bo3, 4-7 Bo5; bajo a alto)."""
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
