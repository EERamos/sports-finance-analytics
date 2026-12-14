"""Multiplicador por margen de victoria del Elo (ola 17), real.

La ola 15 eligió K=24 fuera de muestra y la 16 añadió decaimiento
por inactividad (vida media H=8 años). Quedaba la tercera perilla
clásica del diseño Elo: que ganar 2-0 mueva más el rating que
ganar 2-1. Aquí se prueba sobre la misma caché ATP del repo
hermano (solo lectura): Jeff Sackmann / Tennis Abstract vía espejo
Aneeshers/tennis-sackmann-archive, CC BY-NC-SA 4.0, 2015-2026,
corte 2026-05-25, 31.860 partidos, mismas convenciones que las
olas 15-16 (inicio 1500, K=24, decaimiento H=8, predicción antes
de actualizar, puntuado solo con ambos con 10+ previos).

Diseño declarado antes de mirar el test: multiplicador que
conserva la media, m = 1 + alfa*(d - 1,80), donde d es el margen
de sets (sets ganados menos perdidos: 1, 2 o 3) y 1,80 es el
margen medio pre-2018 redondeado (1,804 en 8.447 partidos
completados). Centrar importa: un multiplicador sin centrar
(m = 1 + alfa*(d-1)) infla el K efectivo, y K ya fue afinado en
la ola 15, confundiría margen con tasa de aprendizaje. Con el
centrado, alfa redistribuye la actualización entre partidos
cerrados y palizas sin cambiar su tamaño medio. Partidos
incompletos (retiros, 952 con marcador no parseable como sets
completados) reciben m=1 neutro y cuentan igual que en las olas
15-16. alfa se elige en validación 2018-2021 (n=8.465) y se
confirma en test 2022-2026 (n=11.305).

Titular: el margen sí informa. La validación elige alfa=0,4
(m = 0,68 si d=1; 1,08 si d=2; 1,48 si d=3; Brier 0,21757) y el
test confirma: 0,21717 contra 0,21771 del K=24+decaimiento sin
margen (+0,00054, del orden de la ganancia del decaimiento en la
ola 16). alfa=0,5 empata en test (0,21717) pero no se elige ahí:
se elige en validación. Sensibilidades declaradas: el
multiplicador sin centrar con alfa=0,3 rinde peor en test
(0,21765) porque infla K; sin decaimiento, alfa=0,4 da 0,21853
(el margen no sustituye al decaimiento); K=32 con alfa=0,4 da
0,21777, sin superar a K=24. Límites: margen de sets, no de
juegos (un 7-6 7-6 y un 6-0 6-0 cuentan igual); Elo general sin
superficie; tourney_date es el inicio del torneo. Regenerable:
python3 -m crossover --export-mov docs/data/elo_mov.json
"""
import collections
import json
import math
import os
import re

from .rating_decay import DEFAULT_CACHE, _load, _ordinal

K_FIXED = 24
HALF_LIFE = 8
CENTER = 1.80
ALPHA_GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8)

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-mov docs/data/elo_mov.json
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "k": 24,
    "half_life_years": 8,
    "center": 1.80,
    "incomplete": 952,
    "validation": {"period": "2018-2021", "n": 8465},
    "test": {"period": "2022-2026", "n": 11305},
    "rows": [
        {'alpha': 0.0, 'val_brier': 0.2181, 'val_log_loss': 0.62406, 'test_brier': 0.21771, 'test_log_loss': 0.6238, 'test_accuracy': 0.6419},
        {'alpha': 0.1, 'val_brier': 0.21786, 'val_log_loss': 0.6235, 'test_brier': 0.21749, 'test_log_loss': 0.6233, 'test_accuracy': 0.6431},
        {'alpha': 0.2, 'val_brier': 0.2177, 'val_log_loss': 0.62309, 'test_brier': 0.21732, 'test_log_loss': 0.62293, 'test_accuracy': 0.6432},
        {'alpha': 0.3, 'val_brier': 0.2176, 'val_log_loss': 0.62285, 'test_brier': 0.21722, 'test_log_loss': 0.6227, 'test_accuracy': 0.6441},
        {'alpha': 0.4, 'val_brier': 0.21757, 'val_log_loss': 0.62276, 'test_brier': 0.21717, 'test_log_loss': 0.62261, 'test_accuracy': 0.6456},
        {'alpha': 0.5, 'val_brier': 0.21761, 'val_log_loss': 0.62284, 'test_brier': 0.21717, 'test_log_loss': 0.62267, 'test_accuracy': 0.6464},
        {'alpha': 0.6, 'val_brier': 0.21771, 'val_log_loss': 0.62309, 'test_brier': 0.21724, 'test_log_loss': 0.62287, 'test_accuracy': 0.6468},
        {'alpha': 0.8, 'val_brier': 0.21812, 'val_log_loss': 0.6241, 'test_brier': 0.21756, 'test_log_loss': 0.62373, 'test_accuracy': 0.6456},
    ],
    "sensitivity": [
        {'label': 'sin centrar alfa=0,3', 'val_brier': 0.21767, 'test_brier': 0.21765},
        {'label': 'sin decaimiento alfa=0,4', 'val_brier': 0.2184, 'test_brier': 0.21853},
        {'label': 'K=32 alfa=0,4', 'val_brier': 0.21777, 'test_brier': 0.21777},
    ],
}


