"""Error del ensamble por indoor/outdoor proxy (ola 46), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. La cache NO
trae campo indoor/outdoor: el proxy es el NOMBRE del
torneo (tourney_name), declarado e imperfecto. Lista
proxy-indoor cerrada en INDOOR_NAMES (Paris Masters,
Rotterdam, Vienna, Montpellier, Marseille, Basel,
Stockholm, Metz, Antwerp, Sofia, St. Petersburg,
Moscow, Tour Finals, NextGen Finals y otros torneos
conocidos bajo techo en la era de la cache); el resto
es "resto (proxy outdoor/no clasificado)": mezcla
outdoor real con indoor no listado (p. ej. Davis Cup),
asi que el contraste es proxy contra resto, no indoor
puro contra outdoor puro. Distinto de superficie
(ola 32: el proxy indoor es casi todo hard) y de tamano
del cuadro (ola 45): indoor NO es componente del
ensamble. Muestra comun 2018-2026 con ranking y >=10
partidos previos: 19.732.
Titular honesto: el favorito indoor proxy gana mas de
lo que el ensamble espera, en ambos periodos. Indoor
proxy: +2,64 pp validacion (n=1.500, Brier 0,214709) y
+1,68 pp test (n=1.531, Brier 0,212948); resto:
+1,10/+0,76 pp. Paris Masters solo: +3,28/+2,46 pp.
Diagnostico con proxy declarado, no una variable nueva
validada ni prueba causal del techo.
Regenerable: python3 -m crossover --export-indoor-proxy
docs/data/ensemble_indoor_proxy.json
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

# Proxy declarado por nombre; ver docstring. Cualquier
# nombre fuera de la lista cae en el resto, sin afirmar
# que sea outdoor.
INDOOR_NAMES = frozenset((
    "Paris Masters", "Rotterdam", "Vienna", "Montpellier",
    "Marseille", "Basel", "Stockholm", "Metz", "Antwerp",
    "Sofia", "St. Petersburg", "St Petersburg", "Moscow",
    "Tour Finals", "NextGen Finals", "Next Gen Finals",
    "Memphis", "Dallas", "New York", "Astana",
    "Nur-Sultan", "Almaty", "Zagreb", "Kuala Lumpur",
    "Valencia", "Cologne 1", "Cologne 2", "Singapore",
    "Florence", "Gijon", "Brussels", "Tel Aviv", "Seoul",
    "Laver Cup", "Belgrade 2"))
FINALS_NAMES = frozenset(("Tour Finals", "NextGen Finals",
                          "Next Gen Finals"))
CATEGORIES = ("Paris Masters", "finales indoor proxy",
              "otros indoor proxy",
              "resto (proxy outdoor/no clasificado)")
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-indoor-proxy (ver docstring).
REAL = {'bins': [{'brier': 0.214709,
           'fav_win_rate': 0.6613,
           'gap': 0.0264,
           'label': 'indoor proxy (nombre)',
           'mean_p_fav': 0.6349,
           'n': 1500,
           'period': 'validación 2018-2021'},
          {'brier': 0.213866,
           'fav_win_rate': 0.6515,
           'gap': 0.011,
           'label': 'resto (proxy outdoor/no clasificado)',
           'mean_p_fav': 0.6405,
           'n': 6945,
           'period': 'validación 2018-2021'},
          {'brier': 0.212948,
           'fav_win_rate': 0.6617,
           'gap': 0.0168,
           'label': 'indoor proxy (nombre)',
           'mean_p_fav': 0.6449,
           'n': 1531,
           'period': 'test 2022-2026'},
          {'brier': 0.21399,
           'fav_win_rate': 0.6507,
           'gap': 0.0076,
           'label': 'resto (proxy outdoor/no clasificado)',
           'mean_p_fav': 0.6431,
           'n': 9756,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.214709,
               'fav_win_rate': 0.6613,
               'gap': 0.0264,
               'label': 'indoor proxy (nombre)',
               'mean_p_fav': 0.6349,
               'n': 1500,
               'period': 'validación 2018-2021'},
              {'brier': 0.213866,
               'fav_win_rate': 0.6515,
               'gap': 0.011,
               'label': 'resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.6405,
               'n': 6945,
               'period': 'validación 2018-2021'},
              {'brier': 0.212948,
               'fav_win_rate': 0.6617,
               'gap': 0.0168,
               'label': 'indoor proxy (nombre)',
               'mean_p_fav': 0.6449,
               'n': 1531,
               'period': 'test 2022-2026'},
              {'brier': 0.21399,
               'fav_win_rate': 0.6507,
               'gap': 0.0076,
               'label': 'resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.6431,
               'n': 9756,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'indoor/outdoor por tourney_name, lista '
          'declarada INDOOR_NAMES; resto = proxy '
          'outdoor/no clasificado',
 'sample': 19732,
 'signed': [{'brier': 0.206505,
             'fav_win_rate': 0.6923,
             'gap': 0.0328,
             'label': 'Paris Masters',
             'mean_p_fav': 0.6595,
             'n': 195,
             'period': 'validación 2018-2021'},
            {'brier': 0.214229,
             'fav_win_rate': 0.6837,
             'gap': 0.0413,
             'label': 'finales indoor proxy',
             'mean_p_fav': 0.6424,
             'n': 98,
             'period': 'validación 2018-2021'},
            {'brier': 0.216073,
             'fav_win_rate': 0.6545,
             'gap': 0.0242,
             'label': 'otros indoor proxy',
             'mean_p_fav': 0.6303,
             'n': 1207,
             'period': 'validación 2018-2021'},
            {'brier': 0.213866,
             'fav_win_rate': 0.6515,
             'gap': 0.011,
             'label': 'resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6405,
             'n': 6945,
             'period': 'validación 2018-2021'},
            {'brier': 0.207031,
             'fav_win_rate': 0.6852,
             'gap': 0.0246,
             'label': 'Paris Masters',
             'mean_p_fav': 0.6606,
             'n': 216,
             'period': 'test 2022-2026'},
            {'brier': 0.207133,
             'fav_win_rate': 0.6635,
             'gap': 0.0124,
             'label': 'finales indoor proxy',
             'mean_p_fav': 0.6511,
             'n': 104,
             'period': 'test 2022-2026'},
            {'brier': 0.214502,
             'fav_win_rate': 0.6573,
             'gap': 0.0158,
             'label': 'otros indoor proxy',
             'mean_p_fav': 0.6415,
             'n': 1211,
             'period': 'test 2022-2026'},
            {'brier': 0.21399,
             'fav_win_rate': 0.6507,
             'gap': 0.0076,
             'label': 'resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6431,
             'n': 9756,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _category(name):
    if name == "Paris Masters":
        return CATEGORIES[0]
    if name in FINALS_NAMES:
        return CATEGORIES[1]
    if name in INDOOR_NAMES:
        return CATEGORIES[2]
    return CATEGORIES[3]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, nombre)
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
                draw = r["tourney_name"]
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
    signed, bins, headline = [], [], []
    for period, years in PERIODS:
        recs = [(p, n) for year, p, n in data
                if year in years]
        for label in CATEGORIES:
            ps = [p for p, n in recs
                  if _category(n) == label]
            if ps:
                signed.append(_cell(label, period, ps))
        for label, fn in (
                ("indoor proxy (nombre)",
                 lambda n: n in INDOOR_NAMES),
                ("resto (proxy outdoor/no clasificado)",
                 lambda n: n not in INDOOR_NAMES)):
            cell = _cell(label, period,
                         [p for p, n in recs if fn(n)])
            bins.append(cell)
            headline.append(cell)
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": bins, "headline": headline}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "indoor/outdoor por tourney_name, lista "
                 "declarada INDOOR_NAMES; resto = proxy "
                 "outdoor/no clasificado",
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
    """Categoria real (0 Paris, 1 finales, 2 otros indoor
    proxy, 3 resto)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(CATEGORIES):
        raise ValueError("categoria fuera de la tabla")
    label = CATEGORIES[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
