"""Error del ensamble por formato x brecha de edad (ola 53), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce completo
best_of (Bo3/Bo5) x brecha de edad firmada del favorito
(edad favorito - edad rival: 4+ mas joven, 0-4 mas joven,
0-4 mas viejo, 4+ mas viejo), campos reales best_of y
winner_age/loser_age, sin proxy; la muestra comun suma
19.732 y todos tienen edad (ola 38). Distinto de brecha
de edad sola (ola 38) y de formato x manos (ola 52):
aqui se pregunta si la timidez Bo5 y el signo de edad se
suman o interactuan.

Titular honesto: se suman, casi sin interaccion. El
gradiente de edad vive en ambos formatos (test Bo3:
favorito 4+ joven +4,13 pp, 0-4 joven +1,75 pp, 0-4
viejo -1,72 pp, 4+ viejo -5,66 pp) y Bo5 desplaza las
cuatro celdas hacia arriba unos +5 a +6 pp (test Bo5:
+9,48/+7,72/+3,51/+0,31 pp). El favorito 4+ viejo pasa
de sobrevalorado en Bo3 (-5,66 pp test, -5,43 pp
validacion) a plano en Bo5 (+0,31 pp test, +2,01 pp
validacion): el formato compensa el sesgo de edad, no
lo invierte. En validacion el desplazamiento Bo5 del
favorito 4+ joven es menor (+1,41 pp); los otros tres
tramos validan +5,75/+7,82/+7,44 pp. Confusores declarados: Bo5 vive casi todo
en Grand Slam, edad correlaciona con nivel y
calendario, sin intervalos por celda; es diagnostico,
no una recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-age-gap
docs/data/ensemble_bestof_age_gap.json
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

# Brecha firmada = edad del favorito - edad del rival.
AGE_BINS = ("fav 4+ joven", "fav 0-4 joven",
            "fav 0-4 viejo", "fav 4+ viejo")
LABELS = tuple(f"Bo{fmt} {b}" for fmt in (3, 5)
               for b in AGE_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-age-gap.
REAL = {'bins': [{'age_bin': 'fav 4+ joven',
           'brier': 0.193811,
           'fav_win_rate': 0.7186,
           'format': 5,
           'gap': 0.0579,
           'label': 'Bo5 fav 4+ joven',
           'mean_p_fav': 0.6607,
           'n': 462,
           'period': 'validación 2018-2021'},
          {'age_bin': 'fav 0-4 joven',
           'brier': 0.187555,
           'fav_win_rate': 0.739,
           'format': 5,
           'gap': 0.0794,
           'label': 'Bo5 fav 0-4 joven',
           'mean_p_fav': 0.6596,
           'n': 364,
           'period': 'validación 2018-2021'},
          {'age_bin': 'fav 0-4 viejo',
           'brier': 0.178001,
           'fav_win_rate': 0.7481,
           'format': 5,
           'gap': 0.0815,
           'label': 'Bo5 fav 0-4 viejo',
           'mean_p_fav': 0.6666,
           'n': 397,
           'period': 'validación 2018-2021'},
          {'age_bin': 'fav 4+ viejo',
           'brier': 0.176789,
           'fav_win_rate': 0.7065,
           'format': 5,
           'gap': 0.0201,
           'label': 'Bo5 fav 4+ viejo',
           'mean_p_fav': 0.6864,
           'n': 511,
           'period': 'validación 2018-2021'},
          {'age_bin': 'fav 4+ joven',
           'brier': 0.165575,
           'fav_win_rate': 0.7726,
           'format': 5,
           'gap': 0.0948,
           'label': 'Bo5 fav 4+ joven',
           'mean_p_fav': 0.6778,
           'n': 563,
           'period': 'test 2022-2026'},
          {'age_bin': 'fav 0-4 joven',
           'brier': 0.18506,
           'fav_win_rate': 0.739,
           'format': 5,
           'gap': 0.0772,
           'label': 'Bo5 fav 0-4 joven',
           'mean_p_fav': 0.6618,
           'n': 525,
           'period': 'test 2022-2026'},
          {'age_bin': 'fav 0-4 viejo',
           'brier': 0.192038,
           'fav_win_rate': 0.7006,
           'format': 5,
           'gap': 0.0351,
           'label': 'Bo5 fav 0-4 viejo',
           'mean_p_fav': 0.6655,
           'n': 471,
           'period': 'test 2022-2026'},
          {'age_bin': 'fav 4+ viejo',
           'brier': 0.197075,
           'fav_win_rate': 0.6646,
           'format': 5,
           'gap': 0.0031,
           'label': 'Bo5 fav 4+ viejo',
           'mean_p_fav': 0.6615,
           'n': 483,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'age_bin': 'fav 4+ joven',
               'brier': 0.204586,
               'fav_win_rate': 0.6884,
               'format': 3,
               'gap': 0.0413,
               'label': 'Bo3 fav 4+ joven',
               'mean_p_fav': 0.6471,
               'n': 2481,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 0-4 joven',
               'brier': 0.215138,
               'fav_win_rate': 0.6558,
               'format': 3,
               'gap': 0.0175,
               'label': 'Bo3 fav 0-4 joven',
               'mean_p_fav': 0.6383,
               'n': 2382,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 0-4 viejo',
               'brier': 0.228781,
               'fav_win_rate': 0.615,
               'format': 3,
               'gap': -0.0172,
               'label': 'Bo3 fav 0-4 viejo',
               'mean_p_fav': 0.6322,
               'n': 2322,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 4+ viejo',
               'brier': 0.236132,
               'fav_win_rate': 0.5772,
               'format': 3,
               'gap': -0.0566,
               'label': 'Bo3 fav 4+ viejo',
               'mean_p_fav': 0.6338,
               'n': 2060,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 4+ joven',
               'brier': 0.165575,
               'fav_win_rate': 0.7726,
               'format': 5,
               'gap': 0.0948,
               'label': 'Bo5 fav 4+ joven',
               'mean_p_fav': 0.6778,
               'n': 563,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 0-4 joven',
               'brier': 0.18506,
               'fav_win_rate': 0.739,
               'format': 5,
               'gap': 0.0772,
               'label': 'Bo5 fav 0-4 joven',
               'mean_p_fav': 0.6618,
               'n': 525,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 0-4 viejo',
               'brier': 0.192038,
               'fav_win_rate': 0.7006,
               'format': 5,
               'gap': 0.0351,
               'label': 'Bo5 fav 0-4 viejo',
               'mean_p_fav': 0.6655,
               'n': 471,
               'period': 'test 2022-2026'},
              {'age_bin': 'fav 4+ viejo',
               'brier': 0.197075,
               'fav_win_rate': 0.6646,
               'format': 5,
               'gap': 0.0031,
               'label': 'Bo5 fav 4+ viejo',
               'mean_p_fav': 0.6615,
               'n': 483,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y winner_age/loser_age reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'age_bin': 'fav 4+ joven',
             'brier': 0.215964,
             'fav_win_rate': 0.673,
             'format': 3,
             'gap': 0.0438,
             'label': 'Bo3 fav 4+ joven',
             'mean_p_fav': 0.6292,
             'n': 1853,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 0-4 joven',
             'brier': 0.219786,
             'fav_win_rate': 0.6488,
             'format': 3,
             'gap': 0.0219,
             'label': 'Bo3 fav 0-4 joven',
             'mean_p_fav': 0.6269,
             'n': 1495,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 0-4 viejo',
             'brier': 0.219981,
             'fav_win_rate': 0.6361,
             'format': 3,
             'gap': 0.0033,
             'label': 'Bo3 fav 0-4 viejo',
             'mean_p_fav': 0.6328,
             'n': 1506,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 4+ viejo',
             'brier': 0.230745,
             'fav_win_rate': 0.5832,
             'format': 3,
             'gap': -0.0543,
             'label': 'Bo3 fav 4+ viejo',
             'mean_p_fav': 0.6375,
             'n': 1857,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 4+ joven',
             'brier': 0.193811,
             'fav_win_rate': 0.7186,
             'format': 5,
             'gap': 0.0579,
             'label': 'Bo5 fav 4+ joven',
             'mean_p_fav': 0.6607,
             'n': 462,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 0-4 joven',
             'brier': 0.187555,
             'fav_win_rate': 0.739,
             'format': 5,
             'gap': 0.0794,
             'label': 'Bo5 fav 0-4 joven',
             'mean_p_fav': 0.6596,
             'n': 364,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 0-4 viejo',
             'brier': 0.178001,
             'fav_win_rate': 0.7481,
             'format': 5,
             'gap': 0.0815,
             'label': 'Bo5 fav 0-4 viejo',
             'mean_p_fav': 0.6666,
             'n': 397,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 4+ viejo',
             'brier': 0.176789,
             'fav_win_rate': 0.7065,
             'format': 5,
             'gap': 0.0201,
             'label': 'Bo5 fav 4+ viejo',
             'mean_p_fav': 0.6864,
             'n': 511,
             'period': 'validación 2018-2021'},
            {'age_bin': 'fav 4+ joven',
             'brier': 0.204586,
             'fav_win_rate': 0.6884,
             'format': 3,
             'gap': 0.0413,
             'label': 'Bo3 fav 4+ joven',
             'mean_p_fav': 0.6471,
             'n': 2481,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 0-4 joven',
             'brier': 0.215138,
             'fav_win_rate': 0.6558,
             'format': 3,
             'gap': 0.0175,
             'label': 'Bo3 fav 0-4 joven',
             'mean_p_fav': 0.6383,
             'n': 2382,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 0-4 viejo',
             'brier': 0.228781,
             'fav_win_rate': 0.615,
             'format': 3,
             'gap': -0.0172,
             'label': 'Bo3 fav 0-4 viejo',
             'mean_p_fav': 0.6322,
             'n': 2322,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 4+ viejo',
             'brier': 0.236132,
             'fav_win_rate': 0.5772,
             'format': 3,
             'gap': -0.0566,
             'label': 'Bo3 fav 4+ viejo',
             'mean_p_fav': 0.6338,
             'n': 2060,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 4+ joven',
             'brier': 0.165575,
             'fav_win_rate': 0.7726,
             'format': 5,
             'gap': 0.0948,
             'label': 'Bo5 fav 4+ joven',
             'mean_p_fav': 0.6778,
             'n': 563,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 0-4 joven',
             'brier': 0.18506,
             'fav_win_rate': 0.739,
             'format': 5,
             'gap': 0.0772,
             'label': 'Bo5 fav 0-4 joven',
             'mean_p_fav': 0.6618,
             'n': 525,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 0-4 viejo',
             'brier': 0.192038,
             'fav_win_rate': 0.7006,
             'format': 5,
             'gap': 0.0351,
             'label': 'Bo5 fav 0-4 viejo',
             'mean_p_fav': 0.6655,
             'n': 471,
             'period': 'test 2022-2026'},
            {'age_bin': 'fav 4+ viejo',
             'brier': 0.197075,
             'fav_win_rate': 0.6646,
             'format': 5,
             'gap': 0.0031,
             'label': 'Bo5 fav 4+ viejo',
             'mean_p_fav': 0.6615,
             'n': 483,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _age_bin(diff):
    if diff <= -4.0:
        return AGE_BINS[0]
    if diff < 0.0:
        return AGE_BINS[1]
    if diff < 4.0:
        return AGE_BINS[2]
    return AGE_BINS[3]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    edad_g, edad_p) de la muestra comun con ranking."""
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
                try:
                    best_of = int(r.get("best_of") or 3)
                except (TypeError, ValueError):
                    best_of = 3
                data.append((year, p, best_of, wa, la))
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


def _cell(label, fmt, age_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "age_bin": age_bin, "period": period,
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
        for year, p, bo, wa, la in data:
            if year in years:
                diff = (wa - la) if p >= 0.5 else (la - wa)
                recs.append((p, bo, _age_bin(diff)))
        for fmt in (3, 5):
            for age_bin in AGE_BINS:
                ps = [p for p, bo, b in recs
                      if bo == fmt and b == age_bin]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {age_bin}", fmt, age_bin,
                        period, ps))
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
        "proxy": "best_of y winner_age/loser_age reales "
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
    """Celda real (0-3 Bo3, 4-7 Bo5; joven a viejo)."""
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
