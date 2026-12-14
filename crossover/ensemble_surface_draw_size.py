"""Error del ensamble por superficie x tamano de cuadro
(ola 66), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
superficie (dura/arcilla/hierba, campo real) x tamano de
cuadro (grande 96+128, mediano 48-64, chico 28+32, resto
24 o menos), campos reales surface y draw_size, sin
proxy. El tamano de cuadro NO es componente del
ensamble. Distinto de tamano de cuadro solo (ola 45) y
superficie x siembra (ola 65): aqui se pregunta si la
infravaloracion del favorito en cuadros grandes vive en
alguna superficie. Titular honesto: en test vive sobre
todo en hierba. Cuadro grande: hierba +4,63 pp en
validacion (n=355) y +7,47 pp en test (n=444, Brier
0,187558), dura +0,79 a +1,72 pp (test n=2.321) y
arcilla +9,29 a +1,00 pp (test n=1.261): el pico de
arcilla en validacion no replica. Cuadro chico en
arcilla castiga en ambos periodos (-1,70 y -1,54 pp).
Celdas vacias declaradas: hierba cuadro mediano no
existe en la muestra comun (ningun periodo) y hierba
resto solo tiene n=4 en validacion y ninguno en test;
no perseguir celdas chicas.
Confusores: tamano de cuadro correlaciona con nivel,
ronda, siembra y superficie (hierba grande es casi todo
Wimbledon); sin intervalos por celda; diagnostico, no
recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-draw-size
docs/data/ensemble_surface_draw_size.json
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

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
CATEGORIES = ("cuadro grande (96+128)",
              "cuadro mediano (48-64)",
              "cuadro chico (28+32)",
              "resto (24 o menos)")
LABELS = tuple(f"{sl} {c}" for _s, sl in SURFACES
               for c in CATEGORIES)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-draw-size.
REAL = {'bins': [{'brier': 0.201963,
           'category': 'cuadro grande (96+128)',
           'fav_win_rate': 0.6741,
           'gap': 0.0079,
           'label': 'dura cuadro grande (96+128)',
           'mean_p_fav': 0.6662,
           'n': 1436,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.172287,
           'category': 'cuadro grande (96+128)',
           'fav_win_rate': 0.7615,
           'gap': 0.0929,
           'label': 'arcilla cuadro grande (96+128)',
           'mean_p_fav': 0.6686,
           'n': 436,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.196046,
           'category': 'cuadro grande (96+128)',
           'fav_win_rate': 0.707,
           'gap': 0.0463,
           'label': 'hierba cuadro grande (96+128)',
           'mean_p_fav': 0.6607,
           'n': 355,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.20192,
           'category': 'cuadro grande (96+128)',
           'fav_win_rate': 0.682,
           'gap': 0.0172,
           'label': 'dura cuadro grande (96+128)',
           'mean_p_fav': 0.6648,
           'n': 2321,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.207585,
           'category': 'cuadro grande (96+128)',
           'fav_win_rate': 0.6646,
           'gap': 0.01,
           'label': 'arcilla cuadro grande (96+128)',
           'mean_p_fav': 0.6546,
           'n': 1261,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.187558,
           'category': 'cuadro grande (96+128)',
           'fav_win_rate': 0.7275,
           'gap': 0.0747,
           'label': 'hierba cuadro grande (96+128)',
           'mean_p_fav': 0.6528,
           'n': 444,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.20192,
               'category': 'cuadro grande (96+128)',
               'fav_win_rate': 0.682,
               'gap': 0.0172,
               'label': 'dura cuadro grande (96+128)',
               'mean_p_fav': 0.6648,
               'n': 2321,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.226245,
               'category': 'cuadro mediano (48-64)',
               'fav_win_rate': 0.6228,
               'gap': -0.0107,
               'label': 'dura cuadro mediano (48-64)',
               'mean_p_fav': 0.6335,
               'n': 867,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.216764,
               'category': 'cuadro chico (28+32)',
               'fav_win_rate': 0.6473,
               'gap': 0.0078,
               'label': 'dura cuadro chico (28+32)',
               'mean_p_fav': 0.6395,
               'n': 2841,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.216776,
               'category': 'resto (24 o menos)',
               'fav_win_rate': 0.6407,
               'gap': -0.0052,
               'label': 'dura resto (24 o menos)',
               'mean_p_fav': 0.6459,
               'n': 615,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.207585,
               'category': 'cuadro grande (96+128)',
               'fav_win_rate': 0.6646,
               'gap': 0.01,
               'label': 'arcilla cuadro grande (96+128)',
               'mean_p_fav': 0.6546,
               'n': 1261,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.200152,
               'category': 'cuadro mediano (48-64)',
               'fav_win_rate': 0.6836,
               'gap': 0.0331,
               'label': 'arcilla cuadro mediano (48-64)',
               'mean_p_fav': 0.6505,
               'n': 550,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.230464,
               'category': 'cuadro chico (28+32)',
               'fav_win_rate': 0.604,
               'gap': -0.0154,
               'label': 'arcilla cuadro chico (28+32)',
               'mean_p_fav': 0.6194,
               'n': 1669,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.216622,
               'category': 'resto (24 o menos)',
               'fav_win_rate': 0.64,
               'gap': 0.0022,
               'label': 'arcilla resto (24 o menos)',
               'mean_p_fav': 0.6378,
               'n': 50,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.187558,
               'category': 'cuadro grande (96+128)',
               'fav_win_rate': 0.7275,
               'gap': 0.0747,
               'label': 'hierba cuadro grande (96+128)',
               'mean_p_fav': 0.6528,
               'n': 444,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.222955,
               'category': 'cuadro chico (28+32)',
               'fav_win_rate': 0.6398,
               'gap': 0.0175,
               'label': 'hierba cuadro chico (28+32)',
               'mean_p_fav': 0.6223,
               'n': 669,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y draw_size reales de la fuente; sin '
          'proxy',
 'sample': 19732,
 'signed': [{'brier': 0.201963,
             'category': 'cuadro grande (96+128)',
             'fav_win_rate': 0.6741,
             'gap': 0.0079,
             'label': 'dura cuadro grande (96+128)',
             'mean_p_fav': 0.6662,
             'n': 1436,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.214375,
             'category': 'cuadro mediano (48-64)',
             'fav_win_rate': 0.6545,
             'gap': 0.0131,
             'label': 'dura cuadro mediano (48-64)',
             'mean_p_fav': 0.6414,
             'n': 1097,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.21955,
             'category': 'cuadro chico (28+32)',
             'fav_win_rate': 0.6433,
             'gap': 0.0135,
             'label': 'dura cuadro chico (28+32)',
             'mean_p_fav': 0.6298,
             'n': 2229,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.204296,
             'category': 'resto (24 o menos)',
             'fav_win_rate': 0.6846,
             'gap': 0.0305,
             'label': 'dura resto (24 o menos)',
             'mean_p_fav': 0.6541,
             'n': 390,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.172287,
             'category': 'cuadro grande (96+128)',
             'fav_win_rate': 0.7615,
             'gap': 0.0929,
             'label': 'arcilla cuadro grande (96+128)',
             'mean_p_fav': 0.6686,
             'n': 436,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.212693,
             'category': 'cuadro mediano (48-64)',
             'fav_win_rate': 0.6524,
             'gap': -0.0001,
             'label': 'arcilla cuadro mediano (48-64)',
             'mean_p_fav': 0.6525,
             'n': 656,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.237774,
             'category': 'cuadro chico (28+32)',
             'fav_win_rate': 0.5904,
             'gap': -0.017,
             'label': 'arcilla cuadro chico (28+32)',
             'mean_p_fav': 0.6074,
             'n': 1267,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.204026,
             'category': 'resto (24 o menos)',
             'fav_win_rate': 0.6795,
             'gap': 0.0531,
             'label': 'arcilla resto (24 o menos)',
             'mean_p_fav': 0.6264,
             'n': 78,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.196046,
             'category': 'cuadro grande (96+128)',
             'fav_win_rate': 0.707,
             'gap': 0.0463,
             'label': 'hierba cuadro grande (96+128)',
             'mean_p_fav': 0.6607,
             'n': 355,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.223716,
             'category': 'cuadro chico (28+32)',
             'fav_win_rate': 0.6318,
             'gap': 0.0157,
             'label': 'hierba cuadro chico (28+32)',
             'mean_p_fav': 0.6161,
             'n': 497,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.129549,
             'category': 'resto (24 o menos)',
             'fav_win_rate': 1.0,
             'gap': 0.3529,
             'label': 'hierba resto (24 o menos)',
             'mean_p_fav': 0.6471,
             'n': 4,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.20192,
             'category': 'cuadro grande (96+128)',
             'fav_win_rate': 0.682,
             'gap': 0.0172,
             'label': 'dura cuadro grande (96+128)',
             'mean_p_fav': 0.6648,
             'n': 2321,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.226245,
             'category': 'cuadro mediano (48-64)',
             'fav_win_rate': 0.6228,
             'gap': -0.0107,
             'label': 'dura cuadro mediano (48-64)',
             'mean_p_fav': 0.6335,
             'n': 867,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.216764,
             'category': 'cuadro chico (28+32)',
             'fav_win_rate': 0.6473,
             'gap': 0.0078,
             'label': 'dura cuadro chico (28+32)',
             'mean_p_fav': 0.6395,
             'n': 2841,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.216776,
             'category': 'resto (24 o menos)',
             'fav_win_rate': 0.6407,
             'gap': -0.0052,
             'label': 'dura resto (24 o menos)',
             'mean_p_fav': 0.6459,
             'n': 615,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.207585,
             'category': 'cuadro grande (96+128)',
             'fav_win_rate': 0.6646,
             'gap': 0.01,
             'label': 'arcilla cuadro grande (96+128)',
             'mean_p_fav': 0.6546,
             'n': 1261,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.200152,
             'category': 'cuadro mediano (48-64)',
             'fav_win_rate': 0.6836,
             'gap': 0.0331,
             'label': 'arcilla cuadro mediano (48-64)',
             'mean_p_fav': 0.6505,
             'n': 550,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.230464,
             'category': 'cuadro chico (28+32)',
             'fav_win_rate': 0.604,
             'gap': -0.0154,
             'label': 'arcilla cuadro chico (28+32)',
             'mean_p_fav': 0.6194,
             'n': 1669,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.216622,
             'category': 'resto (24 o menos)',
             'fav_win_rate': 0.64,
             'gap': 0.0022,
             'label': 'arcilla resto (24 o menos)',
             'mean_p_fav': 0.6378,
             'n': 50,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.187558,
             'category': 'cuadro grande (96+128)',
             'fav_win_rate': 0.7275,
             'gap': 0.0747,
             'label': 'hierba cuadro grande (96+128)',
             'mean_p_fav': 0.6528,
             'n': 444,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.222955,
             'category': 'cuadro chico (28+32)',
             'fav_win_rate': 0.6398,
             'gap': 0.0175,
             'label': 'hierba cuadro chico (28+32)',
             'mean_p_fav': 0.6223,
             'n': 669,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _category(draw_size):
    if draw_size in (96, 128):
        return CATEGORIES[0]
    if draw_size in (48, 56, 64):
        return CATEGORIES[1]
    if draw_size in (28, 32):
        return CATEGORIES[2]
    return CATEGORIES[3]
    if fav_seed:
        return CATEGORIES[0]
    if dog_seed:
        return CATEGORIES[3]
    return CATEGORIES[2]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, superficie,
    tamano de cuadro) de la muestra comun con ranking."""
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
                if wr <= 0 or lr <= 0:
                    raise ValueError("ranking no positivo")
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, r["surface"], draw))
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
        for year, p, surface, draw in data:
            if year in years:
                recs.append((p, surface, _category(draw)))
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
        "proxy": "surface y draw_size reales de la "
                 "fuente; sin proxy",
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


def analyze(index=8):
    """Celda real (0-3 dura, 4-7 arcilla, 8-11 hierba;
    cuadro grande primero en cada superficie)."""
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
