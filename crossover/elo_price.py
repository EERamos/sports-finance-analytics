"""Elo como precio: diferencia de rating -> probabilidad; actualización =
sorpresa x K, como un precio que se mueve con la noticia.

Los agregados de volatilidad se derivan de la historia mensual Elo del repo
hermano sports-analytics (docs/data/atp_elo.json; datos Sackmann
CC BY-NC-SA 4.0, corte 2026-05-25; pieza hermana en curso, sin publicar).
Este módulo solo lee ese JSON si se le pide exportar; el sitio lleva los
agregados ya calculados con atribución.
"""
import json
import math
import statistics


def win_prob(rating_a, rating_b):
    """p(A gana) = 1 / (1 + 10^(-(Ra-Rb)/400)). 400 puntos = 10:1."""
    return 1.0 / (1.0 + 10.0 ** (-(rating_a - rating_b) / 400.0))


def update(rating, expected, score, k=32.0):
    """Nuevo rating = rating + K*(score - expected). score 1 gana, 0 pierde."""
    return rating + k * (score - expected)


def volatility_stats(points):
    """points: [[YYYY-MM, elo], ...] meses registrados (puede haber huecos).

    Devuelve desviación de los cambios entre meses registrados consecutivos,
    drawdown máximo pico-a-valle sobre la serie mensual (no intra-mes: el
    pico de partido a partido del repo hermano puede ser mayor) y caída
    desde el pico mensual al último valor.
    """
    values = [v for _, v in points]
    deltas = [b - a for a, b in zip(values, values[1:])]
    peak, max_dd = values[0], 0.0
    for v in values:
        peak = max(peak, v)
        max_dd = max(max_dd, peak - v)
    return {
        "months": len(values),
        "first": points[0][0], "last": points[-1][0],
        "current": values[-1], "monthly_peak": max(values),
        "sd_monthly_change": statistics.pstdev(deltas) if deltas else 0.0,
        "max_abs_monthly_change": max((abs(d) for d in deltas), default=0.0),
        "max_drawdown_monthly": max_dd,
        "below_peak": max(values) - values[-1],
    }


def export_from_sibling(sibling_json_path, out_path):
    with open(sibling_json_path) as f:
        data = json.load(f)
    players = []
    for h in data["history"]:
        row = {"name": h["name"]}
        row.update({k: (round(v, 1) if isinstance(v, float) else v)
                    for k, v in volatility_stats(h["points"]).items()})
        players.append(row)
    payload = {
        "source": "Derivado de sports-analytics/docs/data/atp_elo.json "
                  "(Elo propio K=32 sobre datos Jeff Sackmann / Tennis "
                  "Abstract, CC BY-NC-SA 4.0; corte 2026-05-25). "
                  "Pieza hermana en curso, aún no publicada.",
        "license": "CC BY-NC-SA 4.0 (atribución, no comercial, compartir igual)",
        "note": "Serie mensual: cambios entre meses registrados consecutivos; "
                "drawdown sobre valores mensuales, no de partido a partido.",
        "players": players,
    }
    with open(out_path, "w") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload
