"""Error del ensamble por tamano del cuadro (ola 45), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campo
verificado en la cache: draw_size (128: 7.710, 96: 1.330,
64: 4.231, 56: 550, 48: 329, 32: 12.587, 28: 2.160 y
24 o menos: el resto, en toda la cache sin filtrar).
Distinto de ronda del torneo (ola 44) y nivel (ola 31):
el tamano del cuadro NO es componente del ensamble,
aunque un cuadro grande mezcla mas rondas tempranas y
campos mas profundos. Muestra comun 2018-2026 con
ranking y >=10 partidos previos: 19.732.
Titular honesto: el cuadro grande infravalora al
favorito y el chico casi no. Grande (96+128): +3,07 pp
validacion (n=2.227, solo 128 en esa muestra) y
+2,13 pp test (n=4.026, Brier 0,202111); chico (28+32):
+0,41/+0,16 pp. El 128 solo sube a +3,87 pp test
(n=2.967) y el 96 lo arrastra (-2,75 pp, n=1.059, solo
en test); 48-56 y 28 tambien solo aparecen en test en
la muestra comun. El resto voltea de +3,70 a -0,47 pp:
no perseguir celdas chicas ni cambios de formato.
Diagnostico, no una variable nueva validada.
Regenerable: python3 -m crossover --export-draw-size
docs/data/ensemble_draw_size.json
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

# Tamano firmado tal como viene en la cache; 48 y 56 se
# agrupan (celdas chicas) y 24 o menos es el resto
# (finales RR y cuadros cortos).
CATEGORIES = ("128", "96", "64", "48-56", "32", "28",
              "resto (24 o menos)")
# Tramos de cuadro: grande, mediano, chico, resto.
DRAW_BINS = (("grande (96+128)", (96, 128)),
             ("mediano (48-64)", (48, 56, 64)),
             ("chico (28+32)", (28, 32)),
             ("resto (24 o menos)", None))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-draw-size (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'draw_bins': [{'brier': 0.19521,
                'fav_win_rate': 0.6965,
                'gap': 0.0307,
                'label': 'grande (96+128)',
                'mean_p_fav': 0.6658,
                'n': 2227,
                'period': 'validación 2018-2021'},
               {'brier': 0.213746,
                'fav_win_rate': 0.6537,
                'gap': 0.0081,
                'label': 'mediano (48-64)',
                'mean_p_fav': 0.6456,
                'n': 1753,
                'period': 'validación 2018-2021'},
               {'brier': 0.225851,
                'fav_win_rate': 0.6251,
                'gap': 0.0041,
                'label': 'chico (28+32)',
                'mean_p_fav': 0.621,
                'n': 3993,
                'period': 'validación 2018-2021'},
               {'brier': 0.203618,
                'fav_win_rate': 0.6864,
                'gap': 0.037,
                'label': 'resto (24 o menos)',
                'mean_p_fav': 0.6494,
                'n': 472,
                'period': 'validación 2018-2021'},
               {'brier': 0.202111,
                'fav_win_rate': 0.6816,
                'gap': 0.0213,
                'label': 'grande (96+128)',
                'mean_p_fav': 0.6603,
                'n': 4026,
                'period': 'test 2022-2026'},
               {'brier': 0.216117,
                'fav_win_rate': 0.6464,
                'gap': 0.0063,
                'label': 'mediano (48-64)',
                'mean_p_fav': 0.6401,
                'n': 1417,
                'period': 'test 2022-2026'},
               {'brier': 0.221979,
                'fav_win_rate': 0.6324,
                'gap': 0.0016,
                'label': 'chico (28+32)',
                'mean_p_fav': 0.6308,
                'n': 5179,
                'period': 'test 2022-2026'},
               {'brier': 0.216764,
                'fav_win_rate': 0.6406,
                'gap': -0.0047,
                'label': 'resto (24 o menos)',
                'mean_p_fav': 0.6453,
                'n': 665,
                'period': 'test 2022-2026'}],
 'headline': [{'brier': 0.19521,
               'fav_win_rate': 0.6965,
               'gap': 0.0307,
               'label': 'grande (96+128)',
               'mean_p_fav': 0.6658,
               'n': 2227,
               'period': 'validación 2018-2021'},
              {'brier': 0.225851,
               'fav_win_rate': 0.6251,
               'gap': 0.0041,
               'label': 'chico (28+32)',
               'mean_p_fav': 0.621,
               'n': 3993,
               'period': 'validación 2018-2021'},
              {'brier': 0.213746,
               'fav_win_rate': 0.6537,
               'gap': 0.0081,
               'label': 'mediano (48-64)',
               'mean_p_fav': 0.6456,
               'n': 1753,
               'period': 'validación 2018-2021'},
              {'brier': 0.203618,
               'fav_win_rate': 0.6864,
               'gap': 0.037,
               'label': 'resto (24 o menos)',
               'mean_p_fav': 0.6494,
               'n': 472,
               'period': 'validación 2018-2021'},
              {'brier': 0.202111,
               'fav_win_rate': 0.6816,
               'gap': 0.0213,
               'label': 'grande (96+128)',
               'mean_p_fav': 0.6603,
               'n': 4026,
               'period': 'test 2022-2026'},
              {'brier': 0.221979,
               'fav_win_rate': 0.6324,
               'gap': 0.0016,
               'label': 'chico (28+32)',
               'mean_p_fav': 0.6308,
               'n': 5179,
               'period': 'test 2022-2026'},
              {'brier': 0.216117,
               'fav_win_rate': 0.6464,
               'gap': 0.0063,
               'label': 'mediano (48-64)',
               'mean_p_fav': 0.6401,
               'n': 1417,
               'period': 'test 2022-2026'},
              {'brier': 0.216764,
               'fav_win_rate': 0.6406,
               'gap': -0.0047,
               'label': 'resto (24 o menos)',
               'mean_p_fav': 0.6453,
               'n': 665,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19732,
 'signed': [{'brier': 0.19521,
             'fav_win_rate': 0.6965,
             'gap': 0.0307,
             'label': '128',
             'mean_p_fav': 0.6658,
             'n': 2227,
             'period': 'validación 2018-2021'},
            {'brier': 0.213746,
             'fav_win_rate': 0.6537,
             'gap': 0.0081,
             'label': '64',
             'mean_p_fav': 0.6456,
             'n': 1753,
             'period': 'validación 2018-2021'},
            {'brier': 0.225851,
             'fav_win_rate': 0.6251,
             'gap': 0.0041,
             'label': '32',
             'mean_p_fav': 0.621,
             'n': 3993,
             'period': 'validación 2018-2021'},
            {'brier': 0.203618,
             'fav_win_rate': 0.6864,
             'gap': 0.037,
             'label': 'resto (24 o menos)',
             'mean_p_fav': 0.6494,
             'n': 472,
             'period': 'validación 2018-2021'},
            {'brier': 0.194074,
             'fav_win_rate': 0.7014,
             'gap': 0.0387,
             'label': '128',
             'mean_p_fav': 0.6627,
             'n': 2967,
             'period': 'test 2022-2026'},
            {'brier': 0.224627,
             'fav_win_rate': 0.6261,
             'gap': -0.0275,
             'label': '96',
             'mean_p_fav': 0.6536,
             'n': 1059,
             'period': 'test 2022-2026'},
            {'brier': 0.217506,
             'fav_win_rate': 0.6364,
             'gap': -0.004,
             'label': '64',
             'mean_p_fav': 0.6404,
             'n': 1114,
             'period': 'test 2022-2026'},
            {'brier': 0.211008,
             'fav_win_rate': 0.6832,
             'gap': 0.0444,
             'label': '48-56',
             'mean_p_fav': 0.6388,
             'n': 303,
             'period': 'test 2022-2026'},
            {'brier': 0.220062,
             'fav_win_rate': 0.6346,
             'gap': -0.0002,
             'label': '32',
             'mean_p_fav': 0.6348,
             'n': 4130,
             'period': 'test 2022-2026'},
            {'brier': 0.229524,
             'fav_win_rate': 0.6235,
             'gap': 0.0084,
             'label': '28',
             'mean_p_fav': 0.6151,
             'n': 1049,
             'period': 'test 2022-2026'},
            {'brier': 0.216764,
             'fav_win_rate': 0.6406,
             'gap': -0.0047,
             'label': 'resto (24 o menos)',
             'mean_p_fav': 0.6453,
             'n': 665,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _category(draw_size):
    if draw_size in (128, 96, 64, 32, 28):
        return str(draw_size)
    if draw_size in (48, 56):
        return "48-56"
    return CATEGORIES[6]


def _in_bin(draw_size, sizes):
    return draw_size <= 24 if sizes is None \
        else draw_size in sizes


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, cuadro)
    de la muestra comun con ranking."""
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
                draw = int(r["draw_size"])
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, draw))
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
    signed, draw_bins, headline = [], [], []
    for period, years in PERIODS:
        recs = [(p, d) for year, p, d in data
                if year in years]
        for label in CATEGORIES:
            ps = [p for p, d in recs
                  if _category(d) == label]
            if ps:
                signed.append(_cell(label, period, ps))
        for label, sizes in DRAW_BINS:
            ps = [p for p, d in recs if _in_bin(d, sizes)]
            if ps:
                draw_bins.append(_cell(label, period, ps))
        for label, sizes in (DRAW_BINS[0], DRAW_BINS[2],
                             DRAW_BINS[1], DRAW_BINS[3]):
            ps = [p for p, d in recs if _in_bin(d, sizes)]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "draw_bins": draw_bins, "headline": headline}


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
        "draw_bins": data["draw_bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Cuadro real (0 128 ... 6 resto 24 o menos)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(CATEGORIES):
        raise ValueError("cuadro fuera de la tabla")
    label = CATEGORIES[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "draw_bins": REAL["draw_bins"],
            "headline": REAL["headline"]}
