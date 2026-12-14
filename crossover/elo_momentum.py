"""Momentum vs. reversión a la media en ratings Elo (ola 7): REAL derivado.

Historia mensual Elo de los 6 jugadores del repo hermano sports-analytics
(Elo propio K=32 sobre Jeff Sackmann / Tennis Abstract, CC BY-NC-SA 4.0,
corte 2026-05-25; pieza hermana en curso). Para cada ventana k (1 y 3 meses)
se junta, por jugador, el cambio de los k meses pasados contra el cambio de
los k meses siguientes, solo con cadenas de meses de calendario consecutivos
(sin rellenar huecos). Se reporta correlación y pendiente OLS agrupadas.

Límites declarados: solo 6 jugadores elegidos ex post (los de arriba hoy:
sesgo de selección), ventanas solapadas (n no es de observaciones
independientes), y el Elo ya incorpora resultados pasados con K=32, así que
parte de cualquier "reversión" puede ser mecánica del estimador, no del
jugador. Descriptivo en muestra; no es una señal operable ni consejo.
"""
import json
import statistics


def _add_month(month, delta):
    y, m = map(int, month.split("-"))
    t = y * 12 + m - 1 + delta
    return f"{t // 12:04d}-{t % 12 + 1:02d}"


def window_pairs(points, k):
    """[(cambio k meses pasados, cambio k meses siguientes)] con cadena
    completa de meses consecutivos de -k a +k alrededor de cada mes."""
    pts = dict(points)
    return [(pts[m] - pts[_add_month(m, -k)], pts[_add_month(m, k)] - pts[m])
            for m in sorted(pts)
            if all(_add_month(m, d) in pts for d in range(-k, k + 1))]


def _corr_slope(pairs):
    x = [a for a, _ in pairs]
    y = [b for _, b in pairs]
    mx, my = statistics.mean(x), statistics.mean(y)
    slope = (sum((a - mx) * (b - my) for a, b in pairs)
             / sum((a - mx) ** 2 for a in x))
    return {"n": len(pairs), "corr": statistics.correlation(x, y),
            "slope": slope, "intercept": my - slope * mx,
            "mean_past": mx, "mean_next": my,
            "sd_next": statistics.pstdev(y)}


def analyze(history):
    out = {"windows": {}, "per_player_lag1": {}, "buckets_k3": {},
           "loo_k3_corr": {}}
    for k in (1, 3):
        pairs = [p for h in history for p in window_pairs(h["points"], k)]
        out["windows"][k] = _corr_slope(pairs)
    for h in history:
        pairs = window_pairs(h["points"], 1)
        out["per_player_lag1"][h["name"]] = {
            "n": len(pairs),
            "corr": statistics.correlation([a for a, _ in pairs],
                                           [b for _, b in pairs])}
    pairs3 = [p for h in history for p in window_pairs(h["points"], 3)]
    for label, sel in (("past_gt_50", lambda a: a > 50),
                       ("past_lt_-50", lambda a: a < -50),
                       ("past_mid", lambda a: abs(a) <= 50)):
        ys = [b for a, b in pairs3 if sel(a)]
        out["buckets_k3"][label] = {"n": len(ys),
                                    "mean_next": statistics.mean(ys)}
    for h in history:  # leave-one-player-out: ¿depende de una estrella?
        rest = [p for o in history if o["name"] != h["name"]
                for p in window_pairs(o["points"], 3)]
        out["loo_k3_corr"][h["name"]] = _corr_slope(rest)["corr"]
    return out


def predict_next_3m(past_change, window3):
    """Recta descriptiva en muestra: intercepto + pendiente * cambio pasado."""
    return window3["intercept"] + window3["slope"] * past_change


def export_from_sibling(sibling_json_path, out_path):
    with open(sibling_json_path) as f:
        history = json.load(f)["history"]
    r = analyze(history)
    payload = {
        "source": "Derivado de sports-analytics/docs/data/atp_elo.json "
                  "(Elo propio K=32 sobre datos Jeff Sackmann / Tennis "
                  "Abstract, CC BY-NC-SA 4.0; corte 2026-05-25). "
                  "Pieza hermana en curso, aún no publicada.",
        "license": "CC BY-NC-SA 4.0 (atribución, no comercial, compartir igual)",
        "note": "6 jugadores elegidos ex post; ventanas solapadas (n no "
                "independiente); solo cadenas de meses consecutivos. "
                "Descriptivo en muestra, no una señal operable.",
        "windows": {str(k): {kk: round(vv, 3) if isinstance(vv, float) else vv
                             for kk, vv in v.items()}
                    for k, v in r["windows"].items()},
        "per_player_lag1": {name: {"n": v["n"], "corr": round(v["corr"], 3)}
                            for name, v in r["per_player_lag1"].items()},
        "buckets_k3": {k: {"n": v["n"], "mean_next": round(v["mean_next"], 1)}
                       for k, v in r["buckets_k3"].items()},
        "loo_k3_corr": {k: round(v, 3) for k, v in r["loo_k3_corr"].items()},
    }
    with open(out_path, "w") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload
