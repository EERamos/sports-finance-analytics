"""Error del ensamble por cuadro x entrada del rival
(ola 74), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce tramo de
cuadro real (draw_size agrupado como ola 45: grande
96+128, mediano 48-64, chico 28+32, resto 24 o menos)
x tipo de entrada DEL RIVAL, el no favorito
(directo/Q/WC/LL, campos reales winner_entry/
loser_entry), sin proxy. Distinto de ronda x entrada
del rival (ola 73), de nivel x entrada del rival (ola
72) y de cuadro solo (ola 45): aqui se pregunta en que
tamano de cuadro vive la prima del rival Q. Muestra
comun 19.732; rivales con otro codigo fuera de las
celdas, declarado. Titular honesto: en cuadro grande contra rival Q el
favorito voltea de +1,35 pp validacion (n=274) a
-7,24 pp test (n=523, Brier 0,221549); en cuadro
chico rival Q es negativo en ambos periodos
(-3,46 pp, n=634, a -1,35 pp test, n=812) y en
mediano voltea de -1,28 a +1,47 pp (n=266/194).
Rival directo replica positivo en test en los tres
tramos principales (+3,76/+0,60/+0,16 pp); resto
rival Q/WC/LL estan vacias en ambos periodos,
declarado; la celda no vacia mas chica es mediano
rival LL en test (n=49). Rivales con otro codigo:
175 validacion, 205 test, fuera de las celdas.
Confusores: cuadro correlacionado con nivel, ronda,
formato y superficie; entrada del rival correlacionada
con la del favorito; sin intervalos; diagnostico, no
recalibracion validada.
Regenerable: python3 -m crossover
--export-draw-opponent-entry
docs/data/ensemble_draw_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_draw_size import DRAW_BINS, _in_bin
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{label} rival {name}"
               for label, _codes in DRAW_BINS
               for _e, name in ENTRY_BINS)

REAL = {'bins': [{'brier': 0.204123,
           'draw_bin': 'grande (96+128)',
           'entry': 'Q',
           'fav_win_rate': 0.6898,
           'gap': 0.0135,
           'label': 'grande (96+128) rival Q',
           'mean_p_fav': 0.6763,
           'n': 274,
           'period': 'validación 2018-2021'},
          {'brier': 0.209055,
           'draw_bin': 'mediano (48-64)',
           'entry': 'Q',
           'fav_win_rate': 0.6579,
           'gap': -0.0128,
           'label': 'mediano (48-64) rival Q',
           'mean_p_fav': 0.6707,
           'n': 266,
           'period': 'validación 2018-2021'},
          {'brier': 0.226238,
           'draw_bin': 'chico (28+32)',
           'entry': 'Q',
           'fav_win_rate': 0.6088,
           'gap': -0.0346,
           'label': 'chico (28+32) rival Q',
           'mean_p_fav': 0.6434,
           'n': 634,
           'period': 'validación 2018-2021'},
          {'brier': 0.221549,
           'draw_bin': 'grande (96+128)',
           'entry': 'Q',
           'fav_win_rate': 0.6099,
           'gap': -0.0724,
           'label': 'grande (96+128) rival Q',
           'mean_p_fav': 0.6823,
           'n': 523,
           'period': 'test 2022-2026'},
          {'brier': 0.204971,
           'draw_bin': 'mediano (48-64)',
           'entry': 'Q',
           'fav_win_rate': 0.6907,
           'gap': 0.0147,
           'label': 'mediano (48-64) rival Q',
           'mean_p_fav': 0.676,
           'n': 194,
           'period': 'test 2022-2026'},
          {'brier': 0.222642,
           'draw_bin': 'chico (28+32)',
           'entry': 'Q',
           'fav_win_rate': 0.6392,
           'gap': -0.0135,
           'label': 'chico (28+32) rival Q',
           'mean_p_fav': 0.6527,
           'n': 812,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 205,
                    'validación 2018-2021': 175},
 'headline': [{'brier': 0.197079,
               'draw_bin': 'grande (96+128)',
               'entry': 'directo',
               'fav_win_rate': 0.6937,
               'gap': 0.0376,
               'label': 'grande (96+128) rival directo',
               'mean_p_fav': 0.6561,
               'n': 3164,
               'period': 'test 2022-2026'},
              {'brier': 0.221549,
               'draw_bin': 'grande (96+128)',
               'entry': 'Q',
               'fav_win_rate': 0.6099,
               'gap': -0.0724,
               'label': 'grande (96+128) rival Q',
               'mean_p_fav': 0.6823,
               'n': 523,
               'period': 'test 2022-2026'},
              {'brier': 0.21502,
               'draw_bin': 'grande (96+128)',
               'entry': 'WC',
               'fav_win_rate': 0.6793,
               'gap': 0.0132,
               'label': 'grande (96+128) rival WC',
               'mean_p_fav': 0.6661,
               'n': 184,
               'period': 'test 2022-2026'},
              {'brier': 0.227548,
               'draw_bin': 'grande (96+128)',
               'entry': 'LL',
               'fav_win_rate': 0.6581,
               'gap': -0.0213,
               'label': 'grande (96+128) rival LL',
               'mean_p_fav': 0.6794,
               'n': 117,
               'period': 'test 2022-2026'},
              {'brier': 0.217345,
               'draw_bin': 'mediano (48-64)',
               'entry': 'directo',
               'fav_win_rate': 0.6386,
               'gap': 0.006,
               'label': 'mediano (48-64) rival directo',
               'mean_p_fav': 0.6326,
               'n': 1032,
               'period': 'test 2022-2026'},
              {'brier': 0.204971,
               'draw_bin': 'mediano (48-64)',
               'entry': 'Q',
               'fav_win_rate': 0.6907,
               'gap': 0.0147,
               'label': 'mediano (48-64) rival Q',
               'mean_p_fav': 0.676,
               'n': 194,
               'period': 'test 2022-2026'},
              {'brier': 0.220081,
               'draw_bin': 'mediano (48-64)',
               'entry': 'WC',
               'fav_win_rate': 0.596,
               'gap': -0.0475,
               'label': 'mediano (48-64) rival WC',
               'mean_p_fav': 0.6435,
               'n': 99,
               'period': 'test 2022-2026'},
              {'brier': 0.206055,
               'draw_bin': 'mediano (48-64)',
               'entry': 'LL',
               'fav_win_rate': 0.7347,
               'gap': 0.0925,
               'label': 'mediano (48-64) rival LL',
               'mean_p_fav': 0.6422,
               'n': 49,
               'period': 'test 2022-2026'},
              {'brier': 0.224431,
               'draw_bin': 'chico (28+32)',
               'entry': 'directo',
               'fav_win_rate': 0.6239,
               'gap': 0.0016,
               'label': 'chico (28+32) rival directo',
               'mean_p_fav': 0.6223,
               'n': 3568,
               'period': 'test 2022-2026'},
              {'brier': 0.222642,
               'draw_bin': 'chico (28+32)',
               'entry': 'Q',
               'fav_win_rate': 0.6392,
               'gap': -0.0135,
               'label': 'chico (28+32) rival Q',
               'mean_p_fav': 0.6527,
               'n': 812,
               'period': 'test 2022-2026'},
              {'brier': 0.209461,
               'draw_bin': 'chico (28+32)',
               'entry': 'WC',
               'fav_win_rate': 0.6674,
               'gap': 0.0205,
               'label': 'chico (28+32) rival WC',
               'mean_p_fav': 0.6469,
               'n': 448,
               'period': 'test 2022-2026'},
              {'brier': 0.212553,
               'draw_bin': 'chico (28+32)',
               'entry': 'LL',
               'fav_win_rate': 0.6564,
               'gap': -0.0009,
               'label': 'chico (28+32) rival LL',
               'mean_p_fav': 0.6573,
               'n': 227,
               'period': 'test 2022-2026'},
              {'brier': 0.216764,
               'draw_bin': 'resto (24 o menos)',
               'entry': 'directo',
               'fav_win_rate': 0.6406,
               'gap': -0.0047,
               'label': 'resto (24 o menos) rival directo',
               'mean_p_fav': 0.6453,
               'n': 665,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'sin proxy: draw_size real agrupado en tramos '
          'grande/mediano/chico/resto como ola 45; '
          'winner_entry/loser_entry del rival (no '
          'favorito) reales de la fuente',
 'sample': 19732,
 'signed': [{'brier': 0.194177,
             'draw_bin': 'grande (96+128)',
             'entry': 'directo',
             'fav_win_rate': 0.6964,
             'gap': 0.0331,
             'label': 'grande (96+128) rival directo',
             'mean_p_fav': 0.6633,
             'n': 1818,
             'period': 'validación 2018-2021'},
            {'brier': 0.204123,
             'draw_bin': 'grande (96+128)',
             'entry': 'Q',
             'fav_win_rate': 0.6898,
             'gap': 0.0135,
             'label': 'grande (96+128) rival Q',
             'mean_p_fav': 0.6763,
             'n': 274,
             'period': 'validación 2018-2021'},
            {'brier': 0.202773,
             'draw_bin': 'grande (96+128)',
             'entry': 'WC',
             'fav_win_rate': 0.6622,
             'gap': -0.0208,
             'label': 'grande (96+128) rival WC',
             'mean_p_fav': 0.683,
             'n': 74,
             'period': 'validación 2018-2021'},
            {'brier': 0.175638,
             'draw_bin': 'grande (96+128)',
             'entry': 'LL',
             'fav_win_rate': 0.7963,
             'gap': 0.1248,
             'label': 'grande (96+128) rival LL',
             'mean_p_fav': 0.6715,
             'n': 54,
             'period': 'validación 2018-2021'},
            {'brier': 0.214705,
             'draw_bin': 'mediano (48-64)',
             'entry': 'directo',
             'fav_win_rate': 0.6528,
             'gap': 0.0163,
             'label': 'mediano (48-64) rival directo',
             'mean_p_fav': 0.6365,
             'n': 1273,
             'period': 'validación 2018-2021'},
            {'brier': 0.209055,
             'draw_bin': 'mediano (48-64)',
             'entry': 'Q',
             'fav_win_rate': 0.6579,
             'gap': -0.0128,
             'label': 'mediano (48-64) rival Q',
             'mean_p_fav': 0.6707,
             'n': 266,
             'period': 'validación 2018-2021'},
            {'brier': 0.195778,
             'draw_bin': 'mediano (48-64)',
             'entry': 'WC',
             'fav_win_rate': 0.678,
             'gap': 0.0117,
             'label': 'mediano (48-64) rival WC',
             'mean_p_fav': 0.6663,
             'n': 118,
             'period': 'validación 2018-2021'},
            {'brier': 0.238585,
             'draw_bin': 'mediano (48-64)',
             'entry': 'LL',
             'fav_win_rate': 0.6377,
             'gap': -0.0419,
             'label': 'mediano (48-64) rival LL',
             'mean_p_fav': 0.6796,
             'n': 69,
             'period': 'validación 2018-2021'},
            {'brier': 0.227815,
             'draw_bin': 'chico (28+32)',
             'entry': 'directo',
             'fav_win_rate': 0.6211,
             'gap': 0.01,
             'label': 'chico (28+32) rival directo',
             'mean_p_fav': 0.6111,
             'n': 2763,
             'period': 'validación 2018-2021'},
            {'brier': 0.226238,
             'draw_bin': 'chico (28+32)',
             'entry': 'Q',
             'fav_win_rate': 0.6088,
             'gap': -0.0346,
             'label': 'chico (28+32) rival Q',
             'mean_p_fav': 0.6434,
             'n': 634,
             'period': 'validación 2018-2021'},
            {'brier': 0.220404,
             'draw_bin': 'chico (28+32)',
             'entry': 'WC',
             'fav_win_rate': 0.6525,
             'gap': 0.0054,
             'label': 'chico (28+32) rival WC',
             'mean_p_fav': 0.6471,
             'n': 305,
             'period': 'validación 2018-2021'},
            {'brier': 0.201662,
             'draw_bin': 'chico (28+32)',
             'entry': 'LL',
             'fav_win_rate': 0.7067,
             'gap': 0.0604,
             'label': 'chico (28+32) rival LL',
             'mean_p_fav': 0.6463,
             'n': 150,
             'period': 'validación 2018-2021'},
            {'brier': 0.203618,
             'draw_bin': 'resto (24 o menos)',
             'entry': 'directo',
             'fav_win_rate': 0.6864,
             'gap': 0.037,
             'label': 'resto (24 o menos) rival directo',
             'mean_p_fav': 0.6494,
             'n': 472,
             'period': 'validación 2018-2021'},
            {'brier': 0.197079,
             'draw_bin': 'grande (96+128)',
             'entry': 'directo',
             'fav_win_rate': 0.6937,
             'gap': 0.0376,
             'label': 'grande (96+128) rival directo',
             'mean_p_fav': 0.6561,
             'n': 3164,
             'period': 'test 2022-2026'},
            {'brier': 0.221549,
             'draw_bin': 'grande (96+128)',
             'entry': 'Q',
             'fav_win_rate': 0.6099,
             'gap': -0.0724,
             'label': 'grande (96+128) rival Q',
             'mean_p_fav': 0.6823,
             'n': 523,
             'period': 'test 2022-2026'},
            {'brier': 0.21502,
             'draw_bin': 'grande (96+128)',
             'entry': 'WC',
             'fav_win_rate': 0.6793,
             'gap': 0.0132,
             'label': 'grande (96+128) rival WC',
             'mean_p_fav': 0.6661,
             'n': 184,
             'period': 'test 2022-2026'},
            {'brier': 0.227548,
             'draw_bin': 'grande (96+128)',
             'entry': 'LL',
             'fav_win_rate': 0.6581,
             'gap': -0.0213,
             'label': 'grande (96+128) rival LL',
             'mean_p_fav': 0.6794,
             'n': 117,
             'period': 'test 2022-2026'},
            {'brier': 0.217345,
             'draw_bin': 'mediano (48-64)',
             'entry': 'directo',
             'fav_win_rate': 0.6386,
             'gap': 0.006,
             'label': 'mediano (48-64) rival directo',
             'mean_p_fav': 0.6326,
             'n': 1032,
             'period': 'test 2022-2026'},
            {'brier': 0.204971,
             'draw_bin': 'mediano (48-64)',
             'entry': 'Q',
             'fav_win_rate': 0.6907,
             'gap': 0.0147,
             'label': 'mediano (48-64) rival Q',
             'mean_p_fav': 0.676,
             'n': 194,
             'period': 'test 2022-2026'},
            {'brier': 0.220081,
             'draw_bin': 'mediano (48-64)',
             'entry': 'WC',
             'fav_win_rate': 0.596,
             'gap': -0.0475,
             'label': 'mediano (48-64) rival WC',
             'mean_p_fav': 0.6435,
             'n': 99,
             'period': 'test 2022-2026'},
            {'brier': 0.206055,
             'draw_bin': 'mediano (48-64)',
             'entry': 'LL',
             'fav_win_rate': 0.7347,
             'gap': 0.0925,
             'label': 'mediano (48-64) rival LL',
             'mean_p_fav': 0.6422,
             'n': 49,
             'period': 'test 2022-2026'},
            {'brier': 0.224431,
             'draw_bin': 'chico (28+32)',
             'entry': 'directo',
             'fav_win_rate': 0.6239,
             'gap': 0.0016,
             'label': 'chico (28+32) rival directo',
             'mean_p_fav': 0.6223,
             'n': 3568,
             'period': 'test 2022-2026'},
            {'brier': 0.222642,
             'draw_bin': 'chico (28+32)',
             'entry': 'Q',
             'fav_win_rate': 0.6392,
             'gap': -0.0135,
             'label': 'chico (28+32) rival Q',
             'mean_p_fav': 0.6527,
             'n': 812,
             'period': 'test 2022-2026'},
            {'brier': 0.209461,
             'draw_bin': 'chico (28+32)',
             'entry': 'WC',
             'fav_win_rate': 0.6674,
             'gap': 0.0205,
             'label': 'chico (28+32) rival WC',
             'mean_p_fav': 0.6469,
             'n': 448,
             'period': 'test 2022-2026'},
            {'brier': 0.212553,
             'draw_bin': 'chico (28+32)',
             'entry': 'LL',
             'fav_win_rate': 0.6564,
             'gap': -0.0009,
             'label': 'chico (28+32) rival LL',
             'mean_p_fav': 0.6573,
             'n': 227,
             'period': 'test 2022-2026'},
            {'brier': 0.216764,
             'draw_bin': 'resto (24 o menos)',
             'entry': 'directo',
             'fav_win_rate': 0.6406,
             'gap': -0.0047,
             'label': 'resto (24 o menos) rival directo',
             'mean_p_fav': 0.6453,
             'n': 665,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, nivel,
    entrada_g, entrada_p) de la muestra comun."""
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
                data.append((year, p, draw,
                             (r.get("winner_entry")
                              or "").strip(),
                             (r.get("loser_entry")
                              or "").strip()))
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



