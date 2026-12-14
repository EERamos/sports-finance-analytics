"""Error del ensamble por formato x indoor proxy
(ola 57), real, proxy declarado.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce best_of
(Bo3/Bo5, campo real) x indoor proxy por NOMBRE de
torneo (lista declarada INDOOR_NAMES de la ola 46; la
cache NO trae campo indoor/outdoor, proxy imperfecto:
el resto mezcla outdoor real con indoor no listado).
Muestra comun 19.732. Distinto de indoor proxy solo
(ola 46) y de formato x siembra (ola 56): aqui se
pregunta si el techo proxy interactua con el formato.
Titular honesto: el cruce es casi degenerado, el
indoor proxy es casi todo Bo3. Bo5 indoor proxy:
validacion n=0 (celda vacia, sin brecha que reportar)
y test n=44, todo NextGen/Next Gen Finals (sets cortos,
best_of=5 en la fuente), brecha +1,43 pp, Brier
0,227271: no es evidencia Bo5 indoor general. Dentro
de Bo3, indoor proxy replica: +2,64 pp validacion
(n=1.500) y +1,69 pp test (n=1.487, Brier 0,212524)
contra resto Bo3 -0,41/-0,48 pp. El resto Bo5 (casi
todo Grand Slam) da +5,67/+5,57 pp: la timidez Bo5 no
necesita techo. Confusores: proxy por nombre, Bo5
indoor proxy = un solo torneo juvenil de sets cortos,
celda vacia en validacion, sin intervalos; diagnostico,
no recalibracion validada ni prueba causal del techo.
Regenerable: python3 -m crossover
--export-bestof-indoor-proxy
docs/data/ensemble_bestof_indoor_proxy.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_indoor_proxy import INDOOR_NAMES
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = ("Bo3 indoor proxy (nombre)",
          "Bo3 resto (proxy outdoor/no clasificado)",
          "Bo5 indoor proxy (nombre)",
          "Bo5 resto (proxy outdoor/no clasificado)")
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-indoor-proxy.
REAL = {'bins': [{'brier': 0.214709,
           'fav_win_rate': 0.6613,
           'format': 3,
           'gap': 0.0264,
           'indoor_proxy': True,
           'label': 'Bo3 indoor proxy (nombre)',
           'mean_p_fav': 0.6349,
           'n': 1500,
           'period': 'validación 2018-2021'},
          {'brier': 0.212524,
           'fav_win_rate': 0.6624,
           'format': 3,
           'gap': 0.0169,
           'indoor_proxy': True,
           'label': 'Bo3 indoor proxy (nombre)',
           'mean_p_fav': 0.6455,
           'n': 1487,
           'period': 'test 2022-2026'},
          {'brier': 0.227271,
           'fav_win_rate': 0.6364,
           'format': 5,
           'gap': 0.0143,
           'indoor_proxy': True,
           'label': 'Bo5 indoor proxy (nombre)',
           'mean_p_fav': 0.6221,
           'n': 44,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.212524,
               'fav_win_rate': 0.6624,
               'format': 3,
               'gap': 0.0169,
               'indoor_proxy': True,
               'label': 'Bo3 indoor proxy (nombre)',
               'mean_p_fav': 0.6455,
               'n': 1487,
               'period': 'test 2022-2026'},
              {'brier': 0.221923,
               'fav_win_rate': 0.6319,
               'format': 3,
               'gap': -0.0048,
               'indoor_proxy': False,
               'label': 'Bo3 resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.6367,
               'n': 7758,
               'period': 'test 2022-2026'},
              {'brier': 0.227271,
               'fav_win_rate': 0.6364,
               'format': 5,
               'gap': 0.0143,
               'indoor_proxy': True,
               'label': 'Bo5 indoor proxy (nombre)',
               'mean_p_fav': 0.6221,
               'n': 44,
               'period': 'test 2022-2026'},
              {'brier': 0.183189,
               'fav_win_rate': 0.7237,
               'format': 5,
               'gap': 0.0557,
               'indoor_proxy': False,
               'label': 'Bo5 resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.668,
               'n': 1998,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of real; indoor/outdoor por tourney_name, '
          'lista declarada INDOOR_NAMES (ola 46); resto = '
          'proxy outdoor/no clasificado',
 'sample': 19732,
 'signed': [{'brier': 0.214709,
             'fav_win_rate': 0.6613,
             'format': 3,
             'gap': 0.0264,
             'indoor_proxy': True,
             'label': 'Bo3 indoor proxy (nombre)',
             'mean_p_fav': 0.6349,
             'n': 1500,
             'period': 'validación 2018-2021'},
            {'brier': 0.22385,
             'fav_win_rate': 0.6268,
             'format': 3,
             'gap': -0.0041,
             'indoor_proxy': False,
             'label': 'Bo3 resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6309,
             'n': 5211,
             'period': 'validación 2018-2021'},
            {'brier': 0.183862,
             'fav_win_rate': 0.7261,
             'format': 5,
             'gap': 0.0567,
             'indoor_proxy': False,
             'label': 'Bo5 resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6694,
             'n': 1734,
             'period': 'validación 2018-2021'},
            {'brier': 0.212524,
             'fav_win_rate': 0.6624,
             'format': 3,
             'gap': 0.0169,
             'indoor_proxy': True,
             'label': 'Bo3 indoor proxy (nombre)',
             'mean_p_fav': 0.6455,
             'n': 1487,
             'period': 'test 2022-2026'},
            {'brier': 0.221923,
             'fav_win_rate': 0.6319,
             'format': 3,
             'gap': -0.0048,
             'indoor_proxy': False,
             'label': 'Bo3 resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6367,
             'n': 7758,
             'period': 'test 2022-2026'},
            {'brier': 0.227271,
             'fav_win_rate': 0.6364,
             'format': 5,
             'gap': 0.0143,
             'indoor_proxy': True,
             'label': 'Bo5 indoor proxy (nombre)',
             'mean_p_fav': 0.6221,
             'n': 44,
             'period': 'test 2022-2026'},
            {'brier': 0.183189,
             'fav_win_rate': 0.7237,
             'format': 5,
             'gap': 0.0557,
             'indoor_proxy': False,
             'label': 'Bo5 resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.668,
             'n': 1998,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    nombre) de la muestra comun."""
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
                             r["tourney_name"]))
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


def _cell(label, fmt, indoor, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "indoor_proxy": indoor, "period": period,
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
        recs = [(p, bo, name) for year, p, bo, name in data
                if year in years]
        for fmt in (3, 5):
            for indoor in (True, False):
                ps = [p for p, bo, name in recs
                      if bo == fmt
                      and (name in INDOOR_NAMES) == indoor]
                if ps:
                    label = LABELS[(fmt == 5) * 2
                                   + (not indoor)]
                    signed.append(_cell(label, fmt, indoor,
                                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed
                     if r["indoor_proxy"]],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "best_of real; indoor/outdoor por "
                 "tourney_name, lista declarada "
                 "INDOOR_NAMES (ola 46); resto = proxy "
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
    """Celda real (0 Bo3 indoor proxy, 1 Bo3 resto,
    2 Bo5 indoor proxy, 3 Bo5 resto). La celda Bo5 indoor
    proxy no tiene fila de validacion (n=0)."""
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
