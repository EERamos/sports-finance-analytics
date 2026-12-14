"""El valor de la siembra (ola 12): DP exacto, ratings HIPOTÉTICOS.

Extiende el cuadro de la ola 5: mismo árbol de eliminación simple de
8 y misma p de partido Elo, pero los 8 ratings son hipotéticos y
redondos (2.100 bajando de 50 en 50 por defecto; el lector mueve el
paso), ningún jugador real, ningún torneo real. La pregunta es de
diseño: ¿cuánto vale proteger a los sembrados frente a un sorteo al
azar?

Dos cálculos EXACTOS, sin Monte Carlo:
  - Siembra estándar (1-8, 4-5, 2-7, 3-6): DP sobre el árbol.
  - Sorteo aleatorio: promedio exacto sobre las 8! = 40.320
    asignaciones de jugadores a posiciones del cuadro. Por simetría
    basta promediar con el jugador de interés fijo y permutar al
    resto, pero enumerar todo es barato y auditable.

La siembra transfiere probabilidad de título de la mitad baja a la
alta y, sobre todo, protege el espectáculo: P(los dos mejores se
encuentran en la final) se duplica frente al sorteo. El costo es
mérito concentrado: menos contendientes efectivos (1/suma p^2, ola
8). Si los ratings fueran iguales, el valor de la siembra es cero:
protege diferencias, no crea ventaja de la nada.
"""
import itertools

from .elo_price import win_prob

SEED_ORDER = [0, 7, 3, 4, 1, 6, 2, 5]  # 1v8, 4v5, 2v7, 3v6


def hypothetical_ratings(step=50.0, top=2100.0):
    """8 ratings hipotéticos: top, top-step, ..., top-7*step."""
    if step < 0:
        raise ValueError("paso >= 0")
    return [top - step * i for i in range(8)]


def _node_dist(left, right, ratings):
    dist = {}
    for i, pi in left.items():
        for j, pj in right.items():
            w = pi * pj
            p_ij = win_prob(ratings[i], ratings[j])
            dist[i] = dist.get(i, 0.0) + w * p_ij
            dist[j] = dist.get(j, 0.0) + w * (1.0 - p_ij)
    return dist


def _rounds(order, ratings):
    current = [{i: 1.0} for i in order]
    rounds = []
    while len(current) > 1:
        current = [_node_dist(current[k], current[k + 1], ratings)
                   for k in range(0, len(current), 2)]
        rounds.append(current)
    return rounds


def title_probs(order, ratings):
    final = _rounds(order, ratings)[-1][0]
    return [final.get(i, 0.0) for i in range(len(ratings))]


def top2_final_prob(order, ratings):
    """P(los jugadores 0 y 1 llegan a la final) en este cuadro."""
    halves = _rounds(order, ratings)[-2]
    return (halves[0].get(0, 0.0) * halves[1].get(1, 0.0)
            + halves[0].get(1, 0.0) * halves[1].get(0, 0.0))


def analyze(step=50.0):
    """Siembra estándar vs sorteo aleatorio exacto (8 hipotéticos)."""
    ratings = hypothetical_ratings(step)
    seeded = title_probs(SEED_ORDER, ratings)
    random = [0.0] * 8
    top2_random = 0.0
    count = 0
    for perm in itertools.permutations(range(8)):
        probs = title_probs(list(perm), ratings)
        for i in range(8):
            random[i] += probs[i]
        top2_random += top2_final_prob(list(perm), ratings)
        count += 1
    random = [x / count for x in random]
    return {"ratings": ratings, "seeded": seeded, "random": random,
            "seed1_gain_pp": 100.0 * (seeded[0] - random[0]),
            "top_half_gain_pp": 100.0 * sum(seeded[i] - random[i]
                                            for i in range(4)),
            "top2_final_seeded": top2_final_prob(SEED_ORDER, ratings),
            "top2_final_random": top2_random / count,
            "effective_seeded": 1.0 / sum(p * p for p in seeded),
            "effective_random": 1.0 / sum(p * p for p in random),
            "permutations": count}
