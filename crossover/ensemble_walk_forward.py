"""Re-pesar walk-forward contra pesos congelados (ola 29), real.

La ola 28 mostró que el óptimo in-sample anual baila; la
pregunta honesta es si re-pesar con ventana expansiva
(entrenar solo con años anteriores, evaluar el año siguiente)
bate a los pesos congelados de la ola 22 (0,50/0,05/0,45,
elegidos en validación 2018-2021) fuera de muestra. Misma
muestra común ATP y parámetros internos heredados
(Sackmann CC BY-NC-SA 4.0, caché hermana, corte 2026-05-25,
31.860 partidos); triple re-elegido en la rejilla del simplex
paso 0,05 minimizando el Brier de todos los años previos.

Titular: no bate. En 2019-2026 (n=17.214) el Brier agrupado
walk-forward es 0,213633 contra 0,213604 congelado, ganancia
-0,000029 (log-loss -0,000041): nunca gana un año, empata en
cinco y pierde en tres (2019, 2021, 2023, los únicos años en
que el triple expansivo difiere del congelado). Declarado:
2019-2021 favorece al congelado, que se eligió mirando esos
años; en el tramo limpio 2022-2026 (n=11.287) la ganancia
sigue negativa (-0,000015 de Brier): la ventana expansiva
re-deriva el triple congelado salvo en 2023, donde el
desvío cuesta -0,000068. Re-pesar persigue ruido (ola 28) y aquí se
comprueba fuera de muestra. Sin intervalos: la diferencia es
cero o negativa, no hace falta un IC para no recomendarlo.
Regenerable: python3 -m crossover --export-walk-forward
docs/data/ensemble_walk_forward.json
"""
import json
import math

