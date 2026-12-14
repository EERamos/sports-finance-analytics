"""Deriva del ensamble por superficie x año (ola 37), real.

La ola 36 probó la deriva de calibración agrupada: brecha
del favorito positiva 9 años, pendiente -0,088 pp/año
(t=-0,58). Pregunta distinta: ¿esa calma agrupada esconde
superficies que se mueven en direcciones opuestas? Misma
muestra común ATP (Sackmann CC BY-NC-SA 4.0, caché hermana,
corte 2026-05-25, 31.860 partidos), pesos congelados
0,50/0,05/0,45, sin recalibrar. Brecha del favorito por
superficie x año 2018-2026 y regresión brecha~año por
superficie en años completos 2018-2025. Hierba no tiene
2020 (sin temporada) ni 2026 al corte (la hierba empieza
después del 25 de mayo): su regresión usa 7 años, declarado.

Titular honesto: la hierba es la superficie que deriva y
la que peor calibra. Su brecha agrupada sube de +3,00 pp
en validación 2018-2021 (n=856) a +4,03 pp en test
2022-2026 (n=1.113), con pendiente +0,407 pp/año
(EE 0,312, t=1,30) y años 2021-2025 entre +2,44 y
+6,57 pp. Dura y arcilla van al revés: pendientes
-0,183 pp/año (t=-1,01) y -0,056 pp/año (t=-0,40), y sus
brechas test (+0,74 y +0,14 pp) son menores que las de
validación (+1,31 y +0,94 pp). La calma agrupada de la
ola 36 es un promedio de una superficie que empeora y
dos que mejoran. Declarado: celdas de hierba chicas
(n=264-302/año, EE de la brecha anual ~2,8 pp), ninguna
pendiente es significativa sola, y superficie se
correlaciona con nivel/formato/calendario.
Regenerable: python3 -m crossover
--export-drift-surface-year
docs/data/ensemble_drift_surface_year.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_calibration_drift import _ece_fav, drift
from .ensemble_format_gap import _metrics
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

SURFACES = (("Hard", "Dura"), ("Clay", "Arcilla"),
            ("Grass", "Hierba"))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-drift-surface-year.
REAL = {'cutoff': '2026-05-25',
 'drifts': {'Clay': {'mean_gap': 0.00655,
                     'n_years': 8,
                     'r': -0.1596,
                     'se_pp': 0.141277,
                     'slope_pp_per_year': -0.055952,
                     't': -0.396,
                     'weighted_mean_gap': 0.006104,
                     'weighted_slope_pp_per_year': -0.045067,
                     'years': '2018-2025'},
            'Grass': {'mean_gap': 0.0364,
                      'n_years': 7,
                      'r': 0.5036,
                      'se_pp': 0.312092,
                      'slope_pp_per_year': 0.406812,
                      't': 1.3035,
                      'weighted_mean_gap': 0.035833,
                      'weighted_slope_pp_per_year': 0.417024,
                      'years': '2018-2025'},
            'Hard': {'mean_gap': 0.010337,
                     'n_years': 8,
                     'r': -0.3826,
                     'se_pp': 0.180876,
                     'slope_pp_per_year': -0.183452,
                     't': -1.0142,
                     'weighted_mean_gap': 0.009042,
                     'weighted_slope_pp_per_year': -0.154541,
                     'years': '2018-2025'}},
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'pooled': [{'brier': 0.212391,
             'fav_win_rate': 0.6574,
             'gap': 0.0131,
             'label': 'Dura',
             'mean_p_fav': 0.6443,
             'n': 5152,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.212817,
             'fav_win_rate': 0.6556,
             'gap': 0.0074,
             'label': 'Dura',
             'mean_p_fav': 0.6482,
             'n': 6644,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.218227,
             'fav_win_rate': 0.6405,
             'gap': 0.0094,
             'label': 'Arcilla',
             'mean_p_fav': 0.6311,
             'n': 2437,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.217372,
             'fav_win_rate': 0.6385,
             'gap': 0.0014,
             'label': 'Arcilla',
             'mean_p_fav': 0.6371,
             'n': 3530,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.211801,
             'fav_win_rate': 0.6647,
             'gap': 0.03,
             'label': 'Hierba',
             'mean_p_fav': 0.6347,
             'n': 856,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.208834,
             'fav_win_rate': 0.6748,
             'gap': 0.0403,
             'label': 'Hierba',
             'mean_p_fav': 0.6345,
             'n': 1113,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'rows': [{'brier': 0.213414,
           'ece_fav': 0.030632,
           'fav_win_rate': 0.6516,
           'gap': 0.0075,
           'label': 'Dura',
           'mean_p_fav': 0.6441,
           'n': 1487,
           'surface': 'Hard',
           'year': 2018},
          {'brier': 0.216009,
           'ece_fav': 0.019563,
           'fav_win_rate': 0.6464,
           'gap': 0.0037,
           'label': 'Dura',
           'mean_p_fav': 0.6427,
           'n': 1397,
           'surface': 'Hard',
           'year': 2019},
          {'brier': 0.205746,
           'ece_fav': 0.034429,
           'fav_win_rate': 0.6817,
           'gap': 0.0344,
           'label': 'Dura',
           'mean_p_fav': 0.6473,
           'n': 886,
           'surface': 'Hard',
           'year': 2020},
          {'brier': 0.211894,
           'ece_fav': 0.016104,
           'fav_win_rate': 0.6592,
           'gap': 0.0151,
           'label': 'Dura',
           'mean_p_fav': 0.6441,
           'n': 1382,
           'surface': 'Hard',
           'year': 2021},
          {'brier': 0.209682,
           'ece_fav': 0.022205,
           'fav_win_rate': 0.6638,
           'gap': 0.0181,
           'label': 'Dura',
           'mean_p_fav': 0.6457,
           'n': 1532,
           'surface': 'Hard',
           'year': 2022},
          {'brier': 0.214292,
           'ece_fav': 0.008768,
           'fav_win_rate': 0.6518,
           'gap': 0.0029,
           'label': 'Dura',
           'mean_p_fav': 0.6489,
           'n': 1433,
           'surface': 'Hard',
           'year': 2023},
          {'brier': 0.212756,
           'ece_fav': 0.018862,
           'fav_win_rate': 0.6479,
           'gap': -0.0007,
           'label': 'Dura',
           'mean_p_fav': 0.6486,
           'n': 1579,
           'surface': 'Hard',
           'year': 2024},
          {'brier': 0.216122,
           'ece_fav': 0.006817,
           'fav_win_rate': 0.6492,
           'gap': 0.0017,
           'label': 'Dura',
           'mean_p_fav': 0.6475,
           'n': 1468,
           'surface': 'Hard',
           'year': 2025},
          {'brier': 0.209546,
           'ece_fav': 0.029876,
           'fav_win_rate': 0.6788,
           'gap': 0.0258,
           'label': 'Dura',
           'mean_p_fav': 0.653,
           'n': 632,
           'surface': 'Hard',
           'year': 2026},
          {'brier': 0.220365,
           'ece_fav': 0.030049,
           'fav_win_rate': 0.6329,
           'gap': 0.0008,
           'label': 'Arcilla',
           'mean_p_fav': 0.6321,
           'n': 741,
           'surface': 'Clay',
           'year': 2018},
          {'brier': 0.219569,
           'ece_fav': 0.011309,
           'fav_win_rate': 0.6338,
           'gap': 0.0084,
           'label': 'Arcilla',
           'mean_p_fav': 0.6254,
           'n': 699,
           'surface': 'Clay',
           'year': 2019},
          {'brier': 0.217732,
           'ece_fav': 0.057225,
           'fav_win_rate': 0.6461,
           'gap': 0.0105,
           'label': 'Arcilla',
           'mean_p_fav': 0.6356,
           'n': 308,
           'surface': 'Clay',
           'year': 2020},
          {'brier': 0.214786,
           'ece_fav': 0.025399,
           'fav_win_rate': 0.6531,
           'gap': 0.0193,
           'label': 'Arcilla',
           'mean_p_fav': 0.6338,
           'n': 689,
           'surface': 'Clay',
           'year': 2021},
          {'brier': 0.215776,
           'ece_fav': 0.029272,
           'fav_win_rate': 0.6444,
           'gap': 0.0107,
           'label': 'Arcilla',
           'mean_p_fav': 0.6337,
           'n': 703,
           'surface': 'Clay',
           'year': 2022},
          {'brier': 0.217899,
           'ece_fav': 0.032521,
           'fav_win_rate': 0.626,
           'gap': -0.0099,
           'label': 'Arcilla',
           'mean_p_fav': 0.6359,
           'n': 746,
           'surface': 'Clay',
           'year': 2023},
          {'brier': 0.213515,
           'ece_fav': 0.019308,
           'fav_win_rate': 0.648,
           'gap': 0.0089,
           'label': 'Arcilla',
           'mean_p_fav': 0.6391,
           'n': 804,
           'surface': 'Clay',
           'year': 2024},
          {'brier': 0.219912,
           'ece_fav': 0.020176,
           'fav_win_rate': 0.6406,
           'gap': 0.0037,
           'label': 'Arcilla',
           'mean_p_fav': 0.6369,
           'n': 690,
           'surface': 'Clay',
           'year': 2025},
          {'brier': 0.220913,
           'ece_fav': 0.026522,
           'fav_win_rate': 0.632,
           'gap': -0.0081,
           'label': 'Arcilla',
           'mean_p_fav': 0.6401,
           'n': 587,
           'surface': 'Clay',
           'year': 2026},
          {'brier': 0.218803,
           'ece_fav': 0.029883,
           'fav_win_rate': 0.6379,
           'gap': 0.0019,
           'label': 'Hierba',
           'mean_p_fav': 0.636,
           'n': 290,
           'surface': 'Grass',
           'year': 2018},
          {'brier': 0.211528,
           'ece_fav': 0.027944,
           'fav_win_rate': 0.6623,
           'gap': 0.0258,
           'label': 'Hierba',
           'mean_p_fav': 0.6365,
           'n': 302,
           'surface': 'Grass',
           'year': 2019},
          {'brier': 0.204421,
           'ece_fav': 0.065671,
           'fav_win_rate': 0.697,
           'gap': 0.0657,
           'label': 'Hierba',
           'mean_p_fav': 0.6313,
           'n': 264,
           'surface': 'Grass',
           'year': 2021},
          {'brier': 0.204031,
           'ece_fav': 0.057655,
           'fav_win_rate': 0.675,
           'gap': 0.0437,
           'label': 'Hierba',
           'mean_p_fav': 0.6313,
           'n': 280,
           'surface': 'Grass',
           'year': 2022},
          {'brier': 0.214461,
           'ece_fav': 0.045126,
           'fav_win_rate': 0.6761,
           'gap': 0.0452,
           'label': 'Hierba',
           'mean_p_fav': 0.6309,
           'n': 284,
           'surface': 'Grass',
           'year': 2023},
          {'brier': 0.206774,
           'ece_fav': 0.024353,
           'fav_win_rate': 0.6595,
           'gap': 0.0244,
           'label': 'Hierba',
           'mean_p_fav': 0.6351,
           'n': 279,
           'surface': 'Grass',
           'year': 2024},
          {'brier': 0.210025,
           'ece_fav': 0.051825,
           'fav_win_rate': 0.6889,
           'gap': 0.0481,
           'label': 'Hierba',
           'mean_p_fav': 0.6408,
           'n': 270,
           'surface': 'Grass',
           'year': 2025}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermaño)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _collect_surface_year(rows):
    """Replay idéntico al gran ensamble; triples por
    (superficie, año)."""
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = collections.defaultdict(list)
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
            except (TypeError, ValueError):
                pass
            else:
                data[(s, year)].append(
                    (p_elo, rank_prob(wr, lr, BETA_RANK), p_sr))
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


def _cell(surface, label, year, entries):
    ps = [grand_prob(*t, FROZEN) for t in entries]
    m = _metrics(ps)
    return {"surface": surface, "label": label, "year": year,
            "n": m["n"], "brier": m["brier"],
            "fav_win_rate": m["fav_win_rate"],
            "mean_p_fav": m["mean_p_fav"],
            "gap": round(m["fav_win_rate"] - m["mean_p_fav"], 6),
            "ece_fav": _ece_fav(ps)}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data = _collect_surface_year(rows)
    cells, drifts, pooled = [], {}, []
    for surface, label in SURFACES:
        srows = [_cell(surface, label, y, data[(surface, y)])
                 for y in range(2018, 2027)
                 if data[(surface, y)]]
        cells.extend(srows)
        complete = [r for r in srows if r["year"] <= 2025]
        drifts[surface] = drift(complete)
        for period, years in (("validación 2018-2021",
                               range(2018, 2022)),
                              ("test 2022-2026",
                               range(2022, 2027))):
            entries = [t for y in years
                       for t in data[(surface, y)]]
            ps = [grand_prob(*t, FROZEN) for t in entries]
            m = _metrics(ps)
            pooled.append({
                "surface": surface, "label": label,
                "period": period, "n": m["n"],
                "brier": m["brier"],
                "fav_win_rate": m["fav_win_rate"],
                "mean_p_fav": m["mean_p_fav"],
                "gap": round(m["fav_win_rate"]
                             - m["mean_p_fav"], 6)})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": cells, "drifts": drifts, "pooled": pooled}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(caché repo hermaño)",
        "license": "CC BY-NC-SA 4.0",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "rows": data["rows"], "drifts": data["drifts"],
        "pooled": data["pooled"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=2):
    """Superficie real (0 dura, 1 arcilla, 2 hierba)."""
    if not REAL.get("rows"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(SURFACES):
        raise ValueError("superficie fuera de la tabla")
    surface, label = SURFACES[index]
    return {"index": index, "surface": surface, "label": label,
            "rows": [r for r in REAL["rows"]
                     if r["surface"] == surface],
            "all_rows": REAL["rows"],
            "drift": REAL["drifts"][surface],
            "drifts": REAL["drifts"],
            "pooled": [r for r in REAL["pooled"]
                       if r["surface"] == surface],
            "all_pooled": REAL["pooled"]}
