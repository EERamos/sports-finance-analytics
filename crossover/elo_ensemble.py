"""Ensamble Elo + ranking (ola 20), datos reales, fuera de muestra.

La ola 19 dejó un nulo: calibrar la p del apilado final no
ayuda. Aquí se prueba otra cosa: promediar esa p con un modelo
distinto, basado solo en el ranking oficial de cada jugador
(winner_rank/loser_rank de la caché hermana, Sackmann
CC BY-NC-SA 4.0, corte 2026-05-25). Modelo de ranking declarado
antes de mirar el test: logit(p) = beta * ln(rank_rival /
rank_propio), el logaritmo porque la distancia entre el 1 y el
2 no es la distancia entre el 101 y el 102. beta se elige en
validación 2018-2021 (rejilla 0,10-1,50 paso 0,05) y el peso w
del ensamble p_ens = (1-w)*p_elo + w*p_rank también en
validación (rejilla 0-1 paso 0,05); el test 2022-2026 confirma
sin tocar. Mismas convenciones que las olas 15-19 (ambos con
10+ partidos previos), con una declarada extra: se puntúa solo
donde ambos rankings existen (faltan 20 en validación y 18 en
test), así que los n son 8.445/11.287 y el Brier del Elo solo
sobre ese subconjunto (test 0,21555) difiere una migaja del de
la ola 18 (0,21559, n=11.305). El ensamble NO realimenta el
rating: los updates usan la p cruda del apilado.

Titular: el ranking solo es peor (test 0,22222) pero sabe algo
que el Elo no, correlación entre ambas p de 0,81, no 1, y
mezclarlo con peso w=0,15 (validación) mejora el test a
0,21513, una ganancia de +0,00042 sobre el Elo solo, del orden
del margen de victoria (ola 17, +0,00054) y sin tocar el
rating. El óptimo ex post de test es w=0,20 (0,21510),
declarado, no elegido ahí. Regenerable:
python3 -m crossover --export-ensemble docs/data/elo_ensemble.json
"""
import collections
import json
import math

from .elo_calibration import metrics
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .rating_decay import DEFAULT_CACHE, _load, _ordinal

W_SURFACE = 0.4
BETA_GRID = tuple(i / 100 for i in range(10, 151, 5))
W_GRID = tuple(i / 100 for i in range(0, 101, 5))

REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "stack": "K=24 + decaimiento H=8 + margen alfa=0,4 + superficie w=0,4",
    "rank_model": "logit(p) = beta * ln(rank_rival / rank_propio)",
    "beta": 0.5,
    "weight": 0.15,
    "validation": {"period": "2018-2021", "n": 8445, "missing_rank": 20},
    "test": {"period": "2022-2026", "n": 11287, "missing_rank": 18},
    "p_correlation_test": 0.8054,
    "rows": [
        {"method": "Elo final solo (ola 18)", "val_brier": 0.216,
         "val_log_loss": 0.61934, "test_brier": 0.21555,
         "test_log_loss": 0.6188, "test_accuracy": 0.6481},
        {"method": "ranking solo (beta=0,50)", "val_brier": 0.2231,
         "val_log_loss": 0.63547, "test_brier": 0.22222,
         "test_log_loss": 0.63437, "test_accuracy": 0.6351},
        {"method": "ensamble w=0,15 (validación)",
         "val_brier": 0.21584, "val_log_loss": 0.61904,
         "test_brier": 0.21513, "test_log_loss": 0.61795,
         "test_accuracy": 0.6508},
    ],
    "weight_curve": [
        {"w": 0.0, "val_brier": 0.216, "test_brier": 0.21555},
        {"w": 0.1, "val_brier": 0.21585, "test_brier": 0.21521},
        {"w": 0.15, "val_brier": 0.21584, "test_brier": 0.21513},
        {"w": 0.2, "val_brier": 0.21589, "test_brier": 0.2151},
        {"w": 0.3, "val_brier": 0.21612, "test_brier": 0.21521},
        {"w": 0.5, "val_brier": 0.21715, "test_brier": 0.2161},
        {"w": 1.0, "val_brier": 0.2231, "test_brier": 0.22222},
    ],
}


def rank_prob(rank_self, rank_opp, beta=0.5):
    """P(ganar) según ranking: logit = beta*ln(rank_rival/propio)."""
    if rank_self <= 0 or rank_opp <= 0:
        raise ValueError("rankings positivos")
    return 1.0 / (1.0 + math.exp(-beta * math.log(rank_opp
                                                  / rank_self)))


def ensemble_prob(p_elo, p_rank, w=0.15):
    if not 0.0 <= w <= 1.0:
        raise ValueError("peso en [0, 1]")
    return (1.0 - w) * p_elo + w * p_rank


