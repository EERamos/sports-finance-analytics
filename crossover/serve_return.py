"""Ensamble Elo + ratings de saque/resto (ola 21), real, OOS.

La ola 20 promedió el Elo final con el ranking y ganó poco.
Aquí el segundo modelo sale de los puntos, no del marcador:
la caché hermana trae, por partido, puntos de saque jugados y
ganados de cada jugador (w_svpt, w_1stWon, w_2ndWon y los del
perdedor; Sackmann CC BY-NC-SA 4.0, corte 2026-05-25). Cada
jugador lleva dos ratings en escala logit: saque S y resto R.
La probabilidad esperada de que A gane un punto al saque contra
B es sigmoide(mu + S_A - R_B), con mu = logit(0,64) declarado
(media redonda de saque, no estimada en la muestra). Tras el
partido, nunca antes, S y R se actualizan con el error entre
la fracción de puntos de saque ganados y lo esperado, paso k:
S_A += k·error y R_B -= k·error (y simétrico al saque de B).
Es un Elo de puntos ajustado por rival: ganar puntos al saque
contra un buen restador suma más. Sin decaimiento por
inactividad y sin separar superficie (límites declarados; el
Elo apilado sí lleva ambas cosas). En 1.424 partidos faltan las
estadísticas de saque: no actualizan S/R, contados, no
imputados; la predicción usa los ratings previos igual.

Del punto al partido: p_punto = media de ganar al saque propio
y al resto, y logit(p_partido) = beta·(p_punto - 0,5). Protocolo
declarado: rejillas k en {0,1;0,2;0,3;0,4;0,5;0,6;0,8},
beta en 10-40 paso 0,5 y peso w del ensamble
p = (1-w)·p_Elo + w·p_SR en 0-1 paso 0,05. Para cada k, beta
se elige en validación 2018-2021 por el Brier del modelo SR
solo y w por el del ensamble; k se elige por el Brier de
validación del ensamble. El test 2022-2026 confirma sin tocar.
Mismas convenciones que las olas 15-20 (ambos con 10+ partidos
previos): n=8.465/11.305, comparables con la ola 18.

Titular: el modelo de puntos solo es peor que el Elo en test
(0,21727 contra 0,21559), pero sabe otra cosa, corr(p)=0,84, y el ensamble con w=0,45 (k=0,4, beta=21,5, todo validación)
mejora el test a 0,21395 (+0,00164, ~4x la ganancia del
ranking de la ola 20 y del orden de la superficie, ola 18). El ensamble no realimenta ningún rating.
Regenerable:
python3 -m crossover --export-serve-return docs/data/serve_return.json
"""
import collections
import json
import math

from .elo_calibration import metrics
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .rating_decay import DEFAULT_CACHE, _load, _ordinal

