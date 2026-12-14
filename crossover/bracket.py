"""Probabilidades de un cuadro de eliminación simple (ola 5).

MODELO, no un cuadro real: cuadro hipotético de 8 con siembra estándar
(1-8, 4-5, 2-7, 3-6). Las probabilidades de partido salen del Elo
(p = 1/(1+10^(-d/400))). Los seis ratings con nombre son REALES y citados:
Elo propio K=32 del repo hermano sports-analytics sobre datos Jeff
Sackmann / Tennis Abstract (CC BY-NC-SA 4.0, corte 2026-05-25), los mismos
de docs/data/elo_volatility.json; esa pieza hermana está en curso, aún no
publicada. Los dos cupos restantes son ILUSTRATIVOS (comodines sin nombre,
ratings redondos que el lector puede mover vía compresión/ajuste): no
representan a ningún jugador. Ningún resultado de torneo real se afirma.

Cálculo EXACTO por programación dinámica sobre el árbol del cuadro (cada
nodo guarda la distribución de ganadores posibles); Monte Carlo con semilla
solo como verificación cruzada.
"""
import random

from .elo_price import win_prob

# Real, citado (ver docstring). Orden = siembra por rating.
REAL_RATINGS = [
    ("Jannik Sinner", 2249.6),
    ("Carlos Alcaraz", 2171.7),
    ("Alexander Zverev", 2004.0),
    ("Novak Djokovic", 1994.0),
    ("Arthur Fils", 1917.9),
    ("Jack Draper", 1870.0),
]
# Ilustrativos: cupos sin nombre para completar el cuadro de 8.
WILDCARDS = [("Comodín A (ilustrativo)", 1820.0),
             ("Comodín B (ilustrativo)", 1780.0)]
SEED_ORDER = [0, 7, 3, 4, 1, 6, 2, 5]  # 1v8, 4v5, 2v7, 3v6


def default_field(top_delta=0.0, compression=1.0):
    """8 (nombre, rating). compression<1 acerca ratings a la media del
    cuadro (incertidumbre); top_delta ajusta solo al primer sembrado."""
    field = [(n, r) for n, r in REAL_RATINGS + WILDCARDS]
    mean = sum(r for _, r in field) / len(field)
    out = [(n, mean + compression * (r - mean)) for n, r in field]
    n0, r0 = out[0]
    out[0] = (n0, r0 + top_delta)
    return out


def _node_dist(left, right, ratings):
    """Distribución del ganador de un partido entre dos subcuadros."""
    dist = {}
    for i, pi in left.items():
        for j, pj in right.items():
            w = pi * pj
            p_ij = win_prob(ratings[i], ratings[j])
            dist[i] = dist.get(i, 0.0) + w * p_ij
            dist[j] = dist.get(j, 0.0) + w * (1.0 - p_ij)
    return dist


def bracket_probabilities(field):
    """Exacto: por jugador P(semifinal), P(final), P(título). Suman 4/2/1."""
    ratings = [r for _, r in field]
    slots = [{i: 1.0} for i in SEED_ORDER]
    rounds = []
    current = slots
    while len(current) > 1:
        current = [_node_dist(current[k], current[k + 1], ratings)
                   for k in range(0, len(current), 2)]
        rounds.append(current)
    # rounds[0]=ganar cuartos (semifinal), [1]=final, [2]=título
    rows = []
    for i, (name, rating) in enumerate(field):
        row = {"name": name, "rating": rating, "seed": i + 1}
        for key, rnd in zip(("semifinal", "final", "title"), rounds):
            row[key] = sum(node.get(i, 0.0) for node in rnd)
        rows.append(row)
    return rows


def monte_carlo_titles(field, n=20000, seed=42):
    """Verificación cruzada del DP exacto (no es el resultado publicado)."""
    ratings = [r for _, r in field]
    rng = random.Random(seed)
    wins = [0] * len(field)
    for _ in range(n):
        alive = list(SEED_ORDER)
        while len(alive) > 1:
            nxt = []
            for k in range(0, len(alive), 2):
                a, b = alive[k], alive[k + 1]
                nxt.append(a if rng.random() < win_prob(ratings[a],
                                                        ratings[b]) else b)
            alive = nxt
        wins[alive[0]] += 1
    return [w / n for w in wins]
