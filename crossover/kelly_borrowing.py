"""Kelly con deuda y margin call (ola 30), simulación.

SIMULACIÓN ETIQUETADA: ningún activo, préstamo ni margen
real. Kelly continuo (Merton) con supuestos declarados:
exceso de retorno supuesto mu=8 %/periodo, volatilidad
supuesta sigma=20 %/periodo, spread supuesto s sobre la
parte apalancada. Crecimiento log aproximado
g(f) = f*mu - 0,5*f^2*sigma^2 - s*max(f-1, 0).
Sin spread, f* = mu/sigma^2 = 2,00 (200 % del capital);
con s supuesto 2 %, f* = (mu-s)/sigma^2 = 1,50.

Margin call: margen de mantenimiento supuesto m=25 % del
valor de la posición. Una caída d dispara la llamada cuando
(1-f*d)/(f*(1-d)) = m, o sea d = (1-m*f)/(f*(1-m)).
A f=1,50 hace falta caer 55,6 % (prob. supuesta normal
0,27 %/periodo); al f ingenuo 2,00 basta 33,3 % (4,8 %).
El spread no solo recorta el tamaño: aleja el acantilado.
Nota honesta: en una apuesta binaria Kelly nunca pasa de
100 %, así que endeudarse solo aparece en retorno continuo
o portafolios. Límites: normalidad supuesta (colas reales
más gordas), sin saltos, sin liquidación forzada modelada
tras la llamada. Educación, no consejo de inversión.
"""
import math

MU, SIGMA, MAINTENANCE = 0.08, 0.20, 0.25
LADDER_SPREAD = (0.0, 0.01, 0.02, 0.04, 0.08)


def growth(f, spread, mu=MU, sigma=SIGMA):
    if f < 0 or spread < 0 or sigma <= 0:
        raise ValueError("supuestos fuera de rango")
    return (f * mu - 0.5 * f * f * sigma * sigma
            - spread * max(f - 1.0, 0.0))


def optimal_f(spread, mu=MU, sigma=SIGMA):
    """f* con spread solo sobre la parte apalancada."""
    if spread < 0 or sigma <= 0:
        raise ValueError("supuestos fuera de rango")
    f_unlevered = mu / (sigma * sigma)
    if f_unlevered <= 1.0:
        return max(f_unlevered, 0.0)
    f_levered = (mu - spread) / (sigma * sigma)
    # Si el spread empuja el óptimo bajo 1, manda el borde.
    return max(min(f_levered, f_unlevered), 1.0) \
        if f_levered < 1.0 else f_levered


def margin_call_drop(f, maintenance=MAINTENANCE):
    """Caída que deja el capital en m del valor posición."""
    if f <= 0 or not 0.0 <= maintenance < 1.0:
        raise ValueError("supuestos fuera de rango")
    if f <= 1.0:
        return 1.0
    return (1.0 - maintenance * f) / (f * (1.0 - maintenance))


def call_probability(f, sigma=SIGMA, maintenance=MAINTENANCE):
    """P(retorno < -d) con normalidad supuesta declarada."""
    d = margin_call_drop(f, maintenance)
    return 0.5 * (1.0 + math.erf(-d / (sigma * math.sqrt(2.0))))


def analyze(spread=0.02):
    f_star = optimal_f(spread)
    f_naive = optimal_f(0.0)
    return {
        "spread": spread, "mu": MU, "sigma": SIGMA,
        "maintenance": MAINTENANCE,
        "f_star": f_star, "f_naive": f_naive,
        "growth_star": growth(f_star, spread),
        "growth_naive": growth(f_naive, spread),
        "drop_star": margin_call_drop(f_star),
        "drop_naive": margin_call_drop(f_naive),
        "call_prob_star": call_probability(f_star),
        "call_prob_naive": call_probability(f_naive),
        "ladder": [{"spread": s, "f_star": optimal_f(s),
                    "growth": growth(optimal_f(s), s),
                    "drop": margin_call_drop(optimal_f(s)),
                    "call_prob": call_probability(optimal_f(s))}
                   for s in LADDER_SPREAD],
    }