W_SURFACE = 0.4
MU = math.log(0.64 / 0.36)
K_GRID = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8)
BETA_GRID = tuple(10.0 + 0.5 * i for i in range(61))
W_GRID = tuple(i / 100 for i in range(0, 101, 5))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-serve-return (ver docstring).
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "missing_serve_stats": 1424,
    "stack": "K=24 + decaimiento H=8 + margen alfa=0,4 + superficie w=0,4",
    "sr_model": "sigmoide(mu + S - R), mu=logit(0,64); "
                "logit(p) = beta*(p_punto - 0,5)",
    "k": 0.4,
    "beta": 21.5,
    "weight": 0.45,
    "validation": {"period": "2018-2021", "n": 8465},
    "test": {"period": "2022-2026", "n": 11305},
    "p_correlation_test": 0.8364,
    "rows": [
        {"method": "Elo final solo (ola 18)", "val_brier": 0.21594,
         "val_log_loss": 0.61919, "test_brier": 0.21559,
         "test_log_loss": 0.61887, "test_accuracy": 0.6479},
        {"method": "saque/resto solo (k=0,4)", "val_brier": 0.21663,
         "val_log_loss": 0.62094, "test_brier": 0.21727,
         "test_log_loss": 0.62327, "test_accuracy": 0.6489},
        {"method": "ensamble w=0,45 (validación)",
         "val_brier": 0.21395, "val_log_loss": 0.61494,
         "test_brier": 0.21395, "test_log_loss": 0.61546,
         "test_accuracy": 0.6522},
    ],
    "weight_curve": [
        {"w": 0.0, "val_brier": 0.21594, "test_brier": 0.21559},
        {"w": 0.15, "val_brier": 0.21486, "test_brier": 0.21461},
        {"w": 0.3, "val_brier": 0.21419, "test_brier": 0.21406},
        {"w": 0.45, "val_brier": 0.21395, "test_brier": 0.21395},
        {"w": 0.6, "val_brier": 0.21412, "test_brier": 0.21427},
        {"w": 0.8, "val_brier": 0.215, "test_brier": 0.21538},
        {"w": 1.0, "val_brier": 0.21663, "test_brier": 0.21727},
    ],
    "k_curve": [
        {"k": 0.1, "beta": 27.0, "weight": 0.3,
         "val_brier_ensemble": 0.21563},
        {"k": 0.2, "beta": 24.5, "weight": 0.5,
         "val_brier_ensemble": 0.21454},
        {"k": 0.3, "beta": 23.0, "weight": 0.5,
         "val_brier_ensemble": 0.21406},
        {"k": 0.4, "beta": 21.5, "weight": 0.45,
         "val_brier_ensemble": 0.21395},
        {"k": 0.5, "beta": 20.0, "weight": 0.4,
         "val_brier_ensemble": 0.214},
        {"k": 0.6, "beta": 19.0, "weight": 0.4,
         "val_brier_ensemble": 0.21406},
        {"k": 0.8, "beta": 17.0, "weight": 0.35,
         "val_brier_ensemble": 0.21427},
    ],
}


def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))


def serve_point_prob(s_self, r_opp, mu=MU):
    """P(ganar el punto al saque) según ratings S/R."""
    return sigmoid(mu + s_self - r_opp)


def match_prob(p_point, beta=21.5):
    """Del punto al partido: logit(p) = beta*(p_punto - 0,5)."""
    if not 0.0 < p_point < 1.0:
        raise ValueError("p_punto en (0, 1)")
    return sigmoid(beta * (p_point - 0.5))


def ensemble_prob(p_elo, p_sr, w=0.45):
    if not 0.0 <= w <= 1.0:
        raise ValueError("peso en [0, 1]")
    return (1.0 - w) * p_elo + w * p_sr


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _collect(rows, k_sr):
    """Replay Elo apilado + ratings S/R; pares por periodo.

    Cada entrada: (p_elo del ganador, p_punto del ganador).
    La predicción es antes de actualizar; las estadísticas del
    partido solo actualizan S/R después.
    """
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = {"val": [], "test": []}
    missing = 0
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
        p_w_serve = serve_point_prob(serve.get(wn, 0.0),
                                     ret.get(ln, 0.0))
        p_l_serve = serve_point_prob(serve.get(ln, 0.0),
                                     ret.get(wn, 0.0))
        p_point = 0.5 * (p_w_serve + (1.0 - p_l_serve))
        period = "val" if "20180101" <= r["tourney_date"] \
            < "20220101" else \
            "test" if r["tourney_date"] >= "20220101" else None
        if period and played[wn] >= 10 and played[ln] >= 10:
            data[period].append((p, p_point))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p)
        elo[ln] = el - K_FIXED * m * (1.0 - p)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p)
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
                serve[pid] = serve.get(pid, 0.0) + k_sr * err
                ret[opp] = ret.get(opp, 0.0) - k_sr * err
                updated = True
        if not updated:
            missing += 1
    return data, missing


