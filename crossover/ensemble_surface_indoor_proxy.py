"""Error del ensamble por superficie x indoor proxy
(ola 67), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
superficie (dura/arcilla/hierba, campo real) x indoor
proxy (la cache NO trae campo indoor/outdoor: el proxy
es el NOMBRE del torneo, lista declarada INDOOR_NAMES de
la ola 46, imperfecto; el resto es "resto (proxy
outdoor/no clasificado)", mezcla outdoor real con indoor
no listado). Indoor NO es componente del ensamble.
Distinto de indoor proxy solo (ola 46) y superficie x
cuadro (ola 66): aqui se pregunta si la prima indoor
proxy es solo composicion de superficie. Titular
honesto: el cruce es casi degenerado y aun asi la prima
vive dentro de dura. Dura indoor proxy: +2,77 pp en
validacion (n=1.485) y +1,68 pp en test (n=1.531, Brier
0,212948), contra dura resto +0,72/+0,46 pp. Arcilla
indoor proxy solo existe en validacion (n=15, Belgrade 2,
-9,79 pp: celda chica, no perseguir) y no tiene test;
hierba indoor proxy no existe en ningun periodo (celda
vacia declarada). Hierba resto replica alto: +3,00 a
+4,03 pp.
Confusores: el proxy por nombre, nivel y calendario
(indoor proxy es casi todo dura de fin de temporada);
sin intervalos por celda; diagnostico, no
recalibracion validada ni prueba causal del techo.
Regenerable: python3 -m crossover
--export-surface-indoor-proxy
docs/data/ensemble_surface_indoor_proxy.json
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

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
CATEGORIES = ("indoor proxy (nombre)",
              "resto (proxy outdoor/no clasificado)")
LABELS = tuple(f"{sl} {c}" for _s, sl in SURFACES
               for c in CATEGORIES)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-indoor-proxy.
REAL = {'bins': [{'brier': 0.214394,
           'category': 'indoor proxy (nombre)',
           'fav_win_rate': 0.6626,
           'gap': 0.0277,
           'label': 'dura indoor proxy (nombre)',
           'mean_p_fav': 0.6349,
           'n': 1485,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.245837,
           'category': 'indoor proxy (nombre)',
           'fav_win_rate': 0.5333,
           'gap': -0.0979,
           'label': 'arcilla indoor proxy (nombre)',
           'mean_p_fav': 0.6312,
           'n': 15,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.212948,
           'category': 'indoor proxy (nombre)',
           'fav_win_rate': 0.6617,
           'gap': 0.0168,
           'label': 'dura indoor proxy (nombre)',
           'mean_p_fav': 0.6449,
           'n': 1531,
           'period': 'test 2022-2026',
           'surface': 'Hard'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.212948,
               'category': 'indoor proxy (nombre)',
               'fav_win_rate': 0.6617,
               'gap': 0.0168,
               'label': 'dura indoor proxy (nombre)',
               'mean_p_fav': 0.6449,
               'n': 1531,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.212778,
               'category': 'resto (proxy outdoor/no '
                           'clasificado)',
               'fav_win_rate': 0.6538,
               'gap': 0.0046,
               'label': 'dura resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.6492,
               'n': 5113,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.217372,
               'category': 'resto (proxy outdoor/no '
                           'clasificado)',
               'fav_win_rate': 0.6385,
               'gap': 0.0014,
               'label': 'arcilla resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.6371,
               'n': 3530,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.208834,
               'category': 'resto (proxy outdoor/no '
                           'clasificado)',
               'fav_win_rate': 0.6748,
               'gap': 0.0403,
               'label': 'hierba resto (proxy outdoor/no '
                        'clasificado)',
               'mean_p_fav': 0.6345,
               'n': 1113,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface real de la fuente; indoor/outdoor por '
          'tourney_name, lista declarada INDOOR_NAMES; '
          'resto = proxy outdoor/no clasificado',
 'sample': 19732,
 'signed': [{'brier': 0.214394,
             'category': 'indoor proxy (nombre)',
             'fav_win_rate': 0.6626,
             'gap': 0.0277,
             'label': 'dura indoor proxy (nombre)',
             'mean_p_fav': 0.6349,
             'n': 1485,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.21158,
             'category': 'resto (proxy outdoor/no '
                         'clasificado)',
             'fav_win_rate': 0.6553,
             'gap': 0.0072,
             'label': 'dura resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6481,
             'n': 3667,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.245837,
             'category': 'indoor proxy (nombre)',
             'fav_win_rate': 0.5333,
             'gap': -0.0979,
             'label': 'arcilla indoor proxy (nombre)',
             'mean_p_fav': 0.6312,
             'n': 15,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.218056,
             'category': 'resto (proxy outdoor/no '
                         'clasificado)',
             'fav_win_rate': 0.6412,
             'gap': 0.0101,
             'label': 'arcilla resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6311,
             'n': 2422,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.211801,
             'category': 'resto (proxy outdoor/no '
                         'clasificado)',
             'fav_win_rate': 0.6647,
             'gap': 0.03,
             'label': 'hierba resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6347,
             'n': 856,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.212948,
             'category': 'indoor proxy (nombre)',
             'fav_win_rate': 0.6617,
             'gap': 0.0168,
             'label': 'dura indoor proxy (nombre)',
             'mean_p_fav': 0.6449,
             'n': 1531,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.212778,
             'category': 'resto (proxy outdoor/no '
                         'clasificado)',
             'fav_win_rate': 0.6538,
             'gap': 0.0046,
             'label': 'dura resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6492,
             'n': 5113,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.217372,
             'category': 'resto (proxy outdoor/no '
                         'clasificado)',
             'fav_win_rate': 0.6385,
             'gap': 0.0014,
             'label': 'arcilla resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6371,
             'n': 3530,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.208834,
             'category': 'resto (proxy outdoor/no '
                         'clasificado)',
             'fav_win_rate': 0.6748,
             'gap': 0.0403,
             'label': 'hierba resto (proxy outdoor/no '
                      'clasificado)',
             'mean_p_fav': 0.6345,
             'n': 1113,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _category(name):
    if name in INDOOR_NAMES:
        return CATEGORIES[0]
    return CATEGORIES[1]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, superficie,
    nombre de torneo) de la muestra comun con ranking."""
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
                name = r["tourney_name"]
                if wr <= 0 or lr <= 0:
                    raise ValueError("ranking no positivo")
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, r["surface"], name))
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


def _cell(label, surface, category, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
            "category": category, "period": period,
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
        for year, p, surface, name in data:
            if year in years:
                recs.append((p, surface, _category(name)))
        for surface, sl in SURFACES:
            for category in CATEGORIES:
                ps = [p for p, s, c in recs
                      if s == surface and c == category]
                if ps:
                    signed.append(_cell(
                        f"{sl} {category}", surface,
                        category, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed
                     if r["category"] == CATEGORIES[0]],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "surface real de la fuente; indoor/outdoor "
                 "por tourney_name, lista declarada "
                 "INDOOR_NAMES; resto = proxy "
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
    """Celda real (0-1 dura, 2-3 arcilla, 4-5 hierba;
    indoor proxy primero en cada superficie)."""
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
