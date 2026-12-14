"""Gran ensamble Elo + ranking + saque/resto (ola 22), real, OOS.

Las olas 20 y 21 promediaron el Elo apilado (ola 18) con un
segundo modelo cada una: el ranking oficial (peso 0,15) y los
ratings de punto saque/resto (peso 0,45). Aquí se juntan los
tres: p = w_E*p_Elo + w_R*p_rank + w_S*p_SR, con pesos en el
simplex (suman 1) en rejilla de 0,05. Los parámetros internos
se heredan tal cual de las olas que los eligieron en
validación, beta_rank=0,50 (ola 20), k_SR=0,4 y beta_SR=21,5
(ola 21), mu=logit(0,64) declarado, y NO se re-estiman: lo
único nuevo que se elige, en validación 2018-2021, es el
triple de pesos. El test 2022-2026 confirma sin tocar. Muestra
común a los tres modelos: ambos con 10+ partidos previos y
ambos rankings presentes (faltan 20 en validación y 18 en
test, contados como en la ola 20), n=8.445/11.287. Caché ATP
hermana, Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, 31.860
partidos; en 1.424 faltan estadísticas de saque (no actualizan
S/R, contados, ola 21). El ensamble no realimenta ningún
rating: cada modelo se actualiza con su propia regla.

Titular: la validación elige (0,50; 0,05; 0,45), el ranking
casi sale del ensamble cuando los puntos ya están dentro, y
el test marca 0,21385 contra 0,21555 del Elo solo (+0,00170)
y 0,21393 del ensamble Elo+saque/resto en la misma muestra
(+0,00008): el tercer modelo aporta una migaja, porque su p
correlaciona 0,70 con la de saque/resto y 0,81 con la del Elo.
Diversificar rinde según la correlación, y aquí ya estaba
casi todo diversificado. Regenerable:
python3 -m crossover --export-grand docs/data/grand_ensemble.json
"""
import collections
import json
import math

from .elo_calibration import metrics
from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

W_SURFACE = 0.4
BETA_RANK = 0.5
K_SR = 0.4
BETA_SR = 21.5
STEP = 0.05

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-grand (ver docstring).
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "missing_serve_stats": 1424,
    "stack": "K=24 + decaimiento H=8 + margen alfa=0,4 + superficie w=0,4",
    "inherited": "beta_rank=0,50 (ola 20); k_SR=0,4, beta_SR=21,5 (ola 21)",
    "weights": {
        "elo": 0.5,
        "rank": 0.05,
        "serve_return": 0.45
    },
    "validation": {
        "period": "2018-2021",
        "n": 8445,
        "missing_rank": 20
    },
    "test": {
        "period": "2022-2026",
        "n": 11287,
        "missing_rank": 18
    },
    "rows": [
        {
            "method": "Elo final solo (ola 18)",
            "weights": {
                "elo": 1.0,
                "rank": 0.0,
                "serve_return": 0.0
            },
            "val_brier": 0.216,
            "val_log_loss": 0.61934,
            "test_brier": 0.21555,
            "test_log_loss": 0.6188,
            "test_accuracy": 0.6481
        },
        {
            "method": "Elo + ranking w=0,15 (ola 20)",
            "weights": {
                "elo": 0.85,
                "rank": 0.15,
                "serve_return": 0.0
            },
            "val_brier": 0.21584,
            "val_log_loss": 0.61904,
            "test_brier": 0.21513,
            "test_log_loss": 0.61795,
            "test_accuracy": 0.6508
        },
        {
            "method": "Elo + saque/resto w=0,45 (ola 21)",
            "weights": {
                "elo": 0.55,
                "rank": 0.0,
                "serve_return": 0.45
            },
            "val_brier": 0.21402,
            "val_log_loss": 0.61509,
            "test_brier": 0.21393,
            "test_log_loss": 0.61543,
            "test_accuracy": 0.6523
        },
        {
            "method": "gran ensamble (validación)",
            "weights": {
                "elo": 0.5,
                "rank": 0.05,
                "serve_return": 0.45
            },
            "val_brier": 0.21402,
            "val_log_loss": 0.61513,
            "test_brier": 0.21385,
            "test_log_loss": 0.61532,
            "test_accuracy": 0.6522
        }
    ],
    "weight_ladder": [
        {
            "w_rank": 0.0,
            "val_brier": 0.21402,
            "test_brier": 0.21393
        },
        {
            "w_rank": 0.05,
            "val_brier": 0.21402,
            "test_brier": 0.21385
        },
        {
            "w_rank": 0.1,
            "val_brier": 0.21406,
            "test_brier": 0.21383
        },
        {
            "w_rank": 0.15,
            "val_brier": 0.21415,
            "test_brier": 0.21386
        },
        {
            "w_rank": 0.2,
            "val_brier": 0.21429,
            "test_brier": 0.21395
        },
        {
            "w_rank": 0.3,
            "val_brier": 0.21471,
            "test_brier": 0.21429
        }
    ],
    "p_correlations_test": {
        "elo_rank": 0.8054,
        "elo_sr": 0.8364,
        "rank_sr": 0.7019
    }
}