def _brier(entries, fn):
    return sum((fn(p, pp) - 1.0) ** 2
               for p, pp in entries) / len(entries)


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    best = None
    k_curve = []
    for k_sr in K_GRID:
        data, missing = _collect(rows, k_sr)
        beta = min(BETA_GRID, key=lambda b: _brier(
            data["val"], lambda p, pp: match_prob(pp, b)))
        weight = min(W_GRID, key=lambda w: _brier(
            data["val"],
            lambda p, pp: ensemble_prob(p, match_prob(pp, beta), w)))
        val_ens = _brier(data["val"], lambda p, pp: ensemble_prob(
            p, match_prob(pp, beta), weight))
        k_curve.append({"k": k_sr, "beta": beta, "weight": weight,
                        "val_brier_ensemble": round(val_ens, 5)})
        if best is None or val_ens < best[0]:
            best = (val_ens, k_sr, beta, weight, data, missing)
    _, k_sr, beta, weight, data, missing = best
    methods = [
        ("Elo final solo (ola 18)", lambda p, pp: p),
        (f"saque/resto solo (k={k_sr:.1f})".replace(".", ","),
         lambda p, pp: match_prob(pp, beta)),
        (f"ensamble w={weight:.2f} (validación)".replace(".", ","),
         lambda p, pp: ensemble_prob(p, match_prob(pp, beta),
                                     weight)),
    ]
    table = []
    for label, fn in methods:
        v = metrics([(fn(p, pp), 1) for p, pp in data["val"]])
        t = metrics([(fn(p, pp), 1) for p, pp in data["test"]])
        table.append({"method": label, "val_brier": v["brier"],
                      "val_log_loss": v["log_loss"],
                      "test_brier": t["brier"],
                      "test_log_loss": t["log_loss"],
                      "test_accuracy": t["accuracy"]})
    curve = [{"w": w,
              "val_brier": round(_brier(
                  data["val"],
                  lambda p, pp, w=w: ensemble_prob(
                      p, match_prob(pp, beta), w)), 5),
              "test_brier": round(_brier(
                  data["test"],
                  lambda p, pp, w=w: ensemble_prob(
                      p, match_prob(pp, beta), w)), 5)}
             for w in (0.0, 0.15, 0.3, 0.45, 0.6, 0.8, 1.0)]
    xs = [p for p, pp in data["test"]]
    ys = [match_prob(pp, beta) for p, pp in data["test"]]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    corr = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            / math.sqrt(sum((x - mx) ** 2 for x in xs)
                        * sum((y - my) ** 2 for y in ys)))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "missing_serve_stats": missing,
            "k": k_sr, "beta": beta, "weight": weight,
            "validation_n": len(data["val"]),
            "test_n": len(data["test"]),
            "p_correlation_test": round(corr, 4),
            "rows": table, "weight_curve": curve,
            "k_curve": k_curve}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_serve_stats": data["missing_serve_stats"],
        "k": data["k"], "beta": data["beta"],
        "weight": data["weight"],
        "validation": {"period": "2018-2021",
                       "n": data["validation_n"]},
        "test": {"period": "2022-2026", "n": data["test_n"]},
        "p_correlation_test": data["p_correlation_test"],
        "rows": data["rows"], "weight_curve": data["weight_curve"],
        "k_curve": data["k_curve"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=2):
    """Fila real por método + ganancia del ensamble en test."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("método fuera de la tabla")
    elo_row, ens_row = rows[0], rows[2]
    return {"index": index, "row": rows[index], "elo": elo_row,
            "sr": rows[1], "ensemble": ens_row, "k": REAL["k"],
            "beta": REAL["beta"], "weight": REAL["weight"],
            "p_correlation_test": REAL["p_correlation_test"],
            "missing_serve_stats": REAL["missing_serve_stats"],
            "test_gain": elo_row["test_brier"]
            - ens_row["test_brier"],
            "best_validation": min(rows, key=lambda r: r["val_brier"]),
            "best_test": min(rows, key=lambda r: r["test_brier"]),
            "weight_curve": REAL["weight_curve"],
            "k_curve": REAL["k_curve"]}