def _collect(rows):
    """Replay del apilado final + rankings; pares por periodo.

    Cada entrada: (p_elo del ganador, rank_ganador, rank_perdedor).
    Solo partidos puntuables (ambos 10+ previos) con ambos
    rankings presentes; los que faltan se cuentan, no se imputan.
    """
    elo, surf, last = {}, {}, {}
    played = collections.Counter()
    data = {"val": [], "test": []}
    missing = {"val": 0, "test": 0}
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
        p = 1.0 / (1.0 + 10.0 ** (-diff / 400.0))
        period = "val" if "20180101" <= r["tourney_date"] \
            < "20220101" else \
            "test" if r["tourney_date"] >= "20220101" else None
        if period and played[wn] >= 10 and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
            except (TypeError, ValueError):
                missing[period] += 1
            else:
                data[period].append((p, wr, lr))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p)
        elo[ln] = el - K_FIXED * m * (1.0 - p)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p)
        played[wn] += 1
        played[ln] += 1
    return data, missing


def _brier(entries, fn):
    return sum((fn(p, wr, lr) - 1.0) ** 2
               for p, wr, lr in entries) / len(entries)


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing = _collect(rows)
    beta = min(BETA_GRID, key=lambda b: _brier(
        data["val"], lambda p, wr, lr: rank_prob(wr, lr, b)))
    weight = min(W_GRID, key=lambda w: _brier(
        data["val"],
        lambda p, wr, lr: ensemble_prob(p, rank_prob(wr, lr, beta), w)))
    methods = [
        ("Elo final solo (ola 18)", lambda p, wr, lr: p),
        (f"ranking solo (beta={beta:.2f})".replace(".", ","),
         lambda p, wr, lr: rank_prob(wr, lr, beta)),
        (f"ensamble w={weight:.2f} (validación)".replace(".", ","),
         lambda p, wr, lr: ensemble_prob(
             p, rank_prob(wr, lr, beta), weight)),
    ]
    table = []
    for label, fn in methods:
        v = metrics([(fn(p, wr, lr), 1) for p, wr, lr in data["val"]])
        t = metrics([(fn(p, wr, lr), 1) for p, wr, lr in data["test"]])
        table.append({"method": label, "val_brier": v["brier"],
                      "val_log_loss": v["log_loss"],
                      "test_brier": t["brier"],
                      "test_log_loss": t["log_loss"],
                      "test_accuracy": t["accuracy"]})
    curve = [{"w": w,
              "val_brier": round(_brier(
                  data["val"],
                  lambda p, wr, lr, w=w: ensemble_prob(
                      p, rank_prob(wr, lr, beta), w)), 5),
              "test_brier": round(_brier(
                  data["test"],
                  lambda p, wr, lr, w=w: ensemble_prob(
                      p, rank_prob(wr, lr, beta), w)), 5)}
             for w in (0.0, 0.1, 0.15, 0.2, 0.3, 0.5, 1.0)]
    xs = [p for p, wr, lr in data["test"]]
    ys = [rank_prob(wr, lr, beta) for p, wr, lr in data["test"]]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    corr = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            / math.sqrt(sum((x - mx) ** 2 for x in xs)
                        * sum((y - my) ** 2 for y in ys)))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "beta": beta, "weight": weight,
            "validation_n": len(data["val"]),
            "test_n": len(data["test"]),
            "missing": missing,
            "p_correlation_test": round(corr, 4),
            "rows": table, "weight_curve": curve}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "beta": data["beta"], "weight": data["weight"],
        "validation": {"period": "2018-2021",
                       "n": data["validation_n"],
                       "missing_rank": data["missing"]["val"]},
        "test": {"period": "2022-2026", "n": data["test_n"],
                 "missing_rank": data["missing"]["test"]},
        "p_correlation_test": data["p_correlation_test"],
        "rows": data["rows"], "weight_curve": data["weight_curve"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=2):
    """Fila real por método + ganancia del ensamble en test."""
    rows = REAL["rows"]
    if not 0 <= index < len(rows):
        raise ValueError("método fuera de la tabla")
    elo_row, ens_row = rows[0], rows[2]
    return {"index": index, "row": rows[index], "elo": elo_row,
            "ensemble": ens_row, "beta": REAL["beta"],
            "weight": REAL["weight"],
            "p_correlation_test": REAL["p_correlation_test"],
            "test_gain": elo_row["test_brier"]
            - ens_row["test_brier"],
            "best_validation": min(rows, key=lambda r: r["val_brier"]),
            "best_test": min(rows, key=lambda r: r["test_brier"]),
            "weight_curve": REAL["weight_curve"]}
