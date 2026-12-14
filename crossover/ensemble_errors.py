"""Errores del gran ensamble: calibración por favorito (ola 25).

La ola 24 repartió la ganancia por superficie y nivel; aquí
se mira el error mismo, en la MISMA muestra común y con los
pesos congelados (0,50/0,05/0,45): calibración por fuerza
del favorito (p del favorito en tramos 50-55, 55-60, 60-70,
70-80, 80-90 y 90+ %), concentración del error (qué fracción
de la suma de Brier explican los peores partidos) y los
mayores fallos individuales del test. Descriptivo fuera de
muestra, sin re-elegir pesos ni tramos para re-optimizar.

Titular en test 2022-2026 (n=11.287): el ensamble es
tímido con los favoritos fuertes, en el tramo 80-90 %
predice 84,1 % de media y el favorito gana 88,9 %
(brecha +4,8 pp; en validación +5,4 pp), y algo
sobreconfiado en partidos moneda (50-55 %: predice 52,5 %,
gana 51,0 %). El error es difuso, no de unos pocos
desastres: el peor 1 % de partidos explica solo el 3,3 %
de la suma de Brier y el peor 10 %, el 24,4 %. El mayor
fallo individual: p=4,4 % al ganador en Roland Garros
(fecha de inicio del torneo 2026-05-25, corte de la
caché). Límites: tramos anchos en la cola (90+ % n=152),
sin intervalos por tramo, y un fallo grande no es un error
del modelo si la p era honesta: con p=4,4 % eso pasa 1 de
cada 23 veces. Caché ATP hermana, Sackmann CC BY-NC-SA
4.0, corte 2026-05-25, 31.860 partidos. Regenerable:
python3 -m crossover --export-errors docs/data/ensemble_errors.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

GRAND_WEIGHTS = (0.5, 0.05, 0.45)
BINS = ((0.50, 0.55, "50–55 %"), (0.55, 0.60, "55–60 %"),
        (0.60, 0.70, "60–70 %"), (0.70, 0.80, "70–80 %"),
        (0.80, 0.90, "80–90 %"), (0.90, 1.01, "90+ %"))
PERIODS = ("test 2022-2026", "validación 2018-2021")

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-errors (ver docstring).
REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'license': 'CC BY-NC-SA 4.0',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45},
 'matches': 31860,
 'cutoff': '2026-05-25',
 'missing_rank': {'val': 20, 'test': 18},
 'missing_serve_stats': 1424,
 'totals': {'test 2022-2026': {'n': 11287,
                               'brier_grand': 0.21385,
                               'accuracy': 0.6522,
                               'ece_bins': 0.01535},
            'validación 2018-2021': {'n': 8445,
                                     'brier_grand': 0.21402,
                                     'accuracy': 0.6533,
                                     'ece_bins': 0.01495}},
 'rows': [{'period': 'test 2022-2026',
           'bin': '50–55 %',
           'lo': 0.5,
           'hi': 0.55,
           'n': 2419,
           'share': 0.2143,
           'mean_p_fav': 0.525,
           'fav_win_rate': 0.5097,
           'gap': -0.0153,
           'brier': 0.24996,
           'error_share': 0.2505},
          {'period': 'test 2022-2026',
           'bin': '55–60 %',
           'lo': 0.55,
           'hi': 0.6,
           'n': 2182,
           'share': 0.1933,
           'mean_p_fav': 0.5749,
           'fav_win_rate': 0.5807,
           'gap': 0.0057,
           'brier': 0.24293,
           'error_share': 0.2196},
          {'period': 'test 2022-2026',
           'bin': '60–70 %',
           'lo': 0.6,
           'hi': 0.7,
           'n': 3572,
           'share': 0.3165,
           'mean_p_fav': 0.6473,
           'fav_win_rate': 0.6604,
           'gap': 0.0131,
           'brier': 0.22377,
           'error_share': 0.3312},
          {'period': 'test 2022-2026',
           'bin': '70–80 %',
           'lo': 0.7,
           'hi': 0.8,
           'n': 2132,
           'share': 0.1889,
           'mean_p_fav': 0.7441,
           'fav_win_rate': 0.7603,
           'gap': 0.0162,
           'brier': 0.18156,
           'error_share': 0.1604},
          {'period': 'test 2022-2026',
           'bin': '80–90 %',
           'lo': 0.8,
           'hi': 0.9,
           'n': 830,
           'share': 0.0735,
           'mean_p_fav': 0.8409,
           'fav_win_rate': 0.8892,
           'gap': 0.0482,
           'brier': 0.10138,
           'error_share': 0.0349},
          {'period': 'test 2022-2026',
           'bin': '90+ %',
           'lo': 0.9,
           'hi': 1.0,
           'n': 152,
           'share': 0.0135,
           'mean_p_fav': 0.9246,
           'fav_win_rate': 0.9408,
           'gap': 0.0162,
           'brier': 0.05554,
           'error_share': 0.0035},
          {'period': 'validación 2018-2021',
           'bin': '50–55 %',
           'lo': 0.5,
           'hi': 0.55,
           'n': 1918,
           'share': 0.2271,
           'mean_p_fav': 0.525,
           'fav_win_rate': 0.5224,
           'gap': -0.0026,
           'brier': 0.24928,
           'error_share': 0.2645},
          {'period': 'validación 2018-2021',
           'bin': '55–60 %',
           'lo': 0.55,
           'hi': 0.6,
           'n': 1715,
           'share': 0.2031,
           'mean_p_fav': 0.5748,
           'fav_win_rate': 0.5866,
           'gap': 0.0118,
           'brier': 0.24254,
           'error_share': 0.2301},
          {'period': 'validación 2018-2021',
           'bin': '60–70 %',
           'lo': 0.6,
           'hi': 0.7,
           'n': 2577,
           'share': 0.3052,
           'mean_p_fav': 0.6457,
           'fav_win_rate': 0.6616,
           'gap': 0.0159,
           'brier': 0.22374,
           'error_share': 0.319},
          {'period': 'validación 2018-2021',
           'bin': '70–80 %',
           'lo': 0.7,
           'hi': 0.8,
           'n': 1501,
           'share': 0.1777,
           'mean_p_fav': 0.744,
           'fav_win_rate': 0.7588,
           'gap': 0.0148,
           'brier': 0.18224,
           'error_share': 0.1513},
          {'period': 'validación 2018-2021',
           'bin': '80–90 %',
           'lo': 0.8,
           'hi': 0.9,
           'n': 608,
           'share': 0.072,
           'mean_p_fav': 0.8407,
           'fav_win_rate': 0.8947,
           'gap': 0.0541,
           'brier': 0.09568,
           'error_share': 0.0322},
          {'period': 'validación 2018-2021',
           'bin': '90+ %',
           'lo': 0.9,
           'hi': 1.0,
           'n': 126,
           'share': 0.0149,
           'mean_p_fav': 0.9213,
           'fav_win_rate': 0.9603,
           'gap': 0.039,
           'brier': 0.0396,
           'error_share': 0.0028}],
 'concentration': {'test 2022-2026': {'top10': {'k': 10,
                                                'error_share': 0.0035},
                                      'top50': {'k': 50,
                                                'error_share': 0.0159},
                                      'top100': {'k': 100,
                                                 'error_share': 0.0298},
                                      'top1pct': {'k': 113,
                                                  'error_share': 0.0332},
                                      'top5pct': {'k': 564,
                                                  'error_share': 0.1365},
                                      'top10pct': {'k': 1129,
                                                   'error_share': 0.2437}},
                   'validación 2018-2021': {'top10': {'k': 10,
                                                      'error_share': 0.0045},
                                            'top50': {'k': 50,
                                                      'error_share': 0.0199},
                                            'top100': {'k': 100,
                                                       'error_share': 0.0375},
                                            'top1pct': {'k': 84,
                                                        'error_share': 0.032},
                                            'top5pct': {'k': 422,
                                                        'error_share': 0.1343},
                                            'top10pct': {'k': 844,
                                                         'error_share': 0.2393}}},
 'misses': [{'period': 'test 2022-2026',
             'p_winner': 0.044,
             'tourney_start': '2026-05-25',
             'tourney': 'Roland Garros',
             'surface': 'Clay',
             'level': 'G',
             'round': 'R64',
             'winner': 'Juan Manuel Cerundolo',
             'loser': 'Jannik Sinner',
             'score': '3-6 2-6 7-5 6-1 6-1'},
            {'period': 'test 2022-2026',
             'p_winner': 0.052,
             'tourney_start': '2024-03-04',
             'tourney': 'Indian Wells Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R32',
             'winner': 'Luca Nardi',
             'loser': 'Novak Djokovic',
             'score': '6-4 3-6 6-3'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0814,
             'tourney_start': '2025-10-01',
             'tourney': 'Shanghai Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R32',
             'winner': 'Tallon Griekspoor',
             'loser': 'Jannik Sinner',
             'score': '6-7(3) 7-5 3-2 RET'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0869,
             'tourney_start': '2026-02-23',
             'tourney': 'Acapulco',
             'surface': 'Hard',
             'level': 'A',
             'round': 'R32',
             'winner': 'Patrick Kypson',
             'loser': 'Alex De Minaur',
             'score': '6-1 6-7(4) 7-6(4)'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0871,
             'tourney_start': '2023-10-16',
             'tourney': 'Tokyo',
             'surface': 'Hard',
             'level': 'A',
             'round': 'R16',
             'winner': 'Shintaro Mochizuki',
             'loser': 'Taylor Fritz',
             'score': '0-6 6-4 7-6(2)'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0914,
             'tourney_start': '2025-02-17',
             'tourney': 'Rio de Janeiro',
             'surface': 'Clay',
             'level': 'A',
             'round': 'QF',
             'winner': 'Francisco Comesana',
             'loser': 'Alexander Zverev',
             'score': '4-6 6-3 6-4'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0914,
             'tourney_start': '2022-02-21',
             'tourney': 'Dubai',
             'surface': 'Hard',
             'level': 'A',
             'round': 'QF',
             'winner': 'Jiri Vesely',
             'loser': 'Novak Djokovic',
             'score': '6-4 7-6(4)'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0979,
             'tourney_start': '2024-08-26',
             'tourney': 'Us Open',
             'surface': 'Hard',
             'level': 'G',
             'round': 'R64',
             'winner': 'Botic Van De Zandschulp',
             'loser': 'Carlos Alcaraz',
             'score': '6-1 7-5 6-4'},
            {'period': 'test 2022-2026',
             'p_winner': 0.0992,
             'tourney_start': '2025-10-27',
             'tourney': 'Paris Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R32',
             'winner': 'Cameron Norrie',
             'loser': 'Carlos Alcaraz',
             'score': '4-6 6-3 6-4'},
            {'period': 'test 2022-2026',
             'p_winner': 0.1026,
             'tourney_start': '2023-05-29',
             'tourney': 'Roland Garros',
             'surface': 'Clay',
             'level': 'G',
             'round': 'R128',
             'winner': 'Thiago Seyboth Wild',
             'loser': 'Daniil Medvedev',
             'score': '7-6(5) 6-7(6) 2-6 6-3 6-4'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.0598,
             'tourney_start': '2018-03-19',
             'tourney': 'Miami Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R64',
             'winner': 'Thanasi Kokkinakis',
             'loser': 'Roger Federer',
             'score': '3-6 6-3 7-6(4)'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.0845,
             'tourney_start': '2021-03-08',
             'tourney': 'Doha',
             'surface': 'Hard',
             'level': 'A',
             'round': 'QF',
             'winner': 'Nikoloz Basilashvili',
             'loser': 'Roger Federer',
             'score': '3-6 6-1 7-5'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.0865,
             'tourney_start': '2020-10-26',
             'tourney': 'Vienna',
             'surface': 'Hard',
             'level': 'A',
             'round': 'QF',
             'winner': 'Lorenzo Sonego',
             'loser': 'Novak Djokovic',
             'score': '6-2 6-1'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.0883,
             'tourney_start': '2021-03-01',
             'tourney': 'Rotterdam',
             'surface': 'Hard',
             'level': 'A',
             'round': 'R32',
             'winner': 'Dusan Lajovic',
             'loser': 'Daniil Medvedev',
             'score': '7-6(4) 6-4'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.0924,
             'tourney_start': '2018-03-05',
             'tourney': 'Indian Wells Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R64',
             'winner': 'Taro Daniel',
             'loser': 'Novak Djokovic',
             'score': '7-6(3) 4-6 6-1'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.1074,
             'tourney_start': '2019-04-15',
             'tourney': 'Monte Carlo Masters',
             'surface': 'Clay',
             'level': 'M',
             'round': 'SF',
             'winner': 'Fabio Fognini',
             'loser': 'Rafael Nadal',
             'score': '6-4 6-2'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.1123,
             'tourney_start': '2019-08-12',
             'tourney': 'Cincinnati Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R16',
             'winner': 'Andrey Rublev',
             'loser': 'Roger Federer',
             'score': '6-3 6-4'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.1127,
             'tourney_start': '2019-03-04',
             'tourney': 'Indian Wells Masters',
             'surface': 'Hard',
             'level': 'M',
             'round': 'R32',
             'winner': 'Philipp Kohlschreiber',
             'loser': 'Novak Djokovic',
             'score': '6-4 6-4'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.1295,
             'tourney_start': '2019-08-26',
             'tourney': 'US Open',
             'surface': 'Hard',
             'level': 'G',
             'round': 'QF',
             'winner': 'Grigor Dimitrov',
             'loser': 'Roger Federer',
             'score': '3-6 6-4 3-6 6-4 6-2'},
            {'period': 'validación 2018-2021',
             'p_winner': 0.13,
             'tourney_start': '2020-09-14',
             'tourney': 'Rome Masters',
             'surface': 'Clay',
             'level': 'M',
             'round': 'QF',
             'winner': 'Diego Schwartzman',
             'loser': 'Rafael Nadal',
             'score': '6-2 7-5'}]}


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _collect_entries(rows):
    """Replay idéntico a ensemble_breakdown + metadatos.

    Cada entrada trae la p del ganador (gran ensamble, antes
    de actualizar) y fecha de inicio, torneo, superficie,
    nivel, ronda, nombres y marcador de la fuente. Misma
    muestra común: ambos con 10+ partidos previos y ambos
    rankings presentes.
    """
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = {"val": [], "test": []}
    missing_rank = {"val": 0, "test": 0}
    missing_serve = 0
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
        p_w_serve = serve_point_prob(serve.get(wn, 0.0),
                                     ret.get(ln, 0.0))
        p_l_serve = serve_point_prob(serve.get(ln, 0.0),
                                     ret.get(wn, 0.0))
        p_point = 0.5 * (p_w_serve + (1.0 - p_l_serve))
        p_sr = match_prob(p_point, BETA_SR)
        period = "val" if "20180101" <= r["tourney_date"] \
            < "20220101" else \
            "test" if r["tourney_date"] >= "20220101" else None
        if period and played[wn] >= 10 and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
            except (TypeError, ValueError):
                missing_rank[period] += 1
            else:
                data[period].append({
                    "p": grand_prob(
                        p_elo, rank_prob(wr, lr, BETA_RANK),
                        p_sr, GRAND_WEIGHTS),
                    "tourney_date": r["tourney_date"],
                    "tourney": r["tourney_name"],
                    "surface": r["surface"],
                    "level": r["tourney_level"],
                    "round": r["round"],
                    "winner": r["winner_name"],
                    "loser": r["loser_name"],
                    "score": r["score"],
                })
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p_elo)
        elo[ln] = el - K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p_elo)
        played[wn] += 1
        played[ln] += 1
        updated = False
        for pid, opp, pre, expected in (
                (wn, ln, "w", p_w_serve), (ln, wn, "l", p_l_serve)):
            sv = _num(r.get(pre + "_svpt"))
            w1 = _num(r.get(pre + "_1stWon"))
            w2 = _num(r.get(pre + "_2ndWon"))
            if sv and w1 is not None and w2 is not None:
                err = (w1 + w2) / sv - expected
                serve[pid] = serve.get(pid, 0.0) + K_SR * err
                ret[opp] = ret.get(opp, 0.0) - K_SR * err
                updated = True
        if not updated:
            missing_serve += 1
    return data, missing_rank, missing_serve


def _brier_sum(entries):
    return sum((e["p"] - 1.0) ** 2 for e in entries)


def bin_rows(entries, period_label):
    """Calibración por fuerza del favorito; shares suman 1."""
    total_n = len(entries)
    total_err = _brier_sum(entries)
    out = []
    for lo, hi, label in BINS:
        g = [e for e in entries
             if lo <= max(e["p"], 1.0 - e["p"]) < hi]
        if not g:
            continue
        mean_pf = sum(max(e["p"], 1.0 - e["p"])
                      for e in g) / len(g)
        fav_win = sum(1 for e in g if e["p"] > 0.5) / len(g)
        out.append({
            "period": period_label, "bin": label,
            "lo": lo, "hi": min(hi, 1.0),
            "n": len(g), "share": round(len(g) / total_n, 4),
            "mean_p_fav": round(mean_pf, 4),
            "fav_win_rate": round(fav_win, 4),
            "gap": round(fav_win - mean_pf, 4),
            "brier": round(_brier_sum(g) / len(g), 5),
            "error_share": round(_brier_sum(g) / total_err, 4),
        })
    return out


def concentration(entries):
    """Fracción de la suma de Brier en los peores partidos."""
    total_err = _brier_sum(entries)
    worst = sorted(entries,
                   key=lambda e: (e["p"] - 1.0) ** 2,
                   reverse=True)
    out = {}
    for label, k in (("top10", 10), ("top50", 50),
                     ("top100", 100),
                     ("top1pct", round(len(entries) * 0.01)),
                     ("top5pct", round(len(entries) * 0.05)),
                     ("top10pct", round(len(entries) * 0.10))):
        out[label] = {"k": k, "error_share": round(
            _brier_sum(worst[:k]) / total_err, 4)}
    return out


def biggest_misses(entries, period_label, count=10):
    """Menor p asignada al ganador: la sorpresa mayor."""
    out = []
    for e in sorted(entries, key=lambda x: x["p"])[:count]:
        d = e["tourney_date"]
        out.append({
            "period": period_label,
            "p_winner": round(e["p"], 4),
            "tourney_start": f"{d[:4]}-{d[4:6]}-{d[6:]}",
            "tourney": e["tourney"], "surface": e["surface"],
            "level": e["level"], "round": e["round"],
            "winner": e["winner"], "loser": e["loser"],
            "score": e["score"],
        })
    return out


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect_entries(rows)
    out_rows, misses, totals, conc = [], [], {}, {}
    for period, label in (("test", PERIODS[0]),
                          ("val", PERIODS[1])):
        entries = data[period]
        bins = bin_rows(entries, label)
        out_rows.extend(bins)
        misses.extend(biggest_misses(entries, label))
        conc[label] = concentration(entries)
        totals[label] = {
            "n": len(entries),
            "brier_grand": round(
                _brier_sum(entries) / len(entries), 5),
            "accuracy": round(
                sum(1 for e in entries if e["p"] > 0.5)
                / len(entries), 4),
            "ece_bins": round(sum(
                r["share"] * abs(r["gap"]) for r in bins), 5),
        }
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "missing_rank": missing_rank,
            "missing_serve_stats": missing_serve,
            "totals": totals, "rows": out_rows,
            "concentration": conc, "misses": misses}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, vía "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(caché repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "weights": {"elo": 0.5, "rank": 0.05,
                    "serve_return": 0.45},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_rank": data["missing_rank"],
        "missing_serve_stats": data["missing_serve_stats"],
        "totals": data["totals"], "rows": data["rows"],
        "concentration": data["concentration"],
        "misses": data["misses"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Vista real por periodo (defecto: test 2022-2026)."""
    if not 0 <= index < len(PERIODS):
        raise ValueError("periodo fuera de la tabla")
    period = PERIODS[index]
    rows = [r for r in REAL["rows"] if r["period"] == period]
    misses = [m for m in REAL["misses"]
              if m["period"] == period]
    if not rows or not misses:
        raise ValueError("tabla real sin cargar")
    return {"index": index, "period": period, "rows": rows,
            "all_rows": REAL["rows"], "misses": misses,
            "concentration": REAL["concentration"][period],
            "totals": REAL["totals"][period],
            "weights": REAL["weights"],
            "worst_gap": max(rows, key=lambda r: abs(r["gap"])),
            "strong_bin": [r for r in rows
                           if r["bin"] == "80–90 %"][0],
            "coin_bin": rows[0],
            "biggest_miss": misses[0]}
