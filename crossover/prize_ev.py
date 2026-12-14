"""Valor esperado del premio en un torneo (ola 6), simulador etiquetado.

Probabilidades EXACTAS del cuadro hipotético de la ola 5 (DP sobre ratings
Elo reales citados, Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, + 2
comodines ilustrativos). Los PREMIOS son ILUSTRATIVOS y los pone el lector:
ninguna bolsa, torneo ni reparto real se reproduce. La estructura por
defecto (bolsa 100 unidades: campeón 40 %, finalista 20 %, semifinalistas
10 % c/u, cuartofinalistas 5 % c/u) es redonda a propósito y suma 100 %.

EV_jugador = P(título)*premio_campeón + (P(final)-P(título))*premio_finalista
           + (P(semifinal)-P(final))*premio_semifinalista
           + (1-P(semifinal))*premio_cuartofinalista
La suma de EV de los 8 = bolsa total (identidad testeada): el torneo es suma
cero en premios; lo que cambia entre jugadores es la distribución, no el
total. También se reporta la desviación del premio: el favorito cobra
"seguro" en esperanza, pero su premio sigue siendo una lotería.
"""
import math

from . import bracket

# Ilustrativo, redondo, suma 1.0 de la bolsa. No es ningún torneo real.
DEFAULT_SPLIT = {"champion": 0.40, "finalist": 0.20,
                 "semifinalist": 0.10, "quarterfinalist": 0.05}


def prize_ev(rows, pool=100.0, split=None):
    """rows: salida de bracket.bracket_probabilities. Devuelve EV y sigma
    del premio por jugador, en las unidades de la bolsa."""
    split = split or DEFAULT_SPLIT
    out = []
    for r in rows:
        outcomes = [
            (r["title"], split["champion"] * pool),
            (r["final"] - r["title"], split["finalist"] * pool),
            (r["semifinal"] - r["final"], split["semifinalist"] * pool),
            (1.0 - r["semifinal"], split["quarterfinalist"] * pool),
        ]
        ev = sum(p * x for p, x in outcomes)
        var = sum(p * (x - ev) ** 2 for p, x in outcomes)
        out.append({**r, "ev": ev, "sd": math.sqrt(var),
                    "ev_share": ev / pool if pool else 0.0})
    return out


def analyze(pool=100.0, compression=1.0, champion_share=0.40):
    """Reparte el resto de la bolsa en la proporción ilustrativa 2:1:0.5
    (finalista:semifinalista:cuartofinalista por persona) tras fijar la
    parte del campeón; con champion_share=0.40 reproduce DEFAULT_SPLIT."""
    rest = 1.0 - champion_share
    # 1 finalista*2 + 2 semifinalistas*1 + 4 cuartofinalistas*0.5 = 6 partes
    unit = rest / 6.0
    split = {"champion": champion_share, "finalist": 2 * unit,
             "semifinalist": unit, "quarterfinalist": 0.5 * unit}
    rows = bracket.bracket_probabilities(
        bracket.default_field(compression=compression))
    return prize_ev(rows, pool=pool, split=split)
