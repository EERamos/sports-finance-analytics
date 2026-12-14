"""Incertidumbre del gran ensamble (ola 23), real, bootstrap.

La ola 22 midió la ganancia de Brier del gran ensamble
(0,50/0,05/0,45) en test 2022-2026: +0,00170 contra el Elo
solo y +0,00008 contra Elo+saque/resto. ¿Esas ganancias son
señal o ruido de la muestra? Bootstrap pareado sobre los
mismos partidos del test (y, de paso, de validación): en cada
réplica se remuestrean partidos con reemplazo y se recalcula
la diferencia media de Brier por partido,
d_i = Brier_base(i) - Brier_gran(i), con los pesos ya
congelados de la ola 22, no se re-elige nada dentro del
bootstrap. B=5.000 réplicas, semilla 42 (random.Random,
idéntico al regenerar), intervalos percentiles 90/95/99 % y
P(ganancia <= 0) empírica.

Titular: contra el Elo solo la ganancia de test (+0,00170)
sobrevive al bootstrap, el IC 95 % queda lejos de cero, pero contra Elo+saque/resto la migaja (+0,00008) no: su IC
95 % cruza cero y P(ganancia <= 0) es de un dígito por
ciento. En validación la migaja era aún menor (~0,000004).
Límite declarado: los partidos no son independientes
(comparten jugadores y torneos), así que el bootstrap iid
probablemente da intervalos algo estrechos; un bootstrap
por conglomerados (torneo) sería el siguiente paso. Caché
ATP hermana, Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
31.860 partidos, muestra común de la ola 22 (n=8.445
validación, 11.287 test; rankings faltantes contados allí).
Regenerable:
python3 -m crossover --export-uncertainty docs/data/ensemble_uncertainty.json
"""
import json
import random
import statistics

from .grand_ensemble import grand_prob, _collect
from .rating_decay import DEFAULT_CACHE, _load
from .elo_mov import set_margin

BOOTSTRAP_B = 5000
SEED = 42
GRAND_WEIGHTS = (0.5, 0.05, 0.45)
BASES = {
    "elo": (1.0, 0.0, 0.0),
    "sr": (0.55, 0.0, 0.45),
}

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-uncertainty (ver docstring).
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45},
    "bootstrap": {"b": 5000, "seed": 42, "paired": True,
                  "interval": "percentile"},
    "rows": [
        {
            "period": "test 2022-2026",
            "base": "Elo solo (ola 18)",
            "n": 11287,
            "brier_grand": 0.21385,
            "brier_base": 0.21555,
            "gain": 0.001704,
            "boot_se": 0.000414,
            "ci90": [
                0.001042,
                0.002385
            ],
            "ci95": [
                0.000916,
                0.002497
            ],
            "ci99": [
                0.000676,
                0.002768
            ],
            "p_gain_le_zero": 0.0
        },
        {
            "period": "test 2022-2026",
            "base": "Elo + saque/resto (ola 21)",
            "n": 11287,
            "brier_grand": 0.21385,
            "brier_base": 0.21393,
            "gain": 7.9e-05,
            "boot_se": 4.6e-05,
            "ci90": [
                2e-06,
                0.000155
            ],
            "ci95": [
                -1.1e-05,
                0.000171
            ],
            "ci99": [
                -3.9e-05,
                0.000196
            ],
            "p_gain_le_zero": 0.0458
        },
        {
            "period": "validación 2018-2021",
            "base": "Elo solo (ola 18)",
            "n": 8445,
            "brier_grand": 0.21402,
            "brier_base": 0.216,
            "gain": 0.001987,
            "boot_se": 0.000462,
            "ci90": [
                0.001234,
                0.002775
            ],
            "ci95": [
                0.001094,
                0.002902
            ],
            "ci99": [
                0.000837,
                0.003178
            ],
            "p_gain_le_zero": 0.0
        },
        {
            "period": "validación 2018-2021",
            "base": "Elo + saque/resto (ola 21)",
            "n": 8445,
            "brier_grand": 0.21402,
            "brier_base": 0.21402,
            "gain": 4e-06,
            "boot_se": 4.9e-05,
            "ci90": [
                -7.7e-05,
                8.5e-05
            ],
            "ci95": [
                -9.2e-05,
                0.0001
            ],
            "ci99": [
                -0.000125,
                0.000128
            ],
            "p_gain_le_zero": 0.4632
        }
    ],
}


def _quantile(sorted_values, q):
    idx = min(len(sorted_values) - 1, int(q * len(sorted_values)))
    return sorted_values[idx]


def bootstrap_gain(diffs, b=BOOTSTRAP_B, seed=SEED):
    """Bootstrap pareado de la ganancia media de Brier.

    diffs: diferencias por partido (base - gran ensamble);
    positivo = el gran ensamble gana. Pesos congelados: aquí
    solo se remuestrea la muestra, no se re-estima el modelo.
    """
    if not diffs:
        raise ValueError("sin diferencias")
    if b < 100:
        raise ValueError("B >= 100")
    n = len(diffs)
    rng = random.Random(seed)
    boots = sorted(sum(rng.choices(diffs, k=n)) / n
                   for _ in range(b))
    return {
        "n": n,
        "gain": sum(diffs) / n,
        "boot_se": statistics.pstdev(boots),
        "ci90": [_quantile(boots, 0.05), _quantile(boots, 0.95)],
        "ci95": [_quantile(boots, 0.025),
                 _quantile(boots, 0.975)],
        "ci99": [_quantile(boots, 0.005),
                 _quantile(boots, 0.995)],
        "p_gain_le_zero": sum(1 for x in boots if x <= 0.0) / b,
    }


def compute(cache_dir=DEFAULT_CACHE, b=BOOTSTRAP_B, seed=SEED):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect(rows)
    out_rows = []
    for period, label in (("test", "test 2022-2026"),
                          ("val", "validación 2018-2021")):
        entries = data[period]
        grand_brier = [((grand_prob(*t, GRAND_WEIGHTS) - 1.0) ** 2)
                       for t in entries]
        for base_key, base_label in (
                ("elo", "Elo solo (ola 18)"),
                ("sr", "Elo + saque/resto (ola 21)")):
            w = BASES[base_key]
            diffs = [((grand_prob(*t, w) - 1.0) ** 2) - g
                     for t, g in zip(entries, grand_brier)]
            boot = bootstrap_gain(diffs, b=b, seed=seed)
            out_rows.append({
                "period": label,
                "base": base_label,
                "n": boot["n"],
                "brier_grand": round(
                    sum(grand_brier) / len(grand_brier), 5),
                "brier_base": round(
                    sum(grand_brier) / len(grand_brier)
                    + boot["gain"], 5),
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
            "rows": out_rows}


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


def analyze(index=1):
    """Fila real por comparación (defecto: test vs saque/resto)."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("comparación fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "weights": REAL["weights"],
            "bootstrap": REAL["bootstrap"],
            "test_vs_elo": rows[0], "test_vs_sr": rows[1],
            "val_vs_elo": rows[2], "val_vs_sr": rows[3]}
