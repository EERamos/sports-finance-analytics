"""Diversificación con ratings Elo (ola 6): correlación real derivada.

REAL Y DERIVADO: cambios mensuales de Elo de los 6 jugadores que exporta el
repo hermano sports-analytics (Elo propio K=32 sobre Jeff Sackmann / Tennis
Abstract, CC BY-NC-SA 4.0, corte 2026-05-25; pieza hermana en curso, aún no
publicada). Un cambio mensual solo cuenta si el jugador tiene rating en dos
meses de calendario consecutivos (sin rellenar huecos de inactividad); la
correlación de cada pareja usa los meses comunes a ambos (pairwise-complete),
con su n declarado: n va de 14 a 52, así que cada correlación es ruidosa y
se publica con su n, no como un hecho preciso.

La lección de portafolio: con correlación media cercana a cero, una canasta
equiponderada de ratings se mueve mucho menos que el jugador típico, sigma_cartera = sigma * sqrt((1 + (n-1)*rho) / n) en el caso simétrico.
Límites declarados: el Elo es suma cero contra el campo (si uno sube, otro
baja: parte de la correlación negativa es mecánica, no "cobertura"), un
rating no es un activo invertible y la muestra común de los 6 es de solo
8 meses, por eso la canasta se calcula con la matriz pairwise, no con la
intersección completa.
"""
import itertools
import json
import math
import statistics


def _next_month(month):
    y, m = map(int, month.split("-"))
    return f"{y + m // 12:04d}-{m % 12 + 1:02d}"


def monthly_changes(points):
    """{mes: cambio} solo entre meses de calendario consecutivos."""
    pts = dict(points)
    return {_next_month(m): pts[_next_month(m)] - v
            for m, v in pts.items() if _next_month(m) in pts}


def pairwise_correlations(history):
    """history: [{name, points}] del JSON hermano. Devuelve parejas con
    correlación de Pearson de cambios mensuales y n de meses comunes."""
    series = {h["name"]: monthly_changes(h["points"]) for h in history}
    pairs = []
    for a, b in itertools.combinations(series, 2):
        common = sorted(set(series[a]) & set(series[b]))
        x = [series[a][m] for m in common]
        y = [series[b][m] for m in common]
        pairs.append({"a": a, "b": b, "n": len(common),
                      "corr": statistics.correlation(x, y) if len(common) > 2 else None,
                      "first": common[0] if common else None,
                      "last": common[-1] if common else None})
    players = [{"name": name, "changes": len(ch),
                "sd_monthly_change": statistics.pstdev(ch.values())}
               for name, ch in series.items()]
    return players, pairs


def basket_sd(sds, pairs, names):
    """Sigma de la canasta equiponderada usando la matriz pairwise:
    Var = (1/n^2) * sum_i sum_j rho_ij sigma_i sigma_j  (rho_ii = 1)."""
    sd = dict(zip(names, sds))
    rho = {(p["a"], p["b"]): p["corr"] for p in pairs}
    rho.update({(b, a): r for (a, b), r in list(rho.items())})
    n = len(names)
    var = sum((1.0 if i == j else rho[(i, j)]) * sd[i] * sd[j]
              for i in names for j in names) / (n * n)
    return math.sqrt(max(var, 0.0))


def symmetric_basket_sd(sigma, n, rho):
    """Caso de libro: n activos iguales, correlación común rho.
    rho=1 -> sigma (no diversifica); rho=0 -> sigma/sqrt(n)."""
    return sigma * math.sqrt(max(0.0, (1.0 + (n - 1) * rho) / n))


def export_from_sibling(sibling_json_path, out_path):
    with open(sibling_json_path) as f:
        history = json.load(f)["history"]
    players, pairs = pairwise_correlations(history)
    names = [p["name"] for p in players]
    sds = [p["sd_monthly_change"] for p in players]
    corrs = [p["corr"] for p in pairs]
    payload = {
        "source": "Derivado de sports-analytics/docs/data/atp_elo.json "
                  "(Elo propio K=32 sobre datos Jeff Sackmann / Tennis "
                  "Abstract, CC BY-NC-SA 4.0; corte 2026-05-25). "
                  "Pieza hermana en curso, aún no publicada.",
        "license": "CC BY-NC-SA 4.0 (atribución, no comercial, compartir igual)",
        "note": "Cambios solo entre meses de calendario consecutivos; "
                "correlación pairwise-complete con n por pareja (14-52): "
                "estimaciones ruidosas. Elo es suma cero contra el campo; "
                "un rating no es un activo invertible.",
        "players": [{**p, "sd_monthly_change": round(p["sd_monthly_change"], 1)}
                    for p in players],
        "pairs": [{**p, "corr": round(p["corr"], 3)} for p in pairs],
        "mean_corr": round(statistics.mean(corrs), 3),
        "median_corr": round(statistics.median(corrs), 3),
        "avg_individual_sd": round(statistics.mean(sds), 1),
        "basket_sd_pairwise": round(basket_sd(sds, pairs, names), 1),
    }
    with open(out_path, "w") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload
