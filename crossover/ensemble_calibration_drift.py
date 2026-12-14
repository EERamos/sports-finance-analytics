"""Calibración del ensamble por año: prueba de deriva (ola 36), real.

La ola 28 preguntó si los PESOS optimos se mueven por año y
la 26 recalibró con una temperatura global a=1,15. Pregunta
distinta: ¿la CALIBRACION del ensamble congelado (pesos
0,50/0,05/0,45, sin recalibrar) deriva con el calendario?
Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, caché
hermana, corte 2026-05-25, 31.860 partidos). Por año
2018-2026 (2026 parcial): n, Brier, log-loss, tasa del
favorito contra p media del favorito (brecha de calibración
= gana mas de lo predicho si es positiva), ECE del favorito
(10 tramos) y la a óptima in-sample de ese año (rejilla
declarada de la ola 26, descriptiva). Deriva = regresion de
la brecha contra el año en años completos 2018-2025, con
error estandar y t; 2026 parcial se muestra pero no entra
en la regresion titular.

Titular honesto: la brecha es positiva los nueve años (el
favorito gana mas de lo que el ensamble crudo predice:
+0,39 a +2,82 pp), con pico en 2020-2022, pero la deriva
es -0,088 pp/año (EE 0,152, t=-0,58, r=-0,23): no hay
tendencia distinguible de cero, hay un nivel. Agrupado:
validación 2018-2021 brecha +1,38 pp (n=8.445), test
2022-2026 +0,89 pp (n=11.287). La a óptima anual vive en
1,05-1,23 sin deriva visible: recalibrar una vez (ola 26)
sigue siendo la respuesta, no perseguir el calendario.
Declarado: 2020 es año corto (n=1.194, calendario roto),
la brecha del favorito resume la calibración en un numero
(el ECE por año va de 1,05 a 2,86 pp), regresion con 8
puntos anuales no ponderados en el titular (ponderada por
n: -0,058 pp/año, misma conclusion).
Regenerable: python3 -m crossover --export-calibration-drift
docs/data/ensemble_calibration_drift.json
"""
import json
import math

from .elo_mov import set_margin
from .ensemble_format_gap import _metrics, choose_a, recalibrate
from .ensemble_weights_by_year import FROZEN, _collect_by_year
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-calibration-drift.
REAL = {'a_range': [1.05, 1.23],
 'cutoff': '2026-05-25',
 'drift': {'mean_gap': 0.012275,
           'n_years': 8,
           'r': -0.2288,
           'se_pp': 0.152174,
           'slope_pp_per_year': -0.087619,
           't': -0.5758,
           'weighted_mean_gap': 0.011057,
           'weighted_slope_pp_per_year': -0.058343,
           'years': '2018-2025'},
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'pooled': [{'a_opt': 1.15,
             'brier': 0.214015,
             'fav_win_rate': 0.6533,
             'gap': 0.0138,
             'log_loss': 0.61513,
             'mean_p_fav': 0.6395,
             'n': 8445,
             'period': 'validación 2018-2021'},
            {'a_opt': 1.12,
             'brier': 0.213849,
             'fav_win_rate': 0.6522,
             'gap': 0.0089,
             'log_loss': 0.615323,
             'mean_p_fav': 0.6433,
             'n': 11287,
             'period': 'test 2022-2026'}],
 'rows': [{'a_opt': 1.1,
           'brier': 0.21608,
           'brier_a': 0.215969,
           'ece_fav': 0.012022,
           'fav_win_rate': 0.6446,
           'gap': 0.005,
           'log_loss': 0.619831,
           'mean_p_fav': 0.6396,
           'n': 2518,
           'year': 2018},
          {'a_opt': 1.11,
           'brier': 0.216483,
           'brier_a': 0.216284,
           'ece_fav': 0.017467,
           'fav_win_rate': 0.6447,
           'gap': 0.0078,
           'log_loss': 0.621093,
           'mean_p_fav': 0.6369,
           'n': 2398,
           'year': 2019},
          {'a_opt': 1.23,
           'brier': 0.208838,
           'brier_a': 0.208247,
           'ece_fav': 0.028646,
           'fav_win_rate': 0.6725,
           'gap': 0.0282,
           'log_loss': 0.603069,
           'mean_p_fav': 0.6443,
           'n': 1194,
           'year': 2020},
          {'a_opt': 1.19,
           'brier': 0.211902,
           'brier_a': 0.211484,
           'ece_fav': 0.022033,
           'fav_win_rate': 0.6617,
           'gap': 0.0221,
           'log_loss': 0.610106,
           'mean_p_fav': 0.6396,
           'n': 2335,
           'year': 2021},
          {'a_opt': 1.22,
           'brier': 0.210756,
           'brier_a': 0.209942,
           'ece_fav': 0.028127,
           'fav_win_rate': 0.6596,
           'gap': 0.0189,
           'log_loss': 0.60891,
           'mean_p_fav': 0.6407,
           'n': 2515,
           'year': 2022},
          {'a_opt': 1.09,
           'brier': 0.215404,
           'brier_a': 0.215279,
           'ece_fav': 0.012078,
           'fav_win_rate': 0.6468,
           'gap': 0.0039,
           'log_loss': 0.619004,
           'mean_p_fav': 0.6429,
           'n': 2463,
           'year': 2023},
          {'a_opt': 1.14,
           'brier': 0.212358,
           'brier_a': 0.212107,
           'ece_fav': 0.01912,
           'fav_win_rate': 0.6491,
           'gap': 0.0048,
           'log_loss': 0.611703,
           'mean_p_fav': 0.6443,
           'n': 2662,
           'year': 2024},
          {'a_opt': 1.05,
           'brier': 0.216521,
           'brier_a': 0.216502,
           'ece_fav': 0.010544,
           'fav_win_rate': 0.6512,
           'gap': 0.0075,
           'log_loss': 0.620738,
           'mean_p_fav': 0.6437,
           'n': 2428,
           'year': 2025},
          {'a_opt': 1.07,
           'brier': 0.21502,
           'brier_a': 0.214925,
           'ece_fav': 0.016865,
           'fav_win_rate': 0.6563,
           'gap': 0.0095,
           'log_loss': 0.61824,
           'mean_p_fav': 0.6468,
           'n': 1219,
           'year': 2026}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermaño)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _ece_fav(ps):
    """ECE del favorito: 10 tramos de p_fav, |predicho-ganado|."""
    bins = {}
    for p in ps:
        pf = max(p, 1.0 - p)
        yf = 1.0 if p >= 0.5 else 0.0
        bins.setdefault(min(9, int(pf * 10)), []).append((pf, yf))
    return round(sum(
        len(v) / len(ps) * abs(
            sum(x for x, _ in v) / len(v)
            - sum(z for _, z in v) / len(v))
        for v in bins.values()), 6)


def _year_row(year, entries):
    ps = [grand_prob(*t, FROZEN) for t in entries]
    m = _metrics(ps)
    a = choose_a(ps)
    return {"year": year, "n": m["n"], "brier": m["brier"],
            "log_loss": m["log_loss"],
            "fav_win_rate": m["fav_win_rate"],
            "mean_p_fav": m["mean_p_fav"],
            "gap": round(m["fav_win_rate"] - m["mean_p_fav"], 6),
            "ece_fav": _ece_fav(ps), "a_opt": a,
            "brier_a": _metrics(
                [recalibrate(p, a) for p in ps])["brier"]}


def drift(rows):
    """Regresion brecha~año (años completos) + version ponderada."""
    xs = [r["year"] for r in rows]
    ys = [r["gap"] for r in rows]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    slope = sxy / sxx
    resid = [y - (my + slope * (x - mx)) for x, y in zip(xs, ys)]
    se = math.sqrt(sum(e * e for e in resid) / (n - 2) / sxx)
    ws = [r["n"] for r in rows]
    total_w = sum(ws)
    mxw = sum(w * x for w, x in zip(ws, xs)) / total_w
    myw = sum(w * y for w, y in zip(ws, ys)) / total_w
    slope_w = (sum(w * (x - mxw) * (y - myw)
                   for w, x, y in zip(ws, xs, ys))
               / sum(w * (x - mxw) ** 2 for w, x in zip(ws, xs)))
    return {"years": f"{xs[0]}-{xs[-1]}", "n_years": n,
            "slope_pp_per_year": round(slope * 100, 6),
            "se_pp": round(se * 100, 6),
            "t": round(slope / se, 4) if se else 0.0,
            "r": round(sxy / math.sqrt(sxx * syy), 4),
            "mean_gap": round(my, 6),
            "weighted_slope_pp_per_year": round(slope_w * 100, 6),
            "weighted_mean_gap": round(myw, 6)}


def compute(caché_dir=DEFAULT_CACHE):
    rows = _load(caché_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _missing, _serve = _collect_by_year(rows)
    years = [_year_row(y, data[y]) for y in sorted(data)]
    pooled = []
    for label, sel in (("validación 2018-2021", range(2018, 2022)),
                       ("test 2022-2026", range(2022, 2027))):
        ps = [grand_prob(*t, FROZEN) for y in sel for t in data[y]]
        m = _metrics(ps)
        pooled.append({"period": label, "n": m["n"],
                       "brier": m["brier"],
                       "log_loss": m["log_loss"],
                       "fav_win_rate": m["fav_win_rate"],
                       "mean_p_fav": m["mean_p_fav"],
                       "gap": round(m["fav_win_rate"]
                                    - m["mean_p_fav"], 6),
                       "a_opt": choose_a(ps)})
    complete = [r for r in years if r["year"] <= 2025]
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": years, "pooled": pooled,
            "drift": drift(complete),
            "a_range": [min(r["a_opt"] for r in years),
                        max(r["a_opt"] for r in years)]}


def export_from_sibling(caché_dir, out_path):
    data = compute(caché_dir)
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
        "rows": data["rows"], "pooled": data["pooled"],
        "drift": data["drift"], "a_range": data["a_range"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=8):
    """Fila real por año (0-8; 8=2026 parcial) + deriva."""
    rows = REAL.get("rows", [])
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("año fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "pooled": REAL["pooled"], "drift": REAL["drift"],
            "a_range": REAL["a_range"]}
