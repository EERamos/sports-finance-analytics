"""Diseñar el rating: el factor K óptimo (ola 15), datos reales.

K es la tasa de aprendizaje del Elo: cuánto se mueve el rating tras
cada partido. K chico = rating estable y lento; K grande = rating
nervioso que persigue el ruido. ¿Cuál predice mejor fuera de muestra?
Replay walk-forward sobre la caché ATP del repo hermano (solo
lectura): Jeff Sackmann / Tennis Abstract vía espejo
Aneeshers/tennis-sackmann-archive, CC BY-NC-SA 4.0 (atribución, no
comercial, compartir igual), 2015-2026, corte 2026-05-25, 31.860
partidos (walkovers fuera, retiros cuentan, orden tourney_date /
tourney_id / match_num, inicio 1500, como la ola 4). Para cada K se
predice antes de actualizar; se puntúa solo con ambos jugadores con
10+ partidos previos. K se elige en validación 2018-2021
(n=8.465) y se confirma en test 2022-2026 (n=11.305) sin tocarlo:
eso es fuera de muestra de verdad, no el óptimo ex post del test.

Titular: la curva de Brier es plana entre K=18 y K=28; el óptimo de
validación es K=24 (Brier 0,21848) y en test da 0,21855, contra
0,21927 del K=32 clásico del repo hermano y 0,22086 de K=8. Ganancia
pequeña y honesta: ~0,0007 de Brier. K=64 ya castiga (0,22414 en
test): perseguir cada resultado es sobreajustar con otro nombre.
Límites: Elo general sin superficie (la especialización es pieza del
repo hermano), K constante (sin decaimiento por inactividad ni K
decreciente con partidos, cf. RD ola 13), y tourney_date es el
inicio del torneo, no la fecha exacta del partido.
"""
import collections
import csv
import glob
import json
import math
import os

K_GRID = (8, 12, 16, 18, 20, 22, 24, 26, 28, 32, 40, 48, 64)
DEFAULT_CACHE = os.path.join(os.path.dirname(__file__), "..", "..",
                             "sports-analytics", "tennis", "cache")

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-k docs/data/k_factor.json
# (validación 2018-2021 para elegir, test 2022-2026 para confirmar).
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "validation": {"period": "2018-2021", "n": 8465},
    "test": {"period": "2022-2026", "n": 11305},
    "rows": [
        {'k': 8, 'val_brier': 0.22224, 'val_log_loss': 0.63385, 'val_accuracy': 0.6308, 'test_brier': 0.22087, 'test_log_loss': 0.63107, 'test_accuracy': 0.6349},
        {'k': 12, 'val_brier': 0.22009, 'val_log_loss': 0.62871, 'val_accuracy': 0.6338, 'test_brier': 0.21914, 'test_log_loss': 0.62707, 'test_accuracy': 0.6372},
        {'k': 16, 'val_brier': 0.21907, 'val_log_loss': 0.62625, 'val_accuracy': 0.6383, 'test_brier': 0.21852, 'test_log_loss': 0.62569, 'test_accuracy': 0.6385},
        {'k': 18, 'val_brier': 0.21879, 'val_log_loss': 0.62558, 'val_accuracy': 0.6398, 'test_brier': 0.21842, 'test_log_loss': 0.62551, 'test_accuracy': 0.6392},
        {'k': 20, 'val_brier': 0.21861, 'val_log_loss': 0.62516, 'val_accuracy': 0.6406, 'test_brier': 0.2184, 'test_log_loss': 0.62554, 'test_accuracy': 0.6405},
        {'k': 22, 'val_brier': 0.21851, 'val_log_loss': 0.62494, 'val_accuracy': 0.6415, 'test_brier': 0.21845, 'test_log_loss': 0.62574, 'test_accuracy': 0.6407},
        {'k': 24, 'val_brier': 0.21848, 'val_log_loss': 0.62488, 'val_accuracy': 0.6425, 'test_brier': 0.21855, 'test_log_loss': 0.62606, 'test_accuracy': 0.6414},
        {'k': 26, 'val_brier': 0.2185, 'val_log_loss': 0.62496, 'val_accuracy': 0.6415, 'test_brier': 0.21869, 'test_log_loss': 0.62649, 'test_accuracy': 0.6413},
        {'k': 28, 'val_brier': 0.21856, 'val_log_loss': 0.62516, 'val_accuracy': 0.6409, 'test_brier': 0.21886, 'test_log_loss': 0.627, 'test_accuracy': 0.6418},
        {'k': 32, 'val_brier': 0.21879, 'val_log_loss': 0.62583, 'val_accuracy': 0.6412, 'test_brier': 0.21927, 'test_log_loss': 0.6282, 'test_accuracy': 0.641},
        {'k': 40, 'val_brier': 0.21958, 'val_log_loss': 0.62802, 'val_accuracy': 0.6429, 'test_brier': 0.22029, 'test_log_loss': 0.63118, 'test_accuracy': 0.6413},
        {'k': 48, 'val_brier': 0.22066, 'val_log_loss': 0.63102, 'val_accuracy': 0.6405, 'test_brier': 0.22147, 'test_log_loss': 0.63468, 'test_accuracy': 0.642},
        {'k': 64, 'val_brier': 0.22334, 'val_log_loss': 0.63868, 'val_accuracy': 0.635, 'test_brier': 0.22413, 'test_log_loss': 0.64282, 'test_accuracy': 0.6447},
    ],
}


