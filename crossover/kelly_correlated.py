"""Kelly con apuestas correlacionadas (ola 13), simulador etiquetado.

Ninguna apuesta, cuota ni correlación real: dos apuestas binarias
simétricas inventadas (misma p supuesta conocida, cuota decimal 2,00,
neto b=1) cuya correlación de resultados rho pone el lector. La
pregunta extiende la pieza insignia de Kelly (ola 1) y el CLV
(ola 5): si dos ventajas se mueven juntas, mismo partido, mismo
equipo, mismo factor, apostar el Kelly independiente en cada una
cuenta dos veces la misma exposición.

Probabilidades conjuntas exactas con correlación rho entre los
indicadores de victoria: P(ambas) = p^2 + rho*p*q,
P(una de cada) = p*q - rho*p*q, P(ninguna) = q^2 + rho*p*q.
El óptimo conjunto simétrico f (fracción en cada una) maximiza
g(f) = P11*ln(1+2f) + P00*ln(1-2f) (el resultado dividido deja el
bankroll igual) y se busca por sección áurea determinista, igual en
Python y en el JS del sitio.

Titulares (p=55 %): Kelly independiente = 10,0 % en cada una
(total 20,0 %). Con rho=0 el óptimo simultáneo ya es 9,9 % (apostar
a la vez no es apostar en secuencia); con rho=0,5 baja a 6,6 % por
apuesta (total 13,3 %) y el crecimiento del tamaño ingenuo cae de
0,0067 a 0,0049 por ronda; con rho=1 las dos apuestas son una sola:
óptimo total 10,0 % y el tamaño ingenuo tiene crecimiento esperado
NEGATIVO (-0,0001) pese a que cada apuesta, sola, tiene ventaja.
Con rho negativo la cobertura permite apostar más que el Kelly
independiente. Educación, no consejo de apuesta: p se supone
conocida, que es justo lo que nadie conoce (ola 1).
"""
import math


def joint_probs(p=0.55, rho=0.5):
    """(P ambas, P exactamente una, P ninguna) con correlación rho."""
    if not 0 < p < 1:
        raise ValueError("p en (0,1)")
    cov = rho * p * (1 - p)
    p11 = p * p + cov
    p10 = p * (1 - p) - cov
    p00 = (1 - p) ** 2 + cov
    if min(p11, p10, p00) < -1e-12:
        raise ValueError("rho fuera del rango factible para esta p")
    return p11, 2 * p10, p00


def growth(f_each, p=0.55, rho=0.5):
    """Crecimiento log esperado por ronda apostando f en cada una."""
    if f_each < 0 or 2 * f_each >= 1:
        raise ValueError("f en [0, 0.5)")
    p11, _, p00 = joint_probs(p, rho)
    return p11 * math.log(1 + 2 * f_each) \
        + p00 * math.log(1 - 2 * f_each)


def optimal_f(p=0.55, rho=0.5):
    """Óptimo simétrico por sección áurea (200 iteraciones fijas)."""
    lo, hi = 0.0, 0.49
    inv_phi = (math.sqrt(5) - 1) / 2
    c = hi - inv_phi * (hi - lo)
    d = lo + inv_phi * (hi - lo)
    for _ in range(200):
        if growth(c, p, rho) < growth(d, p, rho):
            lo = c
        else:
            hi = d
        c = hi - inv_phi * (hi - lo)
        d = lo + inv_phi * (hi - lo)
    return (lo + hi) / 2


def analyze(p=0.55, rho=0.5):
    """Óptimo conjunto vs Kelly independiente ingenuo (cuota 2,00)."""
    f_star = optimal_f(p, rho)
    f_naive = max(0.0, 2 * p - 1)  # Kelly de una apuesta b=1
    p11, p_split, p00 = joint_probs(p, rho)
    return {"p": p, "rho": rho, "p_both": p11, "p_split": p_split,
            "p_none": p00, "f_each": f_star, "f_total": 2 * f_star,
            "f_naive_each": f_naive, "f_naive_total": 2 * f_naive,
            "growth_optimal": growth(f_star, p, rho),
            "growth_naive": growth(f_naive, p, rho)
            if 2 * f_naive < 1 else float("-inf"),
            "growth_single": p * math.log(1 + f_naive)
            + (1 - p) * math.log(1 - f_naive) if f_naive else 0.0,
            "shrink_pct": 100.0 * (1 - f_star / f_naive)
            if f_naive else 0.0}