def set_margin(score):
    """Margen de sets del ganador, o None si no completó (retiro)."""
    ws = ls = 0
    for tok in (score or "").split():
        m = re.match(r"^(\d+)-(\d+)", tok)
        if not m:
            return None
        a, b = int(m.group(1)), int(m.group(2))
        if a > b:
            ws += 1
        elif b > a:
            ls += 1
        else:
            return None
    return ws - ls if ws > ls else None


def multiplier(alpha, margin, center=CENTER):
    """m = 1 + alfa*(d - centro); incompleto (None) -> 1 neutro."""
    if margin is None:
        return 1.0
    return 1.0 + alpha * (margin - center)


def _score(rows, alpha, k=K_FIXED, half_life=HALF_LIFE, center=CENTER):
    elo, last = {}, {}
    played = collections.Counter()
    agg = {"val": [0.0, 0.0, 0, 0], "test": [0.0, 0.0, 0, 0]}
    for r in rows:
        t = _ordinal(r["tourney_date"])
        for pid in (r["winner_id"], r["loser_id"]):
            if pid in elo and half_life:
                days = max(0, t - last[pid])
                elo[pid] = 1500.0 + (elo[pid] - 1500.0) * \
                    0.5 ** (days / (365.25 * half_life))
            last[pid] = t
        w, l = r["winner_id"], r["loser_id"]
        ew, el = elo.get(w, 1500.0), elo.get(l, 1500.0)
        p = 1.0 / (1.0 + 10.0 ** (-(ew - el) / 400.0))
        period = "val" if "20180101" <= r["tourney_date"] < "20220101" \
            else "test" if r["tourney_date"] >= "20220101" else None
        if period and played[w] >= 10 and played[l] >= 10:
            a = agg[period]
            a[0] += (p - 1.0) ** 2
            a[1] += -math.log(max(p, 1e-12))
            a[2] += 1
            a[3] += p > 0.5
        m = multiplier(alpha, r["_margin"], center)
        elo[w] = ew + k * m * (1.0 - p)
        elo[l] = el - k * m * (1.0 - p)
        played[w] += 1
        played[l] += 1
    out = {}
    for name, a in agg.items():
        out[name] = {"n": a[2], "brier": round(a[0] / a[2], 5),
                     "log_loss": round(a[1] / a[2], 5),
                     "accuracy": round(a[3] / a[2], 4)}
    return out


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    incomplete = sum(1 for r in rows if r["_margin"] is None)
    table = []
    for alpha in ALPHA_GRID:
        s = _score(rows, alpha)
        table.append({"alpha": alpha,
                      "val_brier": s["val"]["brier"],
                      "val_log_loss": s["val"]["log_loss"],
                      "test_brier": s["test"]["brier"],
                      "test_log_loss": s["test"]["log_loss"],
                      "test_accuracy": s["test"]["accuracy"]})
    sens = []
    for label, kw in (("sin centrar alfa=0,3",
                       dict(alpha=0.3, center=1.0)),
                      ("sin decaimiento alfa=0,4",
                       dict(alpha=0.4, half_life=None)),
                      ("K=32 alfa=0,4", dict(alpha=0.4, k=32))):
        s = _score(rows, **kw)
        sens.append({"label": label,
                     "val_brier": s["val"]["brier"],
                     "test_brier": s["test"]["brier"]})
    return {"matches": len(rows), "incomplete": incomplete,
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": table, "sensitivity": sens}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({"matches": data["matches"],
                    "incomplete": data["incomplete"],
                    "cutoff": f"{data['cutoff'][:4]}-"
                              f"{data['cutoff'][4:6]}-"
                              f"{data['cutoff'][6:]}",
                    "rows": data["rows"],
                    "sensitivity": data["sensitivity"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(alpha=0.4):
    """Fila de la tabla real para un alfa + óptimos y multiplicadores."""
    rows = REAL["rows"]
    by_alpha = {r["alpha"]: r for r in rows}
    if alpha not in by_alpha:
        raise ValueError(f"alfa fuera de la rejilla {ALPHA_GRID}")
    best_val = min(rows, key=lambda r: r["val_brier"])
    best_test = min(rows, key=lambda r: r["test_brier"])
    return {"alpha": alpha, "row": by_alpha[alpha],
            "plain": by_alpha[0.0],
            "best_validation": best_val, "best_test": best_test,
            "test_gain_vs_plain": by_alpha[0.0]["test_brier"]
            - by_alpha[alpha]["test_brier"],
            "multipliers": {d: multiplier(alpha, d)
                            for d in (1, 2, 3)}}