def _load(cache_dir):
    rows = []
    for path in sorted(glob.glob(os.path.join(
            cache_dir, "atp_matches_*.csv"))):
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                score = (r["score"] or "").upper()
                if "W/O" in score or "DEF" in score:
                    continue
                if not r["winner_id"] or not r["loser_id"]:
                    continue
                rows.append(r)
    rows.sort(key=lambda r: (r["tourney_date"], r["tourney_id"],
                             int(r["match_num"] or 0)))
    return rows


def _score_k(rows, k, lo, hi):
    elo = {}
    played = collections.Counter()
    brier = log_loss = correct = n = 0
    for r in rows:
        w, l = r["winner_id"], r["loser_id"]
        ew, el = elo.get(w, 1500.0), elo.get(l, 1500.0)
        p = 1.0 / (1.0 + 10.0 ** (-(ew - el) / 400.0))
        if lo <= r["tourney_date"] < hi \
                and played[w] >= 10 and played[l] >= 10:
            brier += (p - 1.0) ** 2
            log_loss += -math.log(max(p, 1e-12))
            correct += p > 0.5
            n += 1
        elo[w] = ew + k * (1.0 - p)
        elo[l] = el - k * (1.0 - p)
        played[w] += 1
        played[l] += 1
    return {"n": n, "brier": round(brier / n, 5),
            "log_loss": round(log_loss / n, 5),
            "accuracy": round(correct / n, 4)}


def compute(cache_dir=DEFAULT_CACHE):
    """Replay completo por K; devuelve la tabla validación/test."""
    rows = _load(cache_dir)
    out = []
    for k in K_GRID:
        val = _score_k(rows, k, "20180101", "20220101")
        test = _score_k(rows, k, "20220101", "99999999")
        out.append({"k": k,
                    "val_brier": val["brier"],
                    "val_log_loss": val["log_loss"],
                    "val_accuracy": val["accuracy"],
                    "test_brier": test["brier"],
                    "test_log_loss": test["log_loss"],
                    "test_accuracy": test["accuracy"]})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "validation_n": val["n"], "test_n": test["n"],
            "rows": out}


def export_from_sibling(cache_dir, out_path):
    """Regenera docs/data/k_factor.json desde la caché (solo lectura)."""
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({"matches": data["matches"],
                    "cutoff": f"{data['cutoff'][:4]}-"
                              f"{data['cutoff'][4:6]}-"
                              f"{data['cutoff'][6:]}",
                    "validation": {"period": "2018-2021",
                                   "n": data["validation_n"]},
                    "test": {"period": "2022-2026",
                             "n": data["test_n"]},
                    "rows": data["rows"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(k=24):
    """Fila de la tabla real para un K de la rejilla + óptimos."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    by_k = {r["k"]: r for r in rows}
    if k not in by_k:
        raise ValueError(f"K fuera de la rejilla {K_GRID}")
    best_val = min(rows, key=lambda r: r["val_brier"])
    best_test = min(rows, key=lambda r: r["test_brier"])
    return {"k": k, "row": by_k[k], "k32": by_k[32],
            "best_validation": best_val, "best_test": best_test,
            "test_gain_vs_k32": by_k[32]["test_brier"]
            - by_k[k]["test_brier"]}
