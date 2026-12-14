"""Formato de serie 2-3-2, exacto (ola 19).

HIPOTÉTICO etiquetado: dos equipos inventados, serie al mejor
de 7, probabilidad por partido solo función de la brecha Elo y
de la sede (localía supuesta en puntos Elo, deslizable). Sin
momentum, descanso, viaje ni ajustes entre partidos, y bajo
ese supuesto hay un teorema bonito: si el cabeza de serie
tiene 4 partidos en casa y 3 fuera, el ORDEN no cambia quién
gana la serie ni la probabilidad de llegar al séptimo (jugar
los 7 siempre y contar mayorías da lo mismo). El 2-3-2, el
2-2-1-1-1 y empezar fuera dan idéntica P(título); lo que
cambia es la duración esperada y los cambios de sede (viaje):
2 en el 2-3-2 contra 4 en el 2-2-1-1-1.

Titular con supuestos por defecto (brecha 50, localía supuesta
50): P(título) 67,2 % en cualquier orden con 4 en casa, contra
65,3 % en sede neutral, la asignación de sedes vale +1,9 pp,
el orden vale 0,0 pp. Duración: 5,78 partidos en 2-3-2 vs
5,76 en 2-2-1-1-1 (el 2-3-2 estira la serie un pelo porque
los partidos 6-7, si llegan, son en casa del favorito y la
serie sobrevive más). Con equipos iguales la asignación vale
+2,3 pp (52,3 % vs 50 %). DP exacto, sin Monte Carlo.
Educación.
"""
from functools import lru_cache

FORMATS = {
    "2-3-2": (1, 1, -1, -1, -1, 1, 1),
    "2-2-1-1-1": (1, 1, -1, -1, 1, -1, 1),
    "empieza fuera": (-1, 1, -1, 1, -1, 1, 1),
    "neutral": (0, 0, 0, 0, 0, 0, 0),
}


def game_prob(diff, home, venue):
    """P(gana el cabeza de serie); venue +1 casa, -1 fuera, 0."""
    return 1.0 / (1.0 + 10.0 ** (-(diff + venue * home) / 400.0))


def _series(diff, home, seq):
    ps = tuple(game_prob(diff, home, v) for v in seq)

    @lru_cache(maxsize=None)
    def dp(a, b):
        if a == 4:
            return (1.0, 0.0)
        if b == 4:
            return (0.0, 0.0)
        p = ps[a + b]
        x, y = dp(a + 1, b), dp(a, b + 1)
        return (p * x[0] + (1 - p) * y[0],
                1.0 + p * x[1] + (1 - p) * y[1])

    @lru_cache(maxsize=None)
    def reach7(a, b):
        if a == 3 and b == 3:
            return 1.0
        if a == 4 or b == 4 or a + b >= 6:
            return 0.0
        p = ps[a + b]
        return p * reach7(a + 1, b) + (1 - p) * reach7(a, b + 1)

    p_win, exp_games = dp(0, 0)
    switches = sum(1 for x, y in zip(seq, seq[1:]) if x != y)
    return {"p_win": p_win, "expected_games": exp_games,
            "p_game7": reach7(0, 0), "venue_switches": switches,
            "game_probs": list(ps)}


def analyze(diff=50.0, home=50.0):
    if diff < 0 or home < 0:
        raise ValueError("brecha y localía no negativas")
    rows = {name: _series(diff, home, seq)
            for name, seq in FORMATS.items()}
    return {"diff": diff, "home": home, "rows": rows,
            "allocation_value_pp":
                100.0 * (rows["2-3-2"]["p_win"]
                         - rows["neutral"]["p_win"]),
            "order_value_pp":
                100.0 * (rows["2-3-2"]["p_win"]
                         - rows["2-2-1-1-1"]["p_win"]),
            "duration_gap": rows["2-3-2"]["expected_games"]
            - rows["2-2-1-1-1"]["expected_games"]}
