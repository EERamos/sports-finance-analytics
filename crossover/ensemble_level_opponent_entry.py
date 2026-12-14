"""Error del ensamble por nivel x entrada del rival
(ola 72), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce nivel de
torneo real (tourney_level: G Grand Slam, M Masters
1000, A ATP 250/500, Otros D/F/O, agrupacion de la ola
31) x tipo de entrada DEL RIVAL, el no favorito
(directo/Q/WC/LL, campos reales winner_entry/
loser_entry). Distinto de transicion x entrada del
rival (ola 71), de superficie x entrada del rival (ola
70), de nivel x brecha (ola 31) y de nivel solo (ola
24): aqui se pregunta en que nivel vive la prima del
rival Q. Muestra comun 19.732; rivales con otro codigo
(175 validacion, 205 test) fuera de las celdas,
declarado. Otros rival Q/WC/LL estan vacias en ambos
periodos (esos torneos no usan codigos de entrada),
declarado; la celda no vacia mas chica es Grand Slam
rival LL en validacion (n=42).

Titular honesto: contra rival Q el favorito rinde por
debajo de lo declarado en test en los tres niveles
grandes, y la brecha vive en Masters 1000: -3,10 pp
validacion (n=299) a -6,29 pp test (n=474, Brier
0,229660); ATP 250/500 rival Q -2,74 a -1,54 pp
(n=685/863) y Grand Slam rival Q voltea de +3,40 pp
(n=190) a -1,52 pp test (n=192). Rival directo en
Grand Slam replica positivo y grande (+6,08 a +6,58
pp, n=1.410/1.670: la timidez Bo5 de siempre); rival
WC cerca de cero en los tres niveles en test.
Confusores: nivel correlacionado con formato Bo5,
superficie y calendario, entrada del rival
correlacionada con la del favorito, sin intervalos;
diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-level-opponent-entry
docs/data/ensemble_level_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_level_gap import LEVELS
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{label} rival {name}"
               for _c, label in LEVELS
               for _e, name in ENTRY_BINS)

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-level-opponent-entry.
REAL = {'bins': [{'brier': 0.190574,
           'entry': 'Q',
           'fav_win_rate': 0.7211,
           'gap': 0.034,
           'label': 'Grand Slam (G) rival Q',
           'level': 'G',
           'mean_p_fav': 0.6871,
           'n': 190,
           'period': 'validación 2018-2021'},
          {'brier': 0.217064,
           'entry': 'Q',
           'fav_win_rate': 0.6388,
           'gap': -0.031,
           'label': 'Masters 1000 (M) rival Q',
           'level': 'M',
           'mean_p_fav': 0.6698,
           'n': 299,
           'period': 'validación 2018-2021'},
          {'brier': 0.224617,
           'entry': 'Q',
           'fav_win_rate': 0.6161,
           'gap': -0.0274,
           'label': 'ATP 250/500 (A) rival Q',
           'level': 'A',
           'mean_p_fav': 0.6435,
           'n': 685,
           'period': 'validación 2018-2021'},
          {'brier': 0.184866,
           'entry': 'Q',
           'fav_win_rate': 0.6771,
           'gap': -0.0152,
           'label': 'Grand Slam (G) rival Q',
           'level': 'G',
           'mean_p_fav': 0.6923,
           'n': 192,
           'period': 'test 2022-2026'},
          {'brier': 0.22966,
           'entry': 'Q',
           'fav_win_rate': 0.616,
           'gap': -0.0629,
           'label': 'Masters 1000 (M) rival Q',
           'level': 'M',
           'mean_p_fav': 0.6789,
           'n': 474,
           'period': 'test 2022-2026'},
          {'brier': 0.222556,
           'entry': 'Q',
           'fav_win_rate': 0.6373,
           'gap': -0.0154,
           'label': 'ATP 250/500 (A) rival Q',
           'level': 'A',
           'mean_p_fav': 0.6527,
           'n': 863,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 205,
                    'validación 2018-2021': 175},
 'headline': [{'brier': 0.181064,
               'entry': 'directo',
               'fav_win_rate': 0.7299,
               'gap': 0.0658,
               'label': 'Grand Slam (G) rival directo',
               'level': 'G',
               'mean_p_fav': 0.6641,
               'n': 1670,
               'period': 'test 2022-2026'},
              {'brier': 0.184866,
               'entry': 'Q',
               'fav_win_rate': 0.6771,
               'gap': -0.0152,
               'label': 'Grand Slam (G) rival Q',
               'level': 'G',
               'mean_p_fav': 0.6923,
               'n': 192,
               'period': 'test 2022-2026'},
              {'brier': 0.210586,
               'entry': 'WC',
               'fav_win_rate': 0.6739,
               'gap': -0.006,
               'label': 'Grand Slam (G) rival WC',
               'level': 'G',
               'mean_p_fav': 0.6799,
               'n': 92,
               'period': 'test 2022-2026'},
              {'brier': 0.21156,
               'entry': 'LL',
               'fav_win_rate': 0.75,
               'gap': 0.0699,
               'label': 'Grand Slam (G) rival LL',
               'level': 'G',
               'mean_p_fav': 0.6801,
               'n': 48,
               'period': 'test 2022-2026'},
              {'brier': 0.215781,
               'entry': 'directo',
               'fav_win_rate': 0.6521,
               'gap': 0.0075,
               'label': 'Masters 1000 (M) rival directo',
               'level': 'M',
               'mean_p_fav': 0.6446,
               'n': 2127,
               'period': 'test 2022-2026'},
              {'brier': 0.22966,
               'entry': 'Q',
               'fav_win_rate': 0.616,
               'gap': -0.0629,
               'label': 'Masters 1000 (M) rival Q',
               'level': 'M',
               'mean_p_fav': 0.6789,
               'n': 474,
               'period': 'test 2022-2026'},
              {'brier': 0.221684,
               'entry': 'WC',
               'fav_win_rate': 0.6579,
               'gap': 0.0017,
               'label': 'Masters 1000 (M) rival WC',
               'level': 'M',
               'mean_p_fav': 0.6562,
               'n': 152,
               'period': 'test 2022-2026'},
              {'brier': 0.224599,
               'entry': 'LL',
               'fav_win_rate': 0.6481,
               'gap': -0.0174,
               'label': 'Masters 1000 (M) rival LL',
               'level': 'M',
               'mean_p_fav': 0.6655,
               'n': 108,
               'period': 'test 2022-2026'},
              {'brier': 0.223786,
               'entry': 'directo',
               'fav_win_rate': 0.6232,
               'gap': -0.0004,
               'label': 'ATP 250/500 (A) rival directo',
               'level': 'A',
               'mean_p_fav': 0.6236,
               'n': 4124,
               'period': 'test 2022-2026'},
              {'brier': 0.222556,
               'entry': 'Q',
               'fav_win_rate': 0.6373,
               'gap': -0.0154,
               'label': 'ATP 250/500 (A) rival Q',
               'level': 'A',
               'mean_p_fav': 0.6527,
               'n': 863,
               'period': 'test 2022-2026'},
              {'brier': 0.209692,
               'entry': 'WC',
               'fav_win_rate': 0.6591,
               'gap': 0.0147,
               'label': 'ATP 250/500 (A) rival WC',
               'level': 'A',
               'mean_p_fav': 0.6444,
               'n': 487,
               'period': 'test 2022-2026'},
              {'brier': 0.213324,
               'entry': 'LL',
               'fav_win_rate': 0.6582,
               'gap': 0.0014,
               'label': 'ATP 250/500 (A) rival LL',
               'level': 'A',
               'mean_p_fav': 0.6568,
               'n': 237,
               'period': 'test 2022-2026'},
              {'brier': 0.213662,
               'entry': 'directo',
               'fav_win_rate': 0.6496,
               'gap': 0.0067,
               'label': 'Otros (D/F/O) rival directo',
               'level': 'X',
               'mean_p_fav': 0.6429,
               'n': 508,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'sin proxy: tourney_level real (G/M/A, Otros '
          'D/F/O agrupados como ola 31); '
          'winner_entry/loser_entry del rival (no '
          'favorito) reales de la fuente; Otros rival '
          'Q/WC/LL vacias en ambos periodos, declarado',
 'sample': 19732,
 'signed': [{'brier': 0.183252,
             'entry': 'directo',
             'fav_win_rate': 0.727,
             'gap': 0.0608,
             'label': 'Grand Slam (G) rival directo',
             'level': 'G',
             'mean_p_fav': 0.6662,
             'n': 1410,
             'period': 'validación 2018-2021'},
            {'brier': 0.190574,
             'entry': 'Q',
             'fav_win_rate': 0.7211,
             'gap': 0.034,
             'label': 'Grand Slam (G) rival Q',
             'level': 'G',
             'mean_p_fav': 0.6871,
             'n': 190,
             'period': 'validación 2018-2021'},
            {'brier': 0.19091,
             'entry': 'WC',
             'fav_win_rate': 0.6727,
             'gap': -0.014,
             'label': 'Grand Slam (G) rival WC',
             'level': 'G',
             'mean_p_fav': 0.6867,
             'n': 55,
             'period': 'validación 2018-2021'},
            {'brier': 0.162201,
             'entry': 'LL',
             'fav_win_rate': 0.8095,
             'gap': 0.1336,
             'label': 'Grand Slam (G) rival LL',
             'level': 'G',
             'mean_p_fav': 0.6759,
             'n': 42,
             'period': 'validación 2018-2021'},
            {'brier': 0.219479,
             'entry': 'directo',
             'fav_win_rate': 0.6378,
             'gap': -0.0093,
             'label': 'Masters 1000 (M) rival directo',
             'level': 'M',
             'mean_p_fav': 0.6471,
             'n': 1248,
             'period': 'validación 2018-2021'},
            {'brier': 0.217064,
             'entry': 'Q',
             'fav_win_rate': 0.6388,
             'gap': -0.031,
             'label': 'Masters 1000 (M) rival Q',
             'level': 'M',
             'mean_p_fav': 0.6698,
             'n': 299,
             'period': 'validación 2018-2021'},
            {'brier': 0.192724,
             'entry': 'WC',
             'fav_win_rate': 0.6832,
             'gap': 0.0077,
             'label': 'Masters 1000 (M) rival WC',
             'level': 'M',
             'mean_p_fav': 0.6755,
             'n': 101,
             'period': 'validación 2018-2021'},
            {'brier': 0.205591,
             'entry': 'LL',
             'fav_win_rate': 0.75,
             'gap': 0.0808,
             'label': 'Masters 1000 (M) rival LL',
             'level': 'M',
             'mean_p_fav': 0.6692,
             'n': 52,
             'period': 'validación 2018-2021'},
            {'brier': 0.225106,
             'entry': 'directo',
             'fav_win_rate': 0.6267,
             'gap': 0.0118,
             'label': 'ATP 250/500 (A) rival directo',
             'level': 'A',
             'mean_p_fav': 0.6149,
             'n': 3327,
             'period': 'validación 2018-2021'},
            {'brier': 0.224617,
             'entry': 'Q',
             'fav_win_rate': 0.6161,
             'gap': -0.0274,
             'label': 'ATP 250/500 (A) rival Q',
             'level': 'A',
             'mean_p_fav': 0.6435,
             'n': 685,
             'period': 'validación 2018-2021'},
            {'brier': 0.221012,
             'entry': 'WC',
             'fav_win_rate': 0.651,
             'gap': 0.0043,
             'label': 'ATP 250/500 (A) rival WC',
             'level': 'A',
             'mean_p_fav': 0.6467,
             'n': 341,
             'period': 'validación 2018-2021'},
            {'brier': 0.216162,
             'entry': 'LL',
             'fav_win_rate': 0.6704,
             'gap': 0.0172,
             'label': 'ATP 250/500 (A) rival LL',
             'level': 'A',
             'mean_p_fav': 0.6532,
             'n': 179,
             'period': 'validación 2018-2021'},
            {'brier': 0.207252,
             'entry': 'directo',
             'fav_win_rate': 0.6774,
             'gap': 0.0363,
             'label': 'Otros (D/F/O) rival directo',
             'level': 'X',
             'mean_p_fav': 0.6411,
             'n': 341,
             'period': 'validación 2018-2021'},
            {'brier': 0.181064,
             'entry': 'directo',
             'fav_win_rate': 0.7299,
             'gap': 0.0658,
             'label': 'Grand Slam (G) rival directo',
             'level': 'G',
             'mean_p_fav': 0.6641,
             'n': 1670,
             'period': 'test 2022-2026'},
            {'brier': 0.184866,
             'entry': 'Q',
             'fav_win_rate': 0.6771,
             'gap': -0.0152,
             'label': 'Grand Slam (G) rival Q',
             'level': 'G',
             'mean_p_fav': 0.6923,
             'n': 192,
             'period': 'test 2022-2026'},
            {'brier': 0.210586,
             'entry': 'WC',
             'fav_win_rate': 0.6739,
             'gap': -0.006,
             'label': 'Grand Slam (G) rival WC',
             'level': 'G',
             'mean_p_fav': 0.6799,
             'n': 92,
             'period': 'test 2022-2026'},
            {'brier': 0.21156,
             'entry': 'LL',
             'fav_win_rate': 0.75,
             'gap': 0.0699,
             'label': 'Grand Slam (G) rival LL',
             'level': 'G',
             'mean_p_fav': 0.6801,
             'n': 48,
             'period': 'test 2022-2026'},
            {'brier': 0.215781,
             'entry': 'directo',
             'fav_win_rate': 0.6521,
             'gap': 0.0075,
             'label': 'Masters 1000 (M) rival directo',
             'level': 'M',
             'mean_p_fav': 0.6446,
             'n': 2127,
             'period': 'test 2022-2026'},
            {'brier': 0.22966,
             'entry': 'Q',
             'fav_win_rate': 0.616,
             'gap': -0.0629,
             'label': 'Masters 1000 (M) rival Q',
             'level': 'M',
             'mean_p_fav': 0.6789,
             'n': 474,
             'period': 'test 2022-2026'},
            {'brier': 0.221684,
             'entry': 'WC',
             'fav_win_rate': 0.6579,
             'gap': 0.0017,
             'label': 'Masters 1000 (M) rival WC',
             'level': 'M',
             'mean_p_fav': 0.6562,
             'n': 152,
             'period': 'test 2022-2026'},
            {'brier': 0.224599,
             'entry': 'LL',
             'fav_win_rate': 0.6481,
             'gap': -0.0174,
             'label': 'Masters 1000 (M) rival LL',
             'level': 'M',
             'mean_p_fav': 0.6655,
             'n': 108,
             'period': 'test 2022-2026'},
            {'brier': 0.223786,
             'entry': 'directo',
             'fav_win_rate': 0.6232,
             'gap': -0.0004,
             'label': 'ATP 250/500 (A) rival directo',
             'level': 'A',
             'mean_p_fav': 0.6236,
             'n': 4124,
             'period': 'test 2022-2026'},
            {'brier': 0.222556,
             'entry': 'Q',
             'fav_win_rate': 0.6373,
             'gap': -0.0154,
             'label': 'ATP 250/500 (A) rival Q',
             'level': 'A',
             'mean_p_fav': 0.6527,
             'n': 863,
             'period': 'test 2022-2026'},
            {'brier': 0.209692,
             'entry': 'WC',
             'fav_win_rate': 0.6591,
             'gap': 0.0147,
             'label': 'ATP 250/500 (A) rival WC',
             'level': 'A',
             'mean_p_fav': 0.6444,
             'n': 487,
             'period': 'test 2022-2026'},
            {'brier': 0.213324,
             'entry': 'LL',
             'fav_win_rate': 0.6582,
             'gap': 0.0014,
             'label': 'ATP 250/500 (A) rival LL',
             'level': 'A',
             'mean_p_fav': 0.6568,
             'n': 237,
             'period': 'test 2022-2026'},
            {'brier': 0.213662,
             'entry': 'directo',
             'fav_win_rate': 0.6496,
             'gap': 0.0067,
             'label': 'Otros (D/F/O) rival directo',
             'level': 'X',
             'mean_p_fav': 0.6429,
             'n': 508,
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
                month = r["tourney_level"]
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, month,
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



def _level(code):
    return code if code in ("G", "M", "A") else "X"


def _cell(label, level, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "level": level,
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
                recs.append((p, _level(level), oe))
        excluded[period] = sum(
            1 for _p, _l, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for code, label in LEVELS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, lv, oe in recs
                      if lv == code and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{label} rival {name}", code,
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
        "proxy": "sin proxy: tourney_level real (G/M/A, "
                 "Otros D/F/O agrupados como ola 31); "
                 "winner_entry/loser_entry del rival (no "
                 "favorito) reales de la fuente; Otros "
                 "rival Q/WC/LL vacias en ambos periodos, "
                 "declarado",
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


def analyze(index=5):
    """Celda real (0-3 Grand Slam rival directo/Q/WC/LL,
    4-7 Masters, 8-11 ATP 250/500, 12-15 Otros; Otros
    Q/WC/LL vacias, filas ausentes declarado)."""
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
