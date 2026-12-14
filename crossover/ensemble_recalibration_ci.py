"""IC bootstrap de la recalibración (ola 27), REAL.

La ola 26 recalibró el gran ensamble con a=1,15 elegido en
validación: en test el Brier bajó 0,21385 -> 0,21366 y el
log-loss 0,61532 -> 0,61467. ¿Esa ganancia es señal o ruido
de la muestra? Bootstrap pareado sobre los mismos partidos
(método de la ola 23): en cada réplica se remuestrean
partidos con reemplazo y se recalcula la diferencia media
por partido, antes - después, con a=1,15 ya congelado, no
se re-elige a dentro del bootstrap. B=5.000, semilla 42,
intervalos percentiles 90/95/99 % y P(ganancia <= 0).

Titular honesto: en test (n=11.287) la ganancia de Brier es
+0,000187 pero su IC 95 % [-0,000131, +0,000511] cruza cero
y P(ganancia <= 0)=12,0 %; la de log-loss (+0,000653, IC 95 %
[-0,000212, +0,001526], P=6,8 %) tampoco excluye cero al
95 %. La recalibración apunta en la dirección correcta y
mejora el ECE (ola 26), pero con esta muestra no se puede
afirmar que la ganancia de Brier/log-loss sea distinta de
cero: es compatible con un arreglo real chico y con ruido.
En validación el log-loss sí excluye cero al 95 %, pero ahí
se eligió a, así que ese intervalo es optimista por
construcción y se declara. Límites: partidos no
independientes (comparten jugadores/torneos), bootstrap iid
probablemente algo estrecho; a fijo, sin incertidumbre de
elección. Caché ATP hermana, Sackmann CC BY-NC-SA 4.0,
corte 2026-05-25, 31.860 partidos. Regenerable:
python3 -m crossover --export-recalibration-ci docs/data/ensemble_recalibration_ci.json
"""
import json
import math

from .ensemble_errors import PERIODS, _collect_entries
from .ensemble_recalibration import recalibrate
from .ensemble_uncertainty import bootstrap_gain
from .elo_mov import set_margin
from .rating_decay import DEFAULT_CACHE, _load

CHOSEN_A = 1.15
BOOTSTRAP_B = 5000
SEED = 42

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-recalibration-ci.
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "chosen_a": 1.15,
    "bootstrap": {"b": 5000, "seed": 42, "paired": True,
                  "interval": "percentile"},
    "rows": [
        {"period": "test 2022-2026", "metric": "brier",
         "n": 11287, "gain": 0.000187, "boot_se": 0.000162,
         "ci90": [-7.9e-05, 0.000462],
         "ci95": [-0.000131, 0.000511],
         "ci99": [-0.000215, 0.000605],
         "p_gain_le_zero": 0.1202},
        {"period": "test 2022-2026", "metric": "log_loss",
         "n": 11287, "gain": 0.000653, "boot_se": 0.000443,
         "ci90": [-6.8e-05, 0.001405],
         "ci95": [-0.000212, 0.001526],
         "ci99": [-0.000469, 0.001807],
         "p_gain_le_zero": 0.0676},
        {"period": "validación 2018-2021", "metric": "brier",
         "n": 8445, "gain": 0.000264, "boot_se": 0.00018,
         "ci90": [-3.7e-05, 0.000552],
         "ci95": [-8.9e-05, 0.000613],
         "ci99": [-0.000222, 0.000729],
         "p_gain_le_zero": 0.0728},
        {"period": "validación 2018-2021", "metric": "log_loss",
         "n": 8445, "gain": 0.001028, "boot_se": 0.000486,
         "ci90": [0.000229, 0.001826],
         "ci95": [5.2e-05, 0.001967],
         "ci99": [-0.000267, 0.00229],
         "p_gain_le_zero": 0.02},
    ],
}


def diffs(entries, metric, a=CHOSEN_A):
    """Diferencia por partido antes - después (positivo gana)."""
    if metric == "brier":
        return [(e["p"] - 1.0) ** 2
                - (recalibrate(e["p"], a) - 1.0) ** 2
                for e in entries]
    if metric == "log_loss":
        return [-math.log(max(e["p"], 1e-15))
                + math.log(max(recalibrate(e["p"], a), 1e-15))
                for e in entries]
    raise ValueError("métrica brier/log_loss")


def compute(cache_dir=DEFAULT_CACHE, b=BOOTSTRAP_B, seed=SEED):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect_entries(rows)
    out = []
    for key, label in (("test", PERIODS[0]), ("val", PERIODS[1])):
        for metric in ("brier", "log_loss"):
            boot = bootstrap_gain(diffs(data[key], metric),
                                  b=b, seed=seed)
            out.append({
                "period": label, "metric": metric,
                "n": boot["n"],
                "gain": round(boot["gain"], 6),
                "boot_se": round(boot["boot_se"], 6),
                "ci90": [round(x, 6) for x in boot["ci90"]],
                "ci95": [round(x, 6) for x in boot["ci95"]],
                "ci99": [round(x, 6) for x in boot["ci99"]],
                "p_gain_le_zero": round(boot["p_gain_le_zero"], 4),
            })
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "missing_rank": missing_rank,
            "missing_serve_stats": missing_serve,
            "rows": out}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_rank": data["missing_rank"],
        "missing_serve_stats": data["missing_serve_stats"],
        "rows": data["rows"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Fila real (defecto: test, Brier)."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("fila fuera de la tabla")
    row = rows[index]
    return {"index": index, "row": row, "rows": rows,
            "chosen_a": REAL["chosen_a"],
            "bootstrap": REAL["bootstrap"],
            "excludes_zero_95": row["ci95"][0] > 0.0,
            "test_brier": rows[0], "test_log_loss": rows[1],
            "val_brier": rows[2], "val_log_loss": rows[3]}
