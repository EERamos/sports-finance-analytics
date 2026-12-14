"""Diseño de formatos de torneo (ola 8): simulador etiquetado.

Mismo cuadro de 8 de la ola 5 (6 ratings Elo REALES citados, Elo propio
K=32 del repo hermano sobre Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
pieza hermana en curso, + 2 comodines ilustrativos), cuatro formatos:

- eliminatoria simple (7 partidos, siembra estándar);
- eliminatoria al mejor de 3 (cada cruce es serie: p_serie = p^2(3-2p);
  partidos esperados entre 14 y 21);
- liga todos contra todos (28 partidos; campeón = más victorias, desempate
  por rating, convención declarada, favorece al favorito en empates);
- grupos + eliminatoria (2 grupos de 4 todos contra todos, pasan 2 por
  grupo a semifinales cruzadas: 15 partidos).

Monte Carlo con semilla (mulberry32, idéntico en Python y JS) porque la
liga y los grupos no tienen DP simple como el cuadro de la ola 5; la
eliminatoria simple se verifica contra el DP exacto. Métricas de diseño:
P(gana el mejor), P(gana alguien del top-2), P(campeón fuera del top-4),
partidos totales y «contendientes efectivos» 1/suma(p_campeón^2) (HHI
invertido: 8 = lotería pura, 1 = campeón seguro). El formato es una
decisión de diseño, justicia deportiva contra drama e inventario, no
hay formato correcto sin declarar qué se optimiza. Ningún torneo real.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kelly.kelly import Mulberry32  # noqa: E402

from .bracket import SEED_ORDER, default_field  # noqa: E402
from .elo_price import win_prob  # noqa: E402

FORMATS = ("single", "best_of_3", "groups", "round_robin")
LABELS = {"single": "Eliminatoria simple", "best_of_3": "Eliminatoria Bo3",
          "groups": "Grupos + semifinales", "round_robin": "Liga (todos contra todos)"}


def series_prob(p):
    """P(ganar serie al mejor de 3) si cada partido se gana con prob. p."""
    return p * p * (3 - 2 * p)


def _play(rng, ratings, a, b, best_of_3=False):
    p = win_prob(ratings[a], ratings[b])
    if best_of_3:
        p = series_prob(p)
    return a if rng.random() < p else b


def _knockout(rng, ratings, alive, best_of_3=False):
    while len(alive) > 1:
        alive = [_play(rng, ratings, alive[k], alive[k + 1], best_of_3)
                 for k in range(0, len(alive), 2)]
    return alive[0]


def _league_table(rng, ratings, members):
    """Victorias en todos contra todos; desempate por rating (declarado)."""
    wins = {i: 0 for i in members}
    for x in range(len(members)):
        for y in range(x + 1, len(members)):
            wins[_play(rng, ratings, members[x], members[y])] += 1
    return sorted(members, key=lambda i: (-wins[i], -ratings[i]))


def simulate(field=None, n=20000, seed=42, compression=1.0):
    """{formato: métricas}. Un solo flujo RNG por formato, semilla fija."""
    field = field or default_field(compression=compression)
    ratings = [r for _, r in field]
    out = {}
    for fmt in FORMATS:
        rng = Mulberry32(seed)
        titles = [0] * 8
        for _ in range(n):
            if fmt == "single":
                champ = _knockout(rng, ratings, list(SEED_ORDER))
            elif fmt == "best_of_3":
                champ = _knockout(rng, ratings, list(SEED_ORDER), True)
            elif fmt == "round_robin":
                champ = _league_table(rng, ratings, list(range(8)))[0]
            else:  # groups: A = semillas 1,4,5,8 ; B = 2,3,6,7
                ga = _league_table(rng, ratings, [0, 3, 4, 7])
                gb = _league_table(rng, ratings, [1, 2, 5, 6])
                champ = _knockout(rng, ratings, [ga[0], gb[1], gb[0], ga[1]])
            titles[champ] += 1
        probs = [t / n for t in titles]
        matches = {"single": 7, "best_of_3": None, "groups": 15,
                   "round_robin": 28}[fmt]
        out[fmt] = {
            "label": LABELS[fmt], "title_probs": probs,
            "p_best": probs[0], "p_top2": probs[0] + probs[1],
            "p_outside_top4": sum(probs[4:]),
            "matches": matches,  # Bo3: serie 2-3 partidos, ver expected_matches
            "effective_contenders": 1.0 / sum(p * p for p in probs),
        }
    return out


def expected_matches_best_of_3(field=None):
    """Partidos esperados de la eliminatoria Bo3 (exacto por cruce inicial
    no basta: los cruces dependen de quién avanza; se usa la identidad
    E[partidos por serie] = 2 + 2p(1-p) promediada sobre la distribución
    de cruces vía enumeración del árbol)."""
    field = field or default_field()
    ratings = [r for _, r in field]
    # Distribución de ganadores por nodo (como el DP de la ola 5) con
    # p_serie; cada nodo aporta E[partidos] = suma_ij pi*pj*(2+2p_ij(1-p_ij)).
    current = [{i: 1.0} for i in SEED_ORDER]
    total = 0.0
    while len(current) > 1:
        nxt = []
        for k in range(0, len(current), 2):
            left, right = current[k], current[k + 1]
            dist = {}
            for i, pi in left.items():
                for j, pj in right.items():
                    p = win_prob(ratings[i], ratings[j])
                    total += pi * pj * (2 + 2 * p * (1 - p))
                    ps = series_prob(p)
                    dist[i] = dist.get(i, 0.0) + pi * pj * ps
                    dist[j] = dist.get(j, 0.0) + pi * pj * (1 - ps)
            nxt.append(dist)
        current = nxt
    return total
