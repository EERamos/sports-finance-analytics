"""Error del ensamble por mes/temporada (ola 47), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. El mes es el
de tourney_date, que en la fuente es la fecha de INICIO
del torneo, declarado: un torneo que cruza de mes
atribuye todos sus partidos al mes de inicio, no al dia
real de cada partido. La "temporada" es el trimestre de
calendario de ese inicio (ene-mar, abr-jun, jul-sep,
oct-dic), declarado y grueso: mezcla superficies y
niveles dentro de cada tramo, asi que es diagnostico de
calendario, no una variable estacional validada ni
prueba causal del mes. Distinto de deriva por ano
(ola 34) e indoor proxy (ola 46): el mes no es
componente del ensamble. Muestra comun 2018-2026 con
ranking y >=10 partidos previos: 19.732.
Titular honesto: la brecha de abr-jun replica y es la mayor de
test, jul-sep se apaga. Temporadas (inicio del torneo):
abr-jun +2,35 pp validacion (n=2.076) y +1,77 pp test
(n=3.273, Brier 0,212078); ene-mar +0,19/+1,11 pp;
jul-sep +0,74/-0,20 pp; oct-dic colapsa de +3,42 a
+0,36 pp. Por mes, junio replica (+2,93/+3,13 pp) y
septiembre es negativo en ambos (-0,40/-3,12 pp);
diciembre es chico (n=78/99) y voltea (+5,82/-5,15 pp).
Regenerable: python3 -m crossover --export-month-season
docs/data/ensemble_month_season.json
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

MONTHS = ("ene", "feb", "mar", "abr", "may", "jun",
          "jul", "ago", "sep", "oct", "nov", "dic")
SEASONS = ("ene-mar", "abr-jun", "jul-sep", "oct-dic")
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-month-season (ver docstring).
REAL = {'bins': [{'brier': 0.216583,
           'fav_win_rate': 0.6447,
           'gap': 0.0019,
           'label': 'ene-mar',
           'mean_p_fav': 0.6428,
           'n': 2530,
           'period': 'validación 2018-2021'},
          {'brier': 0.211952,
           'fav_win_rate': 0.6594,
           'gap': 0.0235,
           'label': 'abr-jun',
           'mean_p_fav': 0.6359,
           'n': 2076,
           'period': 'validación 2018-2021'},
          {'brier': 0.215923,
           'fav_win_rate': 0.6454,
           'gap': 0.0074,
           'label': 'jul-sep',
           'mean_p_fav': 0.638,
           'n': 2552,
           'period': 'validación 2018-2021'},
          {'brier': 0.208514,
           'fav_win_rate': 0.676,
           'gap': 0.0342,
           'label': 'oct-dic',
           'mean_p_fav': 0.6418,
           'n': 1287,
           'period': 'validación 2018-2021'},
          {'brier': 0.212278,
           'fav_win_rate': 0.6584,
           'gap': 0.0111,
           'label': 'ene-mar',
           'mean_p_fav': 0.6473,
           'n': 3768,
           'period': 'test 2022-2026'},
          {'brier': 0.212078,
           'fav_win_rate': 0.6587,
           'gap': 0.0177,
           'label': 'abr-jun',
           'mean_p_fav': 0.641,
           'n': 3273,
           'period': 'test 2022-2026'},
          {'brier': 0.216437,
           'fav_win_rate': 0.6379,
           'gap': -0.002,
           'label': 'jul-sep',
           'mean_p_fav': 0.6399,
           'n': 2781,
           'period': 'test 2022-2026'},
          {'brier': 0.216932,
           'fav_win_rate': 0.6485,
           'gap': 0.0036,
           'label': 'oct-dic',
           'mean_p_fav': 0.6449,
           'n': 1465,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.216583,
               'fav_win_rate': 0.6447,
               'gap': 0.0019,
               'label': 'ene-mar',
               'mean_p_fav': 0.6428,
               'n': 2530,
               'period': 'validación 2018-2021'},
              {'brier': 0.211952,
               'fav_win_rate': 0.6594,
               'gap': 0.0235,
               'label': 'abr-jun',
               'mean_p_fav': 0.6359,
               'n': 2076,
               'period': 'validación 2018-2021'},
              {'brier': 0.215923,
               'fav_win_rate': 0.6454,
               'gap': 0.0074,
               'label': 'jul-sep',
               'mean_p_fav': 0.638,
               'n': 2552,
               'period': 'validación 2018-2021'},
              {'brier': 0.208514,
               'fav_win_rate': 0.676,
               'gap': 0.0342,
               'label': 'oct-dic',
               'mean_p_fav': 0.6418,
               'n': 1287,
               'period': 'validación 2018-2021'},
              {'brier': 0.212278,
               'fav_win_rate': 0.6584,
               'gap': 0.0111,
               'label': 'ene-mar',
               'mean_p_fav': 0.6473,
               'n': 3768,
               'period': 'test 2022-2026'},
              {'brier': 0.212078,
               'fav_win_rate': 0.6587,
               'gap': 0.0177,
               'label': 'abr-jun',
               'mean_p_fav': 0.641,
               'n': 3273,
               'period': 'test 2022-2026'},
              {'brier': 0.216437,
               'fav_win_rate': 0.6379,
               'gap': -0.002,
               'label': 'jul-sep',
               'mean_p_fav': 0.6399,
               'n': 2781,
               'period': 'test 2022-2026'},
              {'brier': 0.216932,
               'fav_win_rate': 0.6485,
               'gap': 0.0036,
               'label': 'oct-dic',
               'mean_p_fav': 0.6449,
               'n': 1465,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'mes y trimestre de calendario del inicio del '
          'torneo (tourney_date es fecha de inicio, no dia '
          'de cada partido)',
 'sample': 19732,
 'signed': [{'brier': 0.203012,
             'fav_win_rate': 0.6652,
             'gap': 0.0098,
             'label': 'ene',
             'mean_p_fav': 0.6554,
             'n': 687,
             'period': 'validación 2018-2021'},
            {'brier': 0.216241,
             'fav_win_rate': 0.651,
             'gap': 0.0186,
             'label': 'feb',
             'mean_p_fav': 0.6324,
             'n': 1195,
             'period': 'validación 2018-2021'},
            {'brier': 0.231602,
             'fav_win_rate': 0.6111,
             'gap': -0.0377,
             'label': 'mar',
             'mean_p_fav': 0.6488,
             'n': 648,
             'period': 'validación 2018-2021'},
            {'brier': 0.225151,
             'fav_win_rate': 0.6203,
             'gap': -0.0056,
             'label': 'abr',
             'mean_p_fav': 0.6259,
             'n': 698,
             'period': 'validación 2018-2021'},
            {'brier': 0.198271,
             'fav_win_rate': 0.6953,
             'gap': 0.0443,
             'label': 'may',
             'mean_p_fav': 0.651,
             'n': 827,
             'period': 'validación 2018-2021'},
            {'brier': 0.215766,
             'fav_win_rate': 0.6552,
             'gap': 0.0293,
             'label': 'jun',
             'mean_p_fav': 0.6259,
             'n': 551,
             'period': 'validación 2018-2021'},
            {'brier': 0.225067,
             'fav_win_rate': 0.6279,
             'gap': -0.0053,
             'label': 'jul',
             'mean_p_fav': 0.6332,
             'n': 919,
             'period': 'validación 2018-2021'},
            {'brier': 0.204631,
             'fav_win_rate': 0.6743,
             'gap': 0.0264,
             'label': 'ago',
             'mean_p_fav': 0.6479,
             'n': 998,
             'period': 'validación 2018-2021'},
            {'brier': 0.220435,
             'fav_win_rate': 0.6252,
             'gap': -0.004,
             'label': 'sep',
             'mean_p_fav': 0.6292,
             'n': 635,
             'period': 'validación 2018-2021'},
            {'brier': 0.210568,
             'fav_win_rate': 0.6712,
             'gap': 0.035,
             'label': 'oct',
             'mean_p_fav': 0.6362,
             'n': 882,
             'period': 'validación 2018-2021'},
            {'brier': 0.208258,
             'fav_win_rate': 0.6789,
             'gap': 0.0262,
             'label': 'nov',
             'mean_p_fav': 0.6527,
             'n': 327,
             'period': 'validación 2018-2021'},
            {'brier': 0.186348,
             'fav_win_rate': 0.7179,
             'gap': 0.0582,
             'label': 'dic',
             'mean_p_fav': 0.6597,
             'n': 78,
             'period': 'validación 2018-2021'},
            {'brier': 0.208346,
             'fav_win_rate': 0.6567,
             'gap': 0.0066,
             'label': 'ene',
             'mean_p_fav': 0.6501,
             'n': 1276,
             'period': 'test 2022-2026'},
            {'brier': 0.213182,
             'fav_win_rate': 0.6644,
             'gap': 0.0209,
             'label': 'feb',
             'mean_p_fav': 0.6435,
             'n': 1451,
             'period': 'test 2022-2026'},
            {'brier': 0.215837,
             'fav_win_rate': 0.6523,
             'gap': 0.003,
             'label': 'mar',
             'mean_p_fav': 0.6493,
             'n': 1041,
             'period': 'test 2022-2026'},
            {'brier': 0.217428,
             'fav_win_rate': 0.6418,
             'gap': 0.0057,
             'label': 'abr',
             'mean_p_fav': 0.6361,
             'n': 1195,
             'period': 'test 2022-2026'},
            {'brier': 0.205761,
             'fav_win_rate': 0.6715,
             'gap': 0.0203,
             'label': 'may',
             'mean_p_fav': 0.6512,
             'n': 1248,
             'period': 'test 2022-2026'},
            {'brier': 0.213873,
             'fav_win_rate': 0.6639,
             'gap': 0.0313,
             'label': 'jun',
             'mean_p_fav': 0.6326,
             'n': 830,
             'period': 'test 2022-2026'},
            {'brier': 0.214834,
             'fav_win_rate': 0.6462,
             'gap': 0.0147,
             'label': 'jul',
             'mean_p_fav': 0.6315,
             'n': 1074,
             'period': 'test 2022-2026'},
            {'brier': 0.211363,
             'fav_win_rate': 0.649,
             'gap': -0.0015,
             'label': 'ago',
             'mean_p_fav': 0.6505,
             'n': 1077,
             'period': 'test 2022-2026'},
            {'brier': 0.227845,
             'fav_win_rate': 0.6048,
             'gap': -0.0312,
             'label': 'sep',
             'mean_p_fav': 0.636,
             'n': 630,
             'period': 'test 2022-2026'},
            {'brier': 0.215653,
             'fav_win_rate': 0.6557,
             'gap': 0.0086,
             'label': 'oct',
             'mean_p_fav': 0.6471,
             'n': 1098,
             'period': 'test 2022-2026'},
            {'brier': 0.215459,
             'fav_win_rate': 0.6418,
             'gap': 0.0028,
             'label': 'nov',
             'mean_p_fav': 0.639,
             'n': 268,
             'period': 'test 2022-2026'},
            {'brier': 0.235108,
             'fav_win_rate': 0.5859,
             'gap': -0.0515,
             'label': 'dic',
             'mean_p_fav': 0.6374,
             'n': 99,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _season(month):
    """Trimestre de calendario del inicio (1-12 -> 0-3)."""
    if not 1 <= month <= 12:
        raise ValueError("mes fuera de rango")
    return SEASONS[(month - 1) // 3]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mes de
    inicio) de la muestra comun con ranking."""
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
                month = int(r["tourney_date"][4:6])
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, month))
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
    signed, bins = [], []
    for period, years in PERIODS:
        recs = [(p, mo) for year, p, mo in data
                if year in years]
        for i, label in enumerate(MONTHS, start=1):
            ps = [p for p, mo in recs if mo == i]
            if ps:
                signed.append(_cell(label, period, ps))
        for label in SEASONS:
            ps = [p for p, mo in recs
                  if _season(mo) == label]
            if ps:
                bins.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": bins, "headline": bins}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "mes y trimestre de calendario del inicio "
                 "del torneo (tourney_date es fecha de "
                 "inicio, no dia de cada partido)",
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
    """Temporada real (0 ene-mar, 1 abr-jun, 2 jul-sep,
    3 oct-dic)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(SEASONS):
        raise ValueError("temporada fuera de la tabla")
    label = SEASONS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["bins"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
