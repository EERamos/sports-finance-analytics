"""xG como precio Poisson (ola 15), equipos hipotéticos etiquetados.

Dos tasas de gol esperadas (lambda local, lambda visitante: el xG que
el lector supone, de equipos inventados) se convierten en la rejilla
exacta de marcadores de dos Poisson independientes, con la corrección
de Dixon-Coles (tau sobre 0-0, 0-1, 1-0, 1-1; rho<0 infla los empates
bajos, que el Poisson independiente subestima). De la rejilla salen
precios justos 1X2, over/under 2,5 y ambos marcan: cuota justa =
1/probabilidad, sin margen (el margen es la ola 9; si estas
probabilidades calibran contra la realidad es la ola 2 y la
calibración xG del repo hermano, ola 13 de deporte).

Titular (lambda 1,6 vs 1,1, rho=-0,10 supuesto, no estimado):
1 = 47,8 % (2,09), X = 27,3 % (3,67), 2 = 25,0 % (4,01);
over 2,5 = 50,6 % (1,97), ambos marcan 54,4 %, marcador más probable
1-1 (13,0 %). Sin corrección (rho=0) el empate cae a 24,9 %: Dixon-
Coles mueve el empate +2,4 pp y apenas toca el over (la corrección
reparte entre marcadores bajos, no crea goles). Educación, no consejo
de apuesta: lambda se supone conocida, que nadie conoce (ola 1), y
ninguna cuota real se afirma (términos de la fuente, ola 2).
"""
import math

MAX_GOALS = 10


def _pois(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def _tau(i, j, lh, la, rho):
    if (i, j) == (0, 0):
        return 1.0 - lh * la * rho
    if (i, j) == (0, 1):
        return 1.0 + lh * rho
    if (i, j) == (1, 0):
        return 1.0 + la * rho
    if (i, j) == (1, 1):
        return 1.0 - rho
    return 1.0


def score_grid(lh=1.6, la=1.1, rho=-0.10):
    """Rejilla exacta 0..10 x 0..10, renormalizada (cola < 1e-6)."""
    if not (0 < lh <= 4 and 0 < la <= 4):
        raise ValueError("lambda en (0, 4]")
    if not -0.25 <= rho <= 0.15:
        raise ValueError("rho en [-0.25, 0.15]")
    grid = {}
    for i in range(MAX_GOALS + 1):
        for j in range(MAX_GOALS + 1):
            tau = _tau(i, j, lh, la, rho)
            if tau <= 0:
                raise ValueError("tau Dixon-Coles no positivo")
            grid[(i, j)] = _pois(lh, i) * _pois(la, j) * tau
    total = sum(grid.values())
    return {k: v / total for k, v in grid.items()}


def analyze(lh=1.6, la=1.1, rho=-0.10):
    """Precios justos 1X2 / over 2,5 / ambos marcan desde la rejilla."""
    grid = score_grid(lh, la, rho)
    home = sum(v for (i, j), v in grid.items() if i > j)
    draw = sum(v for (i, j), v in grid.items() if i == j)
    away = sum(v for (i, j), v in grid.items() if i < j)
    over = sum(v for (i, j), v in grid.items() if i + j >= 3)
    btts = sum(v for (i, j), v in grid.items() if i > 0 and j > 0)
    (bi, bj), bp = max(grid.items(), key=lambda kv: kv[1])
    plain = score_grid(lh, la, 0.0)
    draw_plain = sum(v for (i, j), v in plain.items() if i == j)
    return {"lh": lh, "la": la, "rho": rho,
            "home": home, "draw": draw, "away": away,
            "odds_home": 1.0 / home, "odds_draw": 1.0 / draw,
            "odds_away": 1.0 / away,
            "over25": over, "odds_over25": 1.0 / over,
            "under25": 1.0 - over, "btts": btts,
            "best_score": (bi, bj), "best_prob": bp,
            "p00": grid[(0, 0)], "p11": grid[(1, 1)],
            "draw_rho0": draw_plain,
            "draw_uplift_pp": 100.0 * (draw - draw_plain)}
