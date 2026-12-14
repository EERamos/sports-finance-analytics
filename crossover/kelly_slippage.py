"""Kelly con slippage de ejecucion (ola 41), simulador.

SIMULADOR ETIQUETADO: ninguna casa, cuota ni ejecucion
real. Distinto del line shopping (ola 21, elegir el mejor
precio supuesto entre casas supuestas) y del CLV (ola 5,
precio supuesto contra cierre supuesto): aqui el precio
supuesto que ves no es el que ejecutas. Supuestos: p
supuesta 55 %, cuota cotizada supuesta 2,00, y un
slippage supuesto s que recorta la cuota neta supuesta:
cuota efectiva supuesta = 1 + (2,00 - 1) x (1 - s).
Dimensionar con la cotizada y ejecutar con la efectiva
es el error que se mide.

Titular con supuestos por defecto (s supuesto 2 %
supuesto, 200 pb supuestos): cuota efectiva supuesta
1,98 supuesta, f* supuesta 9,08 % supuesta contra
10,0 % supuesto sin slippage supuesto, g supuesto
0,405 % supuesto/apuesta supuesta contra 0,501 %
supuesto. Con s supuesto 5 % supuesto: f* supuesta
7,63 % supuesta, g supuesto 0,277 % supuesto; y si
dimensionas con la cotizada supuesta (f supuesto
10 % supuesto) el g supuesto realizado cae a 0,250 %
supuesto. Con s supuesto 10 % supuesto el dimensionado
ingenuo supuesto ya destruye crecimiento supuesto
(g supuesto -0,001 % supuesto) aunque la ventaja
supuesta sigue positiva (4,5 % supuesto). El slippage
supuesto que mata la ventaja supuesta es 18,18 %
supuesto. Declarado: p supuesta conocida, slippage
supuesto determinista y proporcional a la cuota neta
supuesta, sin rechazos parciales supuestos. Educacion,
no consejo.
"""
import math

P = 0.55
QUOTED_ODDS = 2.0
LADDER_SLIPPAGE = (0.0, 0.01, 0.02, 0.05, 0.10, 0.15)


def effective_odds(slippage, quoted=QUOTED_ODDS):
    if not 0.0 <= slippage < 1.0 or quoted <= 1.0:
        raise ValueError("slippage supuesto en [0,1)")
    return 1.0 + (quoted - 1.0) * (1.0 - slippage)


def growth(f, slippage, p=P):
    b = effective_odds(slippage) - 1.0
    if f < 0.0 or f >= 1.0:
        return -math.inf
    return p * math.log(1.0 + b * f) + (1.0 - p) * math.log(1.0 - f)


def optimal(slippage):
    b = effective_odds(slippage) - 1.0
    f_star = max(0.0, (b * P - (1.0 - P)) / b)
    naive_f = max(0.0, ((QUOTED_ODDS - 1.0) * P
                        - (1.0 - P)) / (QUOTED_ODDS - 1.0))
    return {"slippage": slippage,
            "effective_odds": effective_odds(slippage),
            "edge": P * effective_odds(slippage) - 1.0,
            "f_star": f_star,
            "growth": growth(f_star, slippage),
            "naive_f": naive_f,
            "naive_growth": growth(naive_f, slippage)}


def analyze(slippage=0.02):
    if not 0.0 <= slippage < 1.0:
        raise ValueError("slippage supuesto en [0,1)")
    return {"slippage": slippage,
            "chosen": optimal(slippage),
            "no_slippage": optimal(0.0),
            "ladder": [optimal(s) for s in LADDER_SLIPPAGE],
            "breakeven_slippage": 1.0 - (1.0 - P)
            / (P * (QUOTED_ODDS - 1.0))}
