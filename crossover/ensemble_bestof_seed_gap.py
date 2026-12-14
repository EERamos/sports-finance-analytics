"""Error del ensamble por formato x brecha de siembra
(ola 56), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce completo
best_of (Bo3/Bo5) x categoria de siembra del favorito
(favorito sembrado contra rival sin semilla; ambos
sembrados con favorito mejor semilla; ninguno sembrado;
favorito sin semilla contra rival sembrado; ambos
sembrados con favorito peor semilla), campos reales
best_of y winner_seed/loser_seed (vacio = sin semilla),
sin proxy; muestra comun 19.732. Distinto de brecha de
siembra sola (ola 41) y de formato x ranking (ola 55):
aqui se pregunta si la siembra que confirma al favorito
interactua con el formato. Titular honesto: la timidez
Bo5 vive donde la siembra confirma. Favorito sembrado
contra rival sin semilla: Bo5 validacion +6,56 pp
(n=885) y test +7,51 pp (n=1.033, Brier 0,153934),
mientras Bo3 da -0,73/+0,13 pp. Ambos sembrados con
favorito mejor semilla: Bo5 +8,18/+8,12 pp contra Bo3
+1,57/+0,23 pp. Ninguno sembrado tambien desplaza
(Bo5 +4,34/+2,17 contra Bo3 +0,87/+0,28). Donde la
siembra contradice, las celdas Bo5 son chicas y no
replican: favorito sin semilla contra rival sembrado
Bo5 +2,95 pp validacion (n=61) y +0,68 pp test (n=80),
con Bo3 test -4,48 pp; ambos sembrados con favorito
peor semilla Bo5 -6,60 pp (n=28) y -2,23 pp (n=48).
Lectura: subir el peso de la siembra sin tocar formato
ayudaria Bo5 confirmado y danaria Bo3. Confusores: Bo5
casi todo Grand Slam, siembra resume ranking y tamano
del cuadro, celdas Bo5 contradictorias chicas, sin
intervalos; diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-seed-gap
docs/data/ensemble_bestof_seed_gap.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_seed_gap import CATEGORIES, _category, _seed
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"Bo{fmt} {c}" for fmt in (3, 5)
               for c in CATEGORIES)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-seed-gap.
REAL = {'bins': [{'brier': 0.157059,
           'fav_win_rate': 0.7853,
           'format': 5,
           'gap': 0.0656,
           'label': 'Bo5 favorito sembrado, rival sin '
                    'semilla',
           'mean_p_fav': 0.7197,
           'n': 885,
           'period': 'validación 2018-2021',
           'seed_category': 'favorito sembrado, rival sin '
                            'semilla'},
          {'brier': 0.168188,
           'fav_win_rate': 0.7672,
           'format': 5,
           'gap': 0.0818,
           'label': 'Bo5 ambos sembrados, favorito mejor '
                    'semilla',
           'mean_p_fav': 0.6854,
           'n': 189,
           'period': 'validación 2018-2021',
           'seed_category': 'ambos sembrados, favorito '
                            'mejor semilla'},
          {'brier': 0.221016,
           'fav_win_rate': 0.6462,
           'format': 5,
           'gap': 0.0434,
           'label': 'Bo5 ninguno sembrado',
           'mean_p_fav': 0.6028,
           'n': 571,
           'period': 'validación 2018-2021',
           'seed_category': 'ninguno sembrado'},
          {'brier': 0.241447,
           'fav_win_rate': 0.5902,
           'format': 5,
           'gap': 0.0295,
           'label': 'Bo5 favorito sin semilla, rival '
                    'sembrado',
           'mean_p_fav': 0.5607,
           'n': 61,
           'period': 'validación 2018-2021',
           'seed_category': 'favorito sin semilla, rival '
                            'sembrado'},
          {'brier': 0.25368,
           'fav_win_rate': 0.5,
           'format': 5,
           'gap': -0.066,
           'label': 'Bo5 ambos sembrados, favorito peor '
                    'semilla',
           'mean_p_fav': 0.566,
           'n': 28,
           'period': 'validación 2018-2021',
           'seed_category': 'ambos sembrados, favorito '
                            'peor semilla'},
          {'brier': 0.153934,
           'fav_win_rate': 0.7996,
           'format': 5,
           'gap': 0.0751,
           'label': 'Bo5 favorito sembrado, rival sin '
                    'semilla',
           'mean_p_fav': 0.7245,
           'n': 1033,
           'period': 'test 2022-2026',
           'seed_category': 'favorito sembrado, rival sin '
                            'semilla'},
          {'brier': 0.171222,
           'fav_win_rate': 0.7519,
           'format': 5,
           'gap': 0.0812,
           'label': 'Bo5 ambos sembrados, favorito mejor '
                    'semilla',
           'mean_p_fav': 0.6707,
           'n': 266,
           'period': 'test 2022-2026',
           'seed_category': 'ambos sembrados, favorito '
                            'mejor semilla'},
          {'brier': 0.229956,
           'fav_win_rate': 0.613,
           'format': 5,
           'gap': 0.0217,
           'label': 'Bo5 ninguno sembrado',
           'mean_p_fav': 0.5913,
           'n': 615,
           'period': 'test 2022-2026',
           'seed_category': 'ninguno sembrado'},
          {'brier': 0.236668,
           'fav_win_rate': 0.5625,
           'format': 5,
           'gap': 0.0068,
           'label': 'Bo5 favorito sin semilla, rival '
                    'sembrado',
           'mean_p_fav': 0.5557,
           'n': 80,
           'period': 'test 2022-2026',
           'seed_category': 'favorito sin semilla, rival '
                            'sembrado'},
          {'brier': 0.231198,
           'fav_win_rate': 0.5417,
           'format': 5,
           'gap': -0.0223,
           'label': 'Bo5 ambos sembrados, favorito peor '
                    'semilla',
           'mean_p_fav': 0.564,
           'n': 48,
           'period': 'test 2022-2026',
           'seed_category': 'ambos sembrados, favorito '
                            'peor semilla'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.205028,
               'fav_win_rate': 0.6824,
               'format': 3,
               'gap': 0.0013,
               'label': 'Bo3 favorito sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.6811,
               'n': 3995,
               'period': 'test 2022-2026',
               'seed_category': 'favorito sembrado, rival '
                                'sin semilla'},
              {'brier': 0.212653,
               'fav_win_rate': 0.6598,
               'format': 3,
               'gap': 0.0023,
               'label': 'Bo3 ambos sembrados, favorito '
                        'mejor semilla',
               'mean_p_fav': 0.6575,
               'n': 876,
               'period': 'test 2022-2026',
               'seed_category': 'ambos sembrados, favorito '
                                'mejor semilla'},
              {'brier': 0.234401,
               'fav_win_rate': 0.6032,
               'format': 3,
               'gap': 0.0028,
               'label': 'Bo3 ninguno sembrado',
               'mean_p_fav': 0.6004,
               'n': 3677,
               'period': 'test 2022-2026',
               'seed_category': 'ninguno sembrado'},
              {'brier': 0.247296,
               'fav_win_rate': 0.519,
               'format': 3,
               'gap': -0.0448,
               'label': 'Bo3 favorito sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.5638,
               'n': 501,
               'period': 'test 2022-2026',
               'seed_category': 'favorito sin semilla, '
                                'rival sembrado'},
              {'brier': 0.237451,
               'fav_win_rate': 0.5357,
               'format': 3,
               'gap': -0.0364,
               'label': 'Bo3 ambos sembrados, favorito '
                        'peor semilla',
               'mean_p_fav': 0.5721,
               'n': 196,
               'period': 'test 2022-2026',
               'seed_category': 'ambos sembrados, favorito '
                                'peor semilla'},
              {'brier': 0.153934,
               'fav_win_rate': 0.7996,
               'format': 5,
               'gap': 0.0751,
               'label': 'Bo5 favorito sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.7245,
               'n': 1033,
               'period': 'test 2022-2026',
               'seed_category': 'favorito sembrado, rival '
                                'sin semilla'},
              {'brier': 0.171222,
               'fav_win_rate': 0.7519,
               'format': 5,
               'gap': 0.0812,
               'label': 'Bo5 ambos sembrados, favorito '
                        'mejor semilla',
               'mean_p_fav': 0.6707,
               'n': 266,
               'period': 'test 2022-2026',
               'seed_category': 'ambos sembrados, favorito '
                                'mejor semilla'},
              {'brier': 0.229956,
               'fav_win_rate': 0.613,
               'format': 5,
               'gap': 0.0217,
               'label': 'Bo5 ninguno sembrado',
               'mean_p_fav': 0.5913,
               'n': 615,
               'period': 'test 2022-2026',
               'seed_category': 'ninguno sembrado'},
              {'brier': 0.236668,
               'fav_win_rate': 0.5625,
               'format': 5,
               'gap': 0.0068,
               'label': 'Bo5 favorito sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.5557,
               'n': 80,
               'period': 'test 2022-2026',
               'seed_category': 'favorito sin semilla, '
                                'rival sembrado'},
              {'brier': 0.231198,
               'fav_win_rate': 0.5417,
               'format': 5,
               'gap': -0.0223,
               'label': 'Bo5 ambos sembrados, favorito '
                        'peor semilla',
               'mean_p_fav': 0.564,
               'n': 48,
               'period': 'test 2022-2026',
               'seed_category': 'ambos sembrados, favorito '
                                'peor semilla'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y winner_seed/loser_seed reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.209258,
             'fav_win_rate': 0.6646,
             'format': 3,
             'gap': -0.0073,
             'label': 'Bo3 favorito sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6719,
             'n': 2880,
             'period': 'validación 2018-2021',
             'seed_category': 'favorito sembrado, rival '
                              'sin semilla'},
            {'brier': 0.217553,
             'fav_win_rate': 0.6754,
             'format': 3,
             'gap': 0.0157,
             'label': 'Bo3 ambos sembrados, favorito mejor '
                      'semilla',
             'mean_p_fav': 0.6597,
             'n': 536,
             'period': 'validación 2018-2021',
             'seed_category': 'ambos sembrados, favorito '
                              'mejor semilla'},
            {'brier': 0.231603,
             'fav_win_rate': 0.6081,
             'format': 3,
             'gap': 0.0087,
             'label': 'Bo3 ninguno sembrado',
             'mean_p_fav': 0.5994,
             'n': 2738,
             'period': 'validación 2018-2021',
             'seed_category': 'ninguno sembrado'},
            {'brier': 0.244895,
             'fav_win_rate': 0.5625,
             'format': 3,
             'gap': 0.0059,
             'label': 'Bo3 favorito sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5566,
             'n': 432,
             'period': 'validación 2018-2021',
             'seed_category': 'favorito sin semilla, rival '
                              'sembrado'},
            {'brier': 0.234778,
             'fav_win_rate': 0.592,
             'format': 3,
             'gap': 0.0342,
             'label': 'Bo3 ambos sembrados, favorito peor '
                      'semilla',
             'mean_p_fav': 0.5578,
             'n': 125,
             'period': 'validación 2018-2021',
             'seed_category': 'ambos sembrados, favorito '
                              'peor semilla'},
            {'brier': 0.157059,
             'fav_win_rate': 0.7853,
             'format': 5,
             'gap': 0.0656,
             'label': 'Bo5 favorito sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.7197,
             'n': 885,
             'period': 'validación 2018-2021',
             'seed_category': 'favorito sembrado, rival '
                              'sin semilla'},
            {'brier': 0.168188,
             'fav_win_rate': 0.7672,
             'format': 5,
             'gap': 0.0818,
             'label': 'Bo5 ambos sembrados, favorito mejor '
                      'semilla',
             'mean_p_fav': 0.6854,
             'n': 189,
             'period': 'validación 2018-2021',
             'seed_category': 'ambos sembrados, favorito '
                              'mejor semilla'},
            {'brier': 0.221016,
             'fav_win_rate': 0.6462,
             'format': 5,
             'gap': 0.0434,
             'label': 'Bo5 ninguno sembrado',
             'mean_p_fav': 0.6028,
             'n': 571,
             'period': 'validación 2018-2021',
             'seed_category': 'ninguno sembrado'},
            {'brier': 0.241447,
             'fav_win_rate': 0.5902,
             'format': 5,
             'gap': 0.0295,
             'label': 'Bo5 favorito sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5607,
             'n': 61,
             'period': 'validación 2018-2021',
             'seed_category': 'favorito sin semilla, rival '
                              'sembrado'},
            {'brier': 0.25368,
             'fav_win_rate': 0.5,
             'format': 5,
             'gap': -0.066,
             'label': 'Bo5 ambos sembrados, favorito peor '
                      'semilla',
             'mean_p_fav': 0.566,
             'n': 28,
             'period': 'validación 2018-2021',
             'seed_category': 'ambos sembrados, favorito '
                              'peor semilla'},
            {'brier': 0.205028,
             'fav_win_rate': 0.6824,
             'format': 3,
             'gap': 0.0013,
             'label': 'Bo3 favorito sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6811,
             'n': 3995,
             'period': 'test 2022-2026',
             'seed_category': 'favorito sembrado, rival '
                              'sin semilla'},
            {'brier': 0.212653,
             'fav_win_rate': 0.6598,
             'format': 3,
             'gap': 0.0023,
             'label': 'Bo3 ambos sembrados, favorito mejor '
                      'semilla',
             'mean_p_fav': 0.6575,
             'n': 876,
             'period': 'test 2022-2026',
             'seed_category': 'ambos sembrados, favorito '
                              'mejor semilla'},
            {'brier': 0.234401,
             'fav_win_rate': 0.6032,
             'format': 3,
             'gap': 0.0028,
             'label': 'Bo3 ninguno sembrado',
             'mean_p_fav': 0.6004,
             'n': 3677,
             'period': 'test 2022-2026',
             'seed_category': 'ninguno sembrado'},
            {'brier': 0.247296,
             'fav_win_rate': 0.519,
             'format': 3,
             'gap': -0.0448,
             'label': 'Bo3 favorito sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5638,
             'n': 501,
             'period': 'test 2022-2026',
             'seed_category': 'favorito sin semilla, rival '
                              'sembrado'},
            {'brier': 0.237451,
             'fav_win_rate': 0.5357,
             'format': 3,
             'gap': -0.0364,
             'label': 'Bo3 ambos sembrados, favorito peor '
                      'semilla',
             'mean_p_fav': 0.5721,
             'n': 196,
             'period': 'test 2022-2026',
             'seed_category': 'ambos sembrados, favorito '
                              'peor semilla'},
            {'brier': 0.153934,
             'fav_win_rate': 0.7996,
             'format': 5,
             'gap': 0.0751,
             'label': 'Bo5 favorito sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.7245,
             'n': 1033,
             'period': 'test 2022-2026',
             'seed_category': 'favorito sembrado, rival '
                              'sin semilla'},
            {'brier': 0.171222,
             'fav_win_rate': 0.7519,
             'format': 5,
             'gap': 0.0812,
             'label': 'Bo5 ambos sembrados, favorito mejor '
                      'semilla',
             'mean_p_fav': 0.6707,
             'n': 266,
             'period': 'test 2022-2026',
             'seed_category': 'ambos sembrados, favorito '
                              'mejor semilla'},
            {'brier': 0.229956,
             'fav_win_rate': 0.613,
             'format': 5,
             'gap': 0.0217,
             'label': 'Bo5 ninguno sembrado',
             'mean_p_fav': 0.5913,
             'n': 615,
             'period': 'test 2022-2026',
             'seed_category': 'ninguno sembrado'},
            {'brier': 0.236668,
             'fav_win_rate': 0.5625,
             'format': 5,
             'gap': 0.0068,
             'label': 'Bo5 favorito sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5557,
             'n': 80,
             'period': 'test 2022-2026',
             'seed_category': 'favorito sin semilla, rival '
                              'sembrado'},
            {'brier': 0.231198,
             'fav_win_rate': 0.5417,
             'format': 5,
             'gap': -0.0223,
             'label': 'Bo5 ambos sembrados, favorito peor '
                      'semilla',
             'mean_p_fav': 0.564,
             'n': 48,
             'period': 'test 2022-2026',
             'seed_category': 'ambos sembrados, favorito '
                              'peor semilla'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    semilla_g, semilla_p) de la muestra comun."""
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
                data.append((year, p, best_of,
                             _seed(r.get("winner_seed")),
                             _seed(r.get("loser_seed"))))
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


def _cell(label, fmt, category, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "seed_category": category, "period": period,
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
        for year, p, bo, ws, ls in data:
            if year in years:
                fs, ds = (ws, ls) if p >= 0.5 else (ls, ws)
                recs.append((p, bo, _category(fs, ds)))
        for fmt in (3, 5):
            for category in CATEGORIES:
                ps = [p for p, bo, c in recs
                      if bo == fmt and c == category]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {category}", fmt,
                        category, period, ps))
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
        "proxy": "best_of y winner_seed/loser_seed reales "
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


def analyze(index=5):
    """Celda real (0-4 Bo3, 5-9 Bo5, en orden de
    CATEGORIES de la ola 41)."""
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