def _draw_bin(draw):
    for label, sizes in DRAW_BINS:
        if _in_bin(draw, sizes):
            return label
    return DRAW_BINS[-1][0]


def _cell(label, draw_bin, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "draw_bin": draw_bin,
            "entry": entry, "period": period,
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
    signed, excluded = [], {}
    for period, years in PERIODS:
        recs = []
        for year, p, level, we, le in data:
            if year in years:
                oe = le if p >= 0.5 else we
                recs.append((p, _draw_bin(level), oe))
        excluded[period] = sum(
            1 for _p, _l, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for label, _codes in DRAW_BINS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, lv, oe in recs
                      if lv == label and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{label} rival {name}", label,
                        name, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["entry"] == "Q"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "sin proxy: draw_size real agrupado en tramos "
                 "grande/mediano/chico/resto como ola 45; "
                 "winner_entry/loser_entry del rival (no "
                 "favorito) reales de la fuente",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "sample": data["sample"], "signed": data["signed"],
        "excluded_other": data["excluded_other"],
        "bins": data["bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=1):
    """Celda real (0-3 grande rival directo/Q/WC/LL,
    4-7 mediano, 8-11 chico, 12-15 resto; filas
    ausentes = celda vacia, declarado)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(LABELS):
        raise ValueError("celda fuera de la tabla")
    label = LABELS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "excluded_other": REAL["excluded_other"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