def grand_prob(p_elo, p_rank, p_sr, weights):
    """Promedio convexo de los tres modelos; pesos suman 1."""
    w_e, w_r, w_s = weights
    if min(weights) < 0.0 or abs(sum(weights) - 1.0) > 1e-9:
        raise ValueError("pesos en el simplex")
    return w_e * p_elo + w_r * p_rank + w_s * p_sr


def simplex_grid(step=STEP):
    """Triples (w_E, w_R, w_S) en rejilla que suman 1."""
    n = round(1.0 / step)
    if abs(n * step - 1.0) > 1e-9:
        raise ValueError("paso divisor de 1")
    return [(i / n, j / n, (n - i - j) / n)
            for i in range(n + 1) for j in range(n + 1 - i)]


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _collect(rows):
    """Replay Elo apilado + S/R; triples por periodo.

    Cada entrada: (p_elo, p_rank, p_sr) del ganador, predichos
    antes de actualizar. Solo partidos puntuables (ambos 10+
    previos) con ambos rankings; los que faltan se cuentan.
    """
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = {"val": [], "test": []}
    missing_rank = {"val": 0, "test": 0}
    missing_serve = 0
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
        p_w_serve = serve_point_prob(serve.get(wn, 0.0),
                                     ret.get(ln, 0.0))
        p_l_serve = serve_point_prob(serve.get(ln, 0.0),
                                     ret.get(wn, 0.0))
        p_point = 0.5 * (p_w_serve + (1.0 - p_l_serve))
        p_sr = match_prob(p_point, BETA_SR)
        period = "val" if "20180101" <= r["tourney_date"] \
            < "20220101" else \
            "test" if r["tourney_date"] >= "20220101" else None
        if period and played[wn] >= 10 and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
            except (TypeError, ValueError):
                missing_rank[period] += 1
            else:
                data[period].append(
                    (p_elo, rank_prob(wr, lr, BETA_RANK), p_sr))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p_elo)
        elo[ln] = el - K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p_elo)
        played[wn] += 1
        played[ln] += 1
        updated = False
        for pid, opp, pre, expected in (
                (wn, ln, "w", p_w_serve), (ln, wn, "l", p_l_serve)):
            sv = _num(r.get(pre + "_svpt"))
            w1 = _num(r.get(pre + "_1stWon"))
            w2 = _num(r.get(pre + "_2ndWon"))
            if sv and w1 is not None and w2 is not None:
                err = (w1 + w2) / sv - expected
                serve[pid] = serve.get(pid, 0.0) + K_SR * err
                ret[opp] = ret.get(opp, 0.0) - K_SR * err
                updated = True
        if not updated:
            missing_serve += 1
    return data, missing_rank, missing_serve


def _brier(entries, weights):
    return sum((grand_prob(*triple, weights) - 1.0) ** 2
               for triple in entries) / len(entries)


def _corr(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            / math.sqrt(sum((x - mx) ** 2 for x in xs)
                        * sum((y - my) ** 2 for y in ys)))


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect(rows)
    weights = min(simplex_grid(),
                  key=lambda w: _brier(data["val"], w))
    # Referencias con los pesos de las olas 20/21 en la muestra
    # común: Elo+solo ranking w=0,15 y Elo+solo S/R w=0,45.
    methods = [
        ("Elo final solo (ola 18)", (1.0, 0.0, 0.0)),
        ("Elo + ranking w=0,15 (ola 20)", (0.85, 0.15, 0.0)),
        ("Elo + saque/resto w=0,45 (ola 21)", (0.55, 0.0, 0.45)),
        ("gran ensamble (validación)", weights),
    ]
    table = []
    for label, w in methods:
        v = metrics([(grand_prob(*t, w), 1) for t in data["val"]])
        t_ = metrics([(grand_prob(*t, w), 1)
                      for t in data["test"]])
        table.append({"method": label,
                      "weights": {"elo": w[0], "rank": w[1],
                                  "serve_return": w[2]},
                      "val_brier": v["brier"],
                      "val_log_loss": v["log_loss"],
                      "test_brier": t_["brier"],
                      "test_log_loss": t_["log_loss"],
                      "test_accuracy": t_["accuracy"]})
    # Escalera: mover peso del Elo al ranking con S/R fijo en el
    # óptimo de validación (y viceversa en el texto, si aplica).
    ladder = []
    for w_rank in (0.0, 0.05, 0.10, 0.15, 0.20, 0.30):
        w = (1.0 - weights[2] - w_rank, w_rank, weights[2])
        if w[0] < 0.0:
            continue
        ladder.append({"w_rank": w_rank,
                       "val_brier": round(_brier(data["val"], w), 5),
                       "test_brier": round(_brier(data["test"], w), 5)})
    test = data["test"]
    corr = {
        "elo_rank": round(_corr([t[0] for t in test],
                                [t[1] for t in test]), 4),
        "elo_sr": round(_corr([t[0] for t in test],
                              [t[2] for t in test]), 4),
        "rank_sr": round(_corr([t[1] for t in test],
                               [t[2] for t in test]), 4),
    }
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "missing_serve_stats": missing_serve,
            "missing_rank": missing_rank,
            "weights": {"elo": weights[0], "rank": weights[1],
                        "serve_return": weights[2]},
            "validation_n": len(data["val"]),
            "test_n": len(data["test"]),
            "p_correlations_test": corr,
            "rows": table, "weight_ladder": ladder}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_serve_stats": data["missing_serve_stats"],
        "weights": data["weights"],
        "validation": {"period": "2018-2021",
                       "n": data["validation_n"],
                       "missing_rank": data["missing_rank"]["val"]},
        "test": {"period": "2022-2026", "n": data["test_n"],
                 "missing_rank": data["missing_rank"]["test"]},
        "p_correlations_test": data["p_correlations_test"],
        "rows": data["rows"],
        "weight_ladder": data["weight_ladder"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=3):
    """Fila real por método + ganancia del gran ensamble."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("método fuera de la tabla")
    elo_row, grand = rows[0], rows[3]
    return {"index": index, "row": rows[index], "elo": elo_row,
            "rank_ensemble": rows[1], "sr_ensemble": rows[2],
            "grand": grand, "weights": REAL["weights"],
            "p_correlations_test": REAL["p_correlations_test"],
            "missing_serve_stats": REAL["missing_serve_stats"],
            "test_gain_vs_elo": elo_row["test_brier"]
            - grand["test_brier"],
            "test_gain_vs_sr": rows[2]["test_brier"]
            - grand["test_brier"],
            "best_validation": min(rows, key=lambda r: r["val_brier"]),
            "best_test": min(rows, key=lambda r: r["test_brier"]),
            "weight_ladder": REAL["weight_ladder"]}
