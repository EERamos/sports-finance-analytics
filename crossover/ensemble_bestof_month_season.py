"""Error del ensamble por formato x mes/temporada
(ola 58), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce best_of
(Bo3/Bo5, campo real) x temporada de calendario del
INICIO del torneo (tourney_date es fecha de inicio, no
dia de cada partido, declarado en la ola 47: un torneo
que cruza de mes atribuye todos sus partidos al mes de
inicio; trimestres ene-mar, abr-jun, jul-sep, oct-dic).
Muestra comun 19.732. Distinto de mes/temporada solo
(ola 47) y de formato x indoor proxy (ola 57): aqui se
pregunta si el calendario interactua con el formato, o
si la timidez Bo5 es la misma todo el ano.
Titular honesto: la timidez Bo5 es de todo el ano. Bo5
test: ene-mar +6,22 pp (n=553), abr-jun +6,03 pp
(n=775, Brier 0,186051), jul-sep +4,51 pp (n=670); solo
oct-dic Bo5 es chico y tardio (validacion n=0, test
n=44 NextGen, +1,43 pp). En validacion Bo5 abr-jun
llega a +9,30 pp (n=466). Bo3 en cambio ronda cero:
test +0,23/+0,45/-1,70/+0,32 pp por temporada, con
jul-sep negativo en ambos periodos (-1,03/-1,70 pp), y
el +3,42 pp de oct-dic de la ola 47 era todo Bo3 en
validacion (n=1.287) y colapsa a +0,32 pp en test.
Confusores: temporada gruesa que mezcla superficies y
niveles (abr-jun es arcilla y Roland Garros Bo5; jul-sep
mezcla Wimbledon Bo5 con dura Bo3), mes de inicio no dia
de partido, sin intervalos; diagnostico, no
recalibracion validada ni prueba causal del calendario.
Regenerable: python3 -m crossover
--export-bestof-month-season
docs/data/ensemble_bestof_month_season.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_month_season import SEASONS, _season
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"Bo{fmt} {season}" for fmt in (3, 5)
               for season in SEASONS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-month-season.
REAL = {'bins': [{'brier': 0.179585,
           'fav_win_rate': 0.719,
           'format': 5,
           'gap': 0.0393,
           'label': 'Bo5 ene-mar',
           'mean_p_fav': 0.6797,
           'n': 459,
           'period': 'validación 2018-2021',
           'season': 'ene-mar'},
          {'brier': 0.175618,
           'fav_win_rate': 0.7575,
           'format': 5,
           'gap': 0.093,
           'label': 'Bo5 abr-jun',
           'mean_p_fav': 0.6645,
           'n': 466,
           'period': 'validación 2018-2021',
           'season': 'abr-jun'},
          {'brier': 0.191037,
           'fav_win_rate': 0.712,
           'format': 5,
           'gap': 0.0456,
           'label': 'Bo5 jul-sep',
           'mean_p_fav': 0.6664,
           'n': 809,
           'period': 'validación 2018-2021',
           'season': 'jul-sep'},
          {'brier': 0.178289,
           'fav_win_rate': 0.7396,
           'format': 5,
           'gap': 0.0622,
           'label': 'Bo5 ene-mar',
           'mean_p_fav': 0.6774,
           'n': 553,
           'period': 'test 2022-2026',
           'season': 'ene-mar'},
          {'brier': 0.186051,
           'fav_win_rate': 0.7213,
           'format': 5,
           'gap': 0.0603,
           'label': 'Bo5 abr-jun',
           'mean_p_fav': 0.661,
           'n': 775,
           'period': 'test 2022-2026',
           'season': 'abr-jun'},
          {'brier': 0.183925,
           'fav_win_rate': 0.7134,
           'format': 5,
           'gap': 0.0451,
           'label': 'Bo5 jul-sep',
           'mean_p_fav': 0.6683,
           'n': 670,
           'period': 'test 2022-2026',
           'season': 'jul-sep'},
          {'brier': 0.227271,
           'fav_win_rate': 0.6364,
           'format': 5,
           'gap': 0.0143,
           'label': 'Bo5 oct-dic',
           'mean_p_fav': 0.6221,
           'n': 44,
           'period': 'test 2022-2026',
           'season': 'oct-dic'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.218124,
               'fav_win_rate': 0.6445,
               'format': 3,
               'gap': 0.0023,
               'label': 'Bo3 ene-mar',
               'mean_p_fav': 0.6422,
               'n': 3215,
               'period': 'test 2022-2026',
               'season': 'ene-mar'},
              {'brier': 0.220153,
               'fav_win_rate': 0.6393,
               'format': 3,
               'gap': 0.0045,
               'label': 'Bo3 abr-jun',
               'mean_p_fav': 0.6348,
               'n': 2498,
               'period': 'test 2022-2026',
               'season': 'abr-jun'},
              {'brier': 0.226756,
               'fav_win_rate': 0.6139,
               'format': 3,
               'gap': -0.017,
               'label': 'Bo3 jul-sep',
               'mean_p_fav': 0.6309,
               'n': 2111,
               'period': 'test 2022-2026',
               'season': 'jul-sep'},
              {'brier': 0.216612,
               'fav_win_rate': 0.6488,
               'format': 3,
               'gap': 0.0032,
               'label': 'Bo3 oct-dic',
               'mean_p_fav': 0.6456,
               'n': 1421,
               'period': 'test 2022-2026',
               'season': 'oct-dic'},
              {'brier': 0.178289,
               'fav_win_rate': 0.7396,
               'format': 5,
               'gap': 0.0622,
               'label': 'Bo5 ene-mar',
               'mean_p_fav': 0.6774,
               'n': 553,
               'period': 'test 2022-2026',
               'season': 'ene-mar'},
              {'brier': 0.186051,
               'fav_win_rate': 0.7213,
               'format': 5,
               'gap': 0.0603,
               'label': 'Bo5 abr-jun',
               'mean_p_fav': 0.661,
               'n': 775,
               'period': 'test 2022-2026',
               'season': 'abr-jun'},
              {'brier': 0.183925,
               'fav_win_rate': 0.7134,
               'format': 5,
               'gap': 0.0451,
               'label': 'Bo5 jul-sep',
               'mean_p_fav': 0.6683,
               'n': 670,
               'period': 'test 2022-2026',
               'season': 'jul-sep'},
              {'brier': 0.227271,
               'fav_win_rate': 0.6364,
               'format': 5,
               'gap': 0.0143,
               'label': 'Bo5 oct-dic',
               'mean_p_fav': 0.6221,
               'n': 44,
               'period': 'test 2022-2026',
               'season': 'oct-dic'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of real; temporada = trimestre de '
          'calendario del inicio del torneo (tourney_date '
          'es fecha de inicio, no dia de cada partido)',
 'sample': 19732,
 'signed': [{'brier': 0.224783,
             'fav_win_rate': 0.6282,
             'format': 3,
             'gap': -0.0065,
             'label': 'Bo3 ene-mar',
             'mean_p_fav': 0.6347,
             'n': 2071,
             'period': 'validación 2018-2021',
             'season': 'ene-mar'},
            {'brier': 0.222469,
             'fav_win_rate': 0.6311,
             'format': 3,
             'gap': 0.0035,
             'label': 'Bo3 abr-jun',
             'mean_p_fav': 0.6276,
             'n': 1610,
             'period': 'validación 2018-2021',
             'season': 'abr-jun'},
            {'brier': 0.227473,
             'fav_win_rate': 0.6145,
             'format': 3,
             'gap': -0.0103,
             'label': 'Bo3 jul-sep',
             'mean_p_fav': 0.6248,
             'n': 1743,
             'period': 'validación 2018-2021',
             'season': 'jul-sep'},
            {'brier': 0.208514,
             'fav_win_rate': 0.676,
             'format': 3,
             'gap': 0.0342,
             'label': 'Bo3 oct-dic',
             'mean_p_fav': 0.6418,
             'n': 1287,
             'period': 'validación 2018-2021',
             'season': 'oct-dic'},
            {'brier': 0.179585,
             'fav_win_rate': 0.719,
             'format': 5,
             'gap': 0.0393,
             'label': 'Bo5 ene-mar',
             'mean_p_fav': 0.6797,
             'n': 459,
             'period': 'validación 2018-2021',
             'season': 'ene-mar'},
            {'brier': 0.175618,
             'fav_win_rate': 0.7575,
             'format': 5,
             'gap': 0.093,
             'label': 'Bo5 abr-jun',
             'mean_p_fav': 0.6645,
             'n': 466,
             'period': 'validación 2018-2021',
             'season': 'abr-jun'},
            {'brier': 0.191037,
             'fav_win_rate': 0.712,
             'format': 5,
             'gap': 0.0456,
             'label': 'Bo5 jul-sep',
             'mean_p_fav': 0.6664,
             'n': 809,
             'period': 'validación 2018-2021',
             'season': 'jul-sep'},
            {'brier': 0.218124,
             'fav_win_rate': 0.6445,
             'format': 3,
             'gap': 0.0023,
             'label': 'Bo3 ene-mar',
             'mean_p_fav': 0.6422,
             'n': 3215,
             'period': 'test 2022-2026',
             'season': 'ene-mar'},
            {'brier': 0.220153,
             'fav_win_rate': 0.6393,
             'format': 3,
             'gap': 0.0045,
             'label': 'Bo3 abr-jun',
             'mean_p_fav': 0.6348,
             'n': 2498,
             'period': 'test 2022-2026',
             'season': 'abr-jun'},
            {'brier': 0.226756,
             'fav_win_rate': 0.6139,
             'format': 3,
             'gap': -0.017,
             'label': 'Bo3 jul-sep',
             'mean_p_fav': 0.6309,
             'n': 2111,
             'period': 'test 2022-2026',
             'season': 'jul-sep'},
            {'brier': 0.216612,
             'fav_win_rate': 0.6488,
             'format': 3,
             'gap': 0.0032,
             'label': 'Bo3 oct-dic',
             'mean_p_fav': 0.6456,
             'n': 1421,
             'period': 'test 2022-2026',
             'season': 'oct-dic'},
            {'brier': 0.178289,
             'fav_win_rate': 0.7396,
             'format': 5,
             'gap': 0.0622,
             'label': 'Bo5 ene-mar',
             'mean_p_fav': 0.6774,
             'n': 553,
             'period': 'test 2022-2026',
             'season': 'ene-mar'},
            {'brier': 0.186051,
             'fav_win_rate': 0.7213,
             'format': 5,
             'gap': 0.0603,
             'label': 'Bo5 abr-jun',
             'mean_p_fav': 0.661,
             'n': 775,
             'period': 'test 2022-2026',
             'season': 'abr-jun'},
            {'brier': 0.183925,
             'fav_win_rate': 0.7134,
             'format': 5,
             'gap': 0.0451,
             'label': 'Bo5 jul-sep',
             'mean_p_fav': 0.6683,
             'n': 670,
             'period': 'test 2022-2026',
             'season': 'jul-sep'},
            {'brier': 0.227271,
             'fav_win_rate': 0.6364,
             'format': 5,
             'gap': 0.0143,
             'label': 'Bo5 oct-dic',
             'mean_p_fav': 0.6221,
             'n': 44,
             'period': 'test 2022-2026',
             'season': 'oct-dic'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    mes de inicio) de la muestra comun."""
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
                try:
                    month = int(r["tourney_date"][4:6])
                except (TypeError, ValueError):
                    continue
                data.append((year, p, best_of, month))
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



def _cell(label, fmt, season, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "season": season, "period": period,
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
        recs = [(p, bo, mo) for year, p, bo, mo in data
                if year in years]
        for fmt in (3, 5):
            for season in SEASONS:
                ps = [p for p, bo, mo in recs
                      if bo == fmt
                      and _season(mo) == season]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {season}", fmt, season,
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
        "proxy": "best_of real; temporada = trimestre de "
                 "calendario del inicio del torneo "
                 "(tourney_date es fecha de inicio, no "
                 "dia de cada partido)",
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


def analyze(index=0):
    """Celda real (0-3 Bo3 ene-mar..oct-dic, 4-7 Bo5)."""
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
