"""Capa de calibración sobre el Elo final (ola 19), datos reales.

El apilado de la ola 18 (K=24 + decaimiento H=8 + margen α=0,4
+ superficie w=0,4) emite probabilidades; ¿una capa post-hoc
las mejora? Se ajustan en validación 2018-2021 (n=8.465
partidos) dos calibradores clásicos y se confirman en el test
intacto 2022-2026 (n=11.305): Platt (logística sobre el logit
de p) e isotónica (PAVA, escalones monótonos). El calibrador
NO realimenta el rating: los updates usan la p cruda, como en
la ola 18 (declarado). Cada partido aporta las dos orientaciones
(p, gana) y (1-p, pierde): dataset simétrico, intercepto de
Platt cero por construcción y la pendiente es un escalado de
temperatura; n cuenta partidos, no orientaciones dependientes.

Titular honesto, un nulo: la p cruda ya viene calibrada (ECE en
test 0,56 pp) y ninguna capa ayuda fuera de muestra. Platt
(a=1,032) gana una migaja en validación y pierde en test
(Brier 0,21565 vs 0,21559 crudo); la isotónica (51 bloques)
sobreajusta la validación (0,21521) y en test empeora Brier
(0,21592) y sobre todo log-loss (0,62664 vs 0,61887: sus
bloques extremos valen 0 y 1, y el log-loss castiga la
certeza falsa). Calibrar un modelo ya calibrado es añadir
varianza de estimación. Regenerable:
python3 -m crossover --export-calibration docs/data/elo_calibration.json
"""
import bisect
import collections
import json
import math

from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .rating_decay import DEFAULT_CACHE, _load, _ordinal

W_SURFACE = 0.4
EPS = 1e-12

REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "stack": "K=24 + decaimiento H=8 + margen alfa=0,4 + superficie w=0,4",
    "validation": {"period": "2018-2021", "n": 8465},
    "test": {"period": "2022-2026", "n": 11305},
    "platt": {"a": 1.03221, "b": 0.0},
    "isotonic_blocks": 51,
    "rows": [
        {"method": "cruda (ola 18)", "val_brier": 0.21594,
         "val_log_loss": 0.61919, "val_ece": 0.00255,
         "test_brier": 0.21559, "test_log_loss": 0.61887,
         "test_ece": 0.00557, "test_accuracy": 0.6479},
        {"method": "Platt (validación)", "val_brier": 0.21593,
         "val_log_loss": 0.61914, "val_ece": 0.00465,
         "test_brier": 0.21565, "test_log_loss": 0.61902,
         "test_ece": 0.00927, "test_accuracy": 0.6479},
        {"method": "isotónica (validación)", "val_brier": 0.21521,
         "val_log_loss": 0.61702, "val_ece": 0.0,
         "test_brier": 0.21592, "test_log_loss": 0.62664,
         "test_ece": 0.00783, "test_accuracy": 0.648},
    ],
}


def _logit(p):
    p = min(max(p, EPS), 1.0 - EPS)
    return math.log(p / (1.0 - p))


def _sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def platt_apply(p, a, b=0.0):
    return _sigmoid(a * _logit(p) + b)


def platt_fit(pairs):
    """Newton sobre (a, b) minimizando log-loss; pares (p, y)."""
    a, b = 1.0, 0.0
    for _ in range(100):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for p, y in pairs:
            x = _logit(p)
            q = _sigmoid(a * x + b)
            d, wt = q - y, q * (1.0 - q)
            g0 += d * x
            g1 += d
            h00 += wt * x * x
            h01 += wt * x
            h11 += wt
        det = h00 * h11 - h01 * h01
        if abs(det) < 1e-15:
            raise ValueError("Hessiano singular: sin variación en p")
        da = (g0 * h11 - g1 * h01) / det
        db = (h00 * g1 - h01 * g0) / det
        a, b = a - da, b - db
        if abs(da) + abs(db) < 1e-12:
            break
    return a, b