from .ensemble_weights_by_year import FROZEN, _collect_by_year
from .elo_mov import set_margin
from .grand_ensemble import grand_prob, simplex_grid
from .rating_decay import DEFAULT_CACHE, _load

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-walk-forward.
REAL = {'cutoff': '2026-05-25',
 'frozen_weights': {'elo': 0.5, 'rank': 0.05,
                    'serve_return': 0.45},
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'pooled': {'brier_frozen': 0.213604,
            'brier_walk_forward': 0.213633,
            'gain_brier': -2.9e-05,
            'gain_log_loss': -4.1e-05,
            'log_loss_frozen': 0.614569,
            'log_loss_walk_forward': 0.614611,
            'n': 17214, 'years': '2019-2026'},
 'pooled_clean': {'brier_frozen': 0.213849,
                  'brier_walk_forward': 0.213864,
                  'gain_brier': -1.5e-05,
                  'gain_log_loss': -1.8e-05,
                  'log_loss_frozen': 0.615323,
                  'log_loss_walk_forward': 0.615341,
                  'n': 11287, 'years': '2022-2026'},
 'rows': [{'brier_frozen': 0.21648,
           'brier_walk_forward': 0.2166,
           'gain_brier': -0.000115,
           'gain_log_loss': -0.00022,
           'n': 2398, 'train_n': 2518,
           'weights': {'elo': 0.5, 'rank': 0.1,
                       'serve_return': 0.4},
           'year': 2019},
          {'brier_frozen': 0.20884,
           'brier_walk_forward': 0.20884,
           'gain_brier': 0.0, 'gain_log_loss': 0.0,
           'n': 1194, 'train_n': 4916,
           'weights': {'elo': 0.5, 'rank': 0.05,
                       'serve_return': 0.45},
           'year': 2020},
          {'brier_frozen': 0.2119,
           'brier_walk_forward': 0.21193,
           'gain_brier': -2.3e-05,
           'gain_log_loss': 6e-06,
           'n': 2335, 'train_n': 6110,
           'weights': {'elo': 0.55, 'rank': 0.0,
                       'serve_return': 0.45},
           'year': 2021},
          {'brier_frozen': 0.21076,
           'brier_walk_forward': 0.21076,
           'gain_brier': 0.0, 'gain_log_loss': 0.0,
           'n': 2515, 'train_n': 8445,
           'weights': {'elo': 0.5, 'rank': 0.05,
                       'serve_return': 0.45},
           'year': 2022},
          {'brier_frozen': 0.2154,
           'brier_walk_forward': 0.21547,
           'gain_brier': -6.8e-05,
           'gain_log_loss': -8.1e-05,
           'n': 2463, 'train_n': 10960,
           'weights': {'elo': 0.55, 'rank': 0.0,
                       'serve_return': 0.45},
           'year': 2023},
          {'brier_frozen': 0.21236,
           'brier_walk_forward': 0.21236,
           'gain_brier': 0.0, 'gain_log_loss': 0.0,
           'n': 2662, 'train_n': 13423,
           'weights': {'elo': 0.5, 'rank': 0.05,
                       'serve_return': 0.45},
           'year': 2024},
          {'brier_frozen': 0.21652,
           'brier_walk_forward': 0.21652,
           'gain_brier': 0.0, 'gain_log_loss': 0.0,
           'n': 2428, 'train_n': 16085,
           'weights': {'elo': 0.5, 'rank': 0.05,
                       'serve_return': 0.45},
           'year': 2025},
          {'brier_frozen': 0.21502,
           'brier_walk_forward': 0.21502,
           'gain_brier': 0.0, 'gain_log_loss': 0.0,
           'n': 1219, 'train_n': 18513,
           'weights': {'elo': 0.5, 'rank': 0.05,
                       'serve_return': 0.45},
           'year': 2026}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)'}


def _scores(entries, weights):
    """Brier y log-loss medios (el ganador es el resultado 1)."""
    brier = log_loss = 0.0
    for triple in entries:
        p = min(max(grand_prob(*triple, weights), 1e-12),
                1.0 - 1e-12)
        brier += (p - 1.0) ** 2
        log_loss += -math.log(p)
    n = len(entries)
    return brier / n, log_loss / n


def _best_weights(train):
    """Óptimo Brier en rejilla vía momentos: E[(w·x-1)^2]."""
    n = len(train)
    mean = [sum(t[i] for t in train) / n for i in range(3)]
    second = [[sum(t[i] * t[j] for t in train) / n
               for j in range(3)] for i in range(3)]

    def brier(w):
        quad = sum(w[i] * w[j] * second[i][j]
                   for i in range(3) for j in range(3))
        return quad - 2.0 * sum(w[i] * mean[i]
                                for i in range(3)) + 1.0

    return min(simplex_grid(), key=brier)


def walk_forward_rows(data):
    """Ventana expansiva: entrenar < año, evaluar ese año."""
    years = sorted(data)
    rows = []
    for year in years[1:]:
        train = [t for y in years if y < year for t in data[y]]
        weights = _best_weights(train)
        b_wf, l_wf = _scores(data[year], weights)
        b_fr, l_fr = _scores(data[year], FROZEN)
        rows.append({
            "year": year, "train_n": len(train),
            "n": len(data[year]),
            "weights": {"elo": weights[0], "rank": weights[1],
                        "serve_return": weights[2]},
            "brier_walk_forward": round(b_wf, 5),
            "brier_frozen": round(b_fr, 5),
            "gain_brier": round(b_fr - b_wf, 6),
            "gain_log_loss": round(l_fr - l_wf, 6),
            "_b_wf": b_wf, "_b_fr": b_fr,
            "_l_wf": l_wf, "_l_fr": l_fr})
    return rows


def _pooled(rows, first_year):
    sel = [r for r in rows if r["year"] >= first_year]
    n = sum(r["n"] for r in sel)

    def avg(key):
        return sum(r["n"] * r[key] for r in sel) / n

    return {"years": f"{first_year}-{sel[-1]['year']}", "n": n,
            "brier_walk_forward": round(avg("_b_wf"), 6),
            "brier_frozen": round(avg("_b_fr"), 6),
            "gain_brier": round(avg("_b_fr") - avg("_b_wf"), 6),
            "log_loss_walk_forward": round(avg("_l_wf"), 6),
            "log_loss_frozen": round(avg("_l_fr"), 6),
            "gain_log_loss": round(avg("_l_fr") - avg("_l_wf"), 6)}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_by_year(rows)
    wf = walk_forward_rows(data)
    pooled = _pooled(wf, wf[0]["year"])
    clean = _pooled(wf, 2022)
    for r in wf:
        for key in ("_b_wf", "_b_fr", "_l_wf", "_l_fr"):
            del r[key]
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": wf, "pooled": pooled, "pooled_clean": clean}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "rows": data["rows"], "pooled": data["pooled"],
        "pooled_clean": data["pooled_clean"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Fila real por año + agrupados (todo y tramo limpio)."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("año fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "frozen": {"elo": FROZEN[0], "rank": FROZEN[1],
                       "serve_return": FROZEN[2]},
            "pooled": REAL["pooled"],
            "pooled_clean": REAL["pooled_clean"],
            "wins": sum(1 for r in rows if r["gain_brier"] > 0),
            "ties": sum(1 for r in rows if r["gain_brier"] == 0),
            "losses": sum(1 for r in rows if r["gain_brier"] < 0)}
