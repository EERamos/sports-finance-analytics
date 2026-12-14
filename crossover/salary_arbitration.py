"""Arbitraje salarial de oferta final (ola 24), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún jugador, equipo, salario ni
liga real (las nóminas siguen sin licencia verificada, ola
2). En el arbitraje de oferta final cada parte presenta una
cifra y el árbitro debe elegir UNA de las dos, sin partir la
diferencia. Modelo declarado: el valor justo del árbitro
X ~ Normal(mu, sigma) supuestos; elige la oferta más
cercana a X, así que el jugador (oferta alta H) gana si
X supera el punto medio (H+L)/2 y el salario esperado es
L + (H-L) * P(X > punto medio). Esa regla es el mecanismo:
exagerar tu oferta te aleja del punto medio y te hace
perder, así que el mecanismo premia moderarse, lo contrario
del arbitraje convencional, donde partir la diferencia
premia exagerar.

Titular con supuestos por defecto (mu=$10 M, sigma=$2 M):
el equilibrio simétrico de partes neutrales al riesgo es
ofertar mu +/- 1,253 sigma = $12,51 M contra $7,49 M, brecha $5,01 M, con salario esperado $10,00 M, P(jugador)
50 % y SD del resultado $2,51 M: la moderación tiene límite
y el azar que queda es enorme. Si ambas ofertaran $12 M /
$8 M (brecha menor), cada una mejora en esperanza
alejándose hacia el equilibrio; si ofertan $13 M / $7 M,
cada una mejora concediendo. El valor de acordar antes:
un acuerdo en mu elimina una lotería de SD $2,51 M, y eso
es lo que la aversión al riesgo de ambas partes pone sobre
la mesa. Límites: árbitro normal supuesto, sin comparables
ni criterios de ninguna liga, sin riesgo de lesión ni años
de control. Enlaces: subasta (ola 7) y agente libre (ola
23). Educación, no valoración.
"""
import math


def _phi(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def expected_salary(high, low, mu=10.0, sigma=2.0):
    if sigma <= 0 or high < low:
        raise ValueError("sigma > 0 y oferta alta >= baja")
    midpoint = 0.5 * (high + low)
    p_player = 1.0 - _phi((midpoint - mu) / sigma)
    return low + (high - low) * p_player


def analyze(mu=10.0, sigma=2.0, gap_sigma=2.5066):
    """gap_sigma: brecha H-L en unidades de sigma, simétrica.

    Por defecto la brecha de equilibrio 2*1,2533 sigma.
    También: mejor respuesta de cada parte por rejilla
    declarada de $0,01 M contra la oferta rival simétrica.
    """
    if mu <= 0 or sigma <= 0 or gap_sigma < 0:
        raise ValueError("mu y sigma positivos, brecha >= 0")
    half_gap = 0.5 * gap_sigma * sigma
    high, low = mu + half_gap, mu - half_gap
    midpoint = 0.5 * (high + low)
    p_player = 1.0 - _phi((midpoint - mu) / sigma)
    expected = low + (high - low) * p_player
    sd_outcome = (high - low) * math.sqrt(p_player
                                          * (1.0 - p_player))
    # Equilibrio simétrico neutral al riesgo: d = sigma/(2 phi(0)).
    eq_half_gap = sigma * math.sqrt(2.0 * math.pi) / 2.0
    # Mejores respuestas por rejilla (paso $0,01 M declarado).
    grid = [x / 100.0 for x in range(
        max(0, int((mu - 4 * sigma) * 100)),
        int((mu + 4 * sigma) * 100) + 1)]
    best_high = max((h for h in grid if h >= low),
                    key=lambda h: expected_salary(h, low, mu,
                                                  sigma))
    best_low = min((l for l in grid if l <= high),
                   key=lambda l: expected_salary(high, l, mu,
                                                 sigma))
    ladder = []
    for g in (1.0, 2.0, 2.5066, 3.5, 5.0):
        hg = 0.5 * g * sigma
        ladder.append({
            "gap_sigma": g, "high": mu + hg, "low": mu - hg,
            "expected": expected_salary(mu + hg, mu - hg,
                                        mu, sigma),
            "sd_outcome": hg,
        })
    return {
        "mu": mu, "sigma": sigma, "gap_sigma": gap_sigma,
        "high": high, "low": low, "midpoint": midpoint,
        "p_player": p_player, "expected": expected,
        "sd_outcome": sd_outcome,
        "eq_high": mu + eq_half_gap, "eq_low": mu - eq_half_gap,
        "eq_gap": 2.0 * eq_half_gap,
        "eq_sd": eq_half_gap,
        "best_high": best_high,
        "best_high_expected": expected_salary(best_high, low,
                                              mu, sigma),
        "best_low": best_low,
        "best_low_expected": expected_salary(high, best_low,
                                             mu, sigma),
        "ladder": ladder,
    }