def isotonic_fit(pairs):
    """PAVA: bloques (p_max, valor) monótonos crecientes."""
    blocks = []  # [suma_y, conteo, p_max]
    for p, y in sorted(pairs):
        blocks.append([float(y), 1, p])
        while len(blocks) >= 2 and \
                blocks[-2][0] / blocks[-2][1] >= \
                blocks[-1][0] / blocks[-1][1]:
            s1, c1, _ = blocks.pop()
            s0, c0, _ = blocks.pop()
            blocks.append([s0 + s1, c0 + c1, p])
    return [(pmax, s / c) for s, c, pmax in blocks]


def isotonic_apply(p, blocks):
    edges = [b[0] for b in blocks]
    i = bisect.bisect_left(edges, p)
    return blocks[min(i, len(blocks) - 1)][1]


def metrics(pairs, fn=lambda p: p):
    """Brier, log-loss, acierto y ECE (10 bins) de fn(p)."""
    n = len(pairs)
    if n == 0:
        raise ValueError("sin pares")
    brier = log_loss = correct = 0.0
    bins = [[0.0, 0.0, 0] for _ in range(10)]
    for p, y in pairs:
        q = min(max(fn(p), EPS), 1.0 - EPS)
        brier += (q - y) ** 2
        log_loss += -(y * math.log(q) + (1 - y) * math.log(1 - q))
        correct += (q > 0.5) == bool(y)
        i = min(int(q * 10), 9)
        bins[i][0] += q
        bins[i][1] += y
        bins[i][2] += 1
    ece = sum(c / n * abs(sq / c - sy / c)
              for sq, sy, c in bins if c)
    return {"brier": round(brier / n, 5),
            "log_loss": round(log_loss / n, 5),
            "accuracy": round(correct / n, 4),
            "ece": round(ece, 5)}


def _collect(rows):
    """Replay del apilado final; pares simétricos por periodo."""
    elo, surf, last = {}, {}, {}
    played = collections.Counter()
    data = {"val": [], "test": []}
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
            data[period].append((p, 1))
            data[period].append((1.0 - p, 0))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p)
        elo[ln] = el - K_FIXED * m * (1.0 - p)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p)
        played[wn] += 1
        played[ln] += 1
    return data


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data = _collect(rows)
    a, b = platt_fit(data["val"])
    blocks = isotonic_fit(data["val"])
    methods = [("cruda (ola 18)", lambda p: p),
               ("Platt (validación)",
                lambda p: platt_apply(p, a, b)),
               ("isotónica (validación)",
                lambda p: isotonic_apply(p, blocks))]
    table = []
    for label, fn in methods:
        v, t = metrics(data["val"], fn), metrics(data["test"], fn)
        table.append({"method": label,
                      "val_brier": v["brier"],
                      "val_log_loss": v["log_loss"],
                      "val_ece": v["ece"],
                      "test_brier": t["brier"],
                      "test_log_loss": t["log_loss"],
                      "test_ece": t["ece"],
                      "test_accuracy": t["accuracy"]})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "validation_n": len(data["val"]) // 2,
            "test_n": len(data["test"]) // 2,
            "platt": {"a": round(a, 5), "b": round(b, 5)},
            "isotonic_blocks": len(blocks),
            "rows": table}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "validation": {"period": "2018-2021",
                       "n": data["validation_n"]},
        "test": {"period": "2022-2026", "n": data["test_n"]},
        "platt": data["platt"],
        "isotonic_blocks": data["isotonic_blocks"],
        "rows": data["rows"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Fila real por método + deltas en test contra la cruda."""
    rows = REAL["rows"]
    if not 0 <= index < len(rows):
        raise ValueError("método fuera de la tabla")
    raw = rows[0]
    return {"index": index, "row": rows[index], "raw": raw,
            "platt": REAL["platt"],
            "isotonic_blocks": REAL["isotonic_blocks"],
            "test_brier_delta": rows[index]["test_brier"]
            - raw["test_brier"],
            "test_log_loss_delta": rows[index]["test_log_loss"]
            - raw["test_log_loss"],
            "best_validation": min(rows,
                                   key=lambda r: r["val_brier"]),
            "best_test": min(rows, key=lambda r: r["test_brier"])}
