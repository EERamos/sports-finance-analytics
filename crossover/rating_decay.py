"""Decaimiento del rating por inactividad (ola 16), datos reales.

La ola 15 eligió K=24 fuera de muestra y dejó declarado el límite:
K constante, sin decaimiento. Aquí se prueba: antes de cada partido,
el Elo de cada jugador revierte hacia 1500 según los días desde su
último partido, elo = 1500 + (elo-1500)*0,5^(días/(365,25*H)), con
vida media H en años (H=infinito es no decaer). Replay walk-forward
sobre la caché ATP del repo hermano (solo lectura): Jeff Sackmann /
Tennis Abstract vía espejo Aneeshers/tennis-sackmann-archive,
CC BY-NC-SA 4.0, 2015-2026, corte 2026-05-25, 31.860 partidos,
mismas convenciones que las olas 4 y 15 (inicio 1500, K=24 fijo de
la ola 15, predicción antes de actualizar, puntuado solo con ambos
con 10+ previos). H se elige en validación 2018-2021 (n=8.465) y
se confirma en test 2022-2026 (n=11.305).

Titular: decaer ayuda, pero despacio. La validación elige H=8 años
(Brier 0,21810; curva plana entre 5 y 15 años) y el test confirma:
0,21771 contra 0,21855 sin decaer (+0,00084, más que la ganancia
de afinar K en la ola 15). El óptimo ex post de test es H=5
(0,21763), declarado. Decaer rápido (H=1 año) castiga en ambas
ventanas (test 0,22089): la habilidad no se evapora en una
temporada fuera. Interacción con K declarada: K=32 con H=5 también
mejora sobre K=32 sin decaer, pero no supera a K=24 con decaimiento
en validación. Límites: tourney_date es el inicio del torneo (los
días de inactividad son aproximados), Elo general sin superficie,
y revertir a 1500 supone que el pool no se mueve (cf. inflación
Elo, ola 11). Regenerable:
python3 -m crossover --export-decay docs/data/rating_decay.json
"""
import collections
import csv
import glob
import json
import math
import os
from datetime import date

K_FIXED = 24
HALF_LIFE_GRID = (None, 20, 15, 10, 8, 6, 5, 4, 3, 2, 1)
DEFAULT_CACHE = os.path.join(os.path.dirname(__file__), "..", "..",
                             "sports-analytics", "tennis", "cache")

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-decay docs/data/rating_decay.json
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "k": 24,
    "validation": {"period": "2018-2021", "n": 8465},
    "test": {"period": "2022-2026", "n": 11305},
    "rows": [
        {'half_life_years': None, 'val_brier': 0.21848, 'val_log_loss': 0.62488, 'test_brier': 0.21855, 'test_log_loss': 0.62606, 'test_accuracy': 0.6414},
        {'half_life_years': 20, 'val_brier': 0.21823, 'val_log_loss': 0.6243, 'test_brier': 0.21807, 'test_log_loss': 0.62474, 'test_accuracy': 0.641},
        {'half_life_years': 15, 'val_brier': 0.21818, 'val_log_loss': 0.62419, 'test_brier': 0.21796, 'test_log_loss': 0.62444, 'test_accuracy': 0.6411},
        {'half_life_years': 10, 'val_brier': 0.21811, 'val_log_loss': 0.62407, 'test_brier': 0.21779, 'test_log_loss': 0.62401, 'test_accuracy': 0.6425},
        {'half_life_years': 8, 'val_brier': 0.2181, 'val_log_loss': 0.62406, 'test_brier': 0.21771, 'test_log_loss': 0.6238, 'test_accuracy': 0.6419},
        {'half_life_years': 6, 'val_brier': 0.21811, 'val_log_loss': 0.62417, 'test_brier': 0.21764, 'test_log_loss': 0.62363, 'test_accuracy': 0.6426},
        {'half_life_years': 5, 'val_brier': 0.21817, 'val_log_loss': 0.62435, 'test_brier': 0.21763, 'test_log_loss': 0.62362, 'test_accuracy': 0.6426},
        {'half_life_years': 4, 'val_brier': 0.2183, 'val_log_loss': 0.62474, 'test_brier': 0.21768, 'test_log_loss': 0.62376, 'test_accuracy': 0.6428},
        {'half_life_years': 3, 'val_brier': 0.21861, 'val_log_loss': 0.62561, 'test_brier': 0.21787, 'test_log_loss': 0.62427, 'test_accuracy': 0.6426},
        {'half_life_years': 2, 'val_brier': 0.21947, 'val_log_loss': 0.62785, 'test_brier': 0.21849, 'test_log_loss': 0.62588, 'test_accuracy': 0.6445},
        {'half_life_years': 1, 'val_brier': 0.22249, 'val_log_loss': 0.63515, 'test_brier': 0.22089, 'test_log_loss': 0.63173, 'test_accuracy': 0.6418},
    ],
    "sensitivity": [
        {'k': 32, 'half_life_years': None, 'val_brier': 0.21879, 'test_brier': 0.21927},
        {'k': 32, 'half_life_years': 5, 'val_brier': 0.21822, 'test_brier': 0.21811},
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


def _ordinal(s):
    return date(int(s[:4]), int(s[4:6]), int(s[6:8])).toordinal()


def _score(rows, k, half_life):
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
        elo[w] = ew + k * (1.0 - p)
        elo[l] = el - k * (1.0 - p)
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
    table = []
    for hl in HALF_LIFE_GRID:
        s = _score(rows, K_FIXED, hl)
        table.append({"half_life_years": hl,
                      "val_brier": s["val"]["brier"],
                      "val_log_loss": s["val"]["log_loss"],
                      "test_brier": s["test"]["brier"],
                      "test_log_loss": s["test"]["log_loss"],
                      "test_accuracy": s["test"]["accuracy"]})
    sens = []
    for hl in (None, 5):
        s = _score(rows, 32, hl)
        sens.append({"k": 32, "half_life_years": hl,
                     "val_brier": s["val"]["brier"],
                     "test_brier": s["test"]["brier"]})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": table, "sensitivity": sens}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({"matches": data["matches"],
                    "cutoff": f"{data['cutoff'][:4]}-"
                              f"{data['cutoff'][4:6]}-"
                              f"{data['cutoff'][6:]}",
                    "rows": data["rows"],
                    "sensitivity": data["sensitivity"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(half_life=8):
    """Fila de la tabla real para una vida media + óptimos."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    by_hl = {r["half_life_years"]: r for r in rows}
    if half_life not in by_hl:
        raise ValueError(f"vida media fuera de la rejilla "
                         f"{HALF_LIFE_GRID}")
    best_val = min(rows, key=lambda r: r["val_brier"])
    best_test = min(rows, key=lambda r: r["test_brier"])
    return {"half_life": half_life, "row": by_hl[half_life],
            "no_decay": by_hl[None],
            "best_validation": best_val, "best_test": best_test,
            "test_gain_vs_no_decay": by_hl[None]["test_brier"]
            - by_hl[half_life]["test_brier"]}
