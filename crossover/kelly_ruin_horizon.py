"""Kelly: probabilidad de ruina en horizonte finito (ola 35).

SIMULACIÓN ETIQUETADA: ninguna apuesta real. La ola 34
recortó Kelly con una regla CVaR de un periodo; aquí la
pregunta es de TRAYECTORIA: con ventaja supuesta p=55 %
a cuota supuesta 2,00 (Kelly pleno f=10 % supuesto del
bankroll), ¿qué probabilidad hay de tocar alguna vez el
10 % supuesto del bankroll inicial dentro de N apuestas
supuestas? Ruina práctica = bankroll <= 10 % inicial
supuesto (con stake proporcional nunca es cero exacto,
como en la pieza insignia). Cálculo EXACTO por
programación dinámica sobre (apuestas, aciertos): el
bankroll tras t apuestas con k aciertos es
(1+f)^k (1-f)^(t-k) supuestos; estado absorbente al
cruzar el piso. Sin Monte Carlo, sin semilla.

Titular con supuestos por defecto (N=200 apuestas
supuestas): Kelly pleno supuesto arruina con
probabilidad supuesta 2,55 %; medio Kelly supuesto
(f=5 %) 0,0017 % supuesto; 1,5x Kelly supuesto
(f=15 %) 17,4 % supuesto y doble Kelly supuesto
(f=20 %, crecimiento log supuesto ya negativo)
40,5 % supuesto. El horizonte manda: a N=50 supuesto
el pleno arruina 0,025 % supuesto y a N=500 supuesto
6,57 % supuesto, la misma ventaja, más tiempo para
tocar el piso. Medio Kelly conserva 75 % supuesto del
crecimiento log máximo supuesto (0,375 % contra
0,501 % por apuesta supuesta) con ruina casi nula en
estos horizontes supuestos. Declarado: p supuesta
conocida e idéntica, independencia supuesta, sin
costos/límites, piso supuesto arbitrario. Educación.
"""
import math
from collections import defaultdict

P = 0.55
F_KELLY = 0.10
FLOOR = 0.10
LADDER_N = (50, 100, 200, 500)
LADDER_MULT = (0.25, 0.5, 1.0, 1.5, 2.0)


def growth(f, p=P):
    if not 0.0 <= f < 1.0:
        raise ValueError("f supuesto en [0,1)")
    if f == 0.0:
        return 0.0
    return p * math.log(1.0 + f) + (1.0 - p) * math.log(1.0 - f)


def ruin_probability(f, horizon=200, p=P, floor=FLOOR):
    """P(tocar <= floor del inicial en <= horizon apuestas).

    Exacta por DP; f, p, floor y horizon supuestos.
    """
    if not 0.0 <= f < 1.0 or not 0.0 < p < 1.0:
        raise ValueError("f supuesto en [0,1), p supuesta en (0,1)")
    if horizon < 0 or not 0.0 < floor < 1.0:
        raise ValueError("horizonte supuesto >= 0, piso en (0,1)")
    if f == 0.0 or horizon == 0:
        return 0.0
    dist = {0: 1.0}
    ruin = 0.0
    log_up, log_down = math.log(1.0 + f), math.log(1.0 - f)
    log_floor = math.log(floor)
    for t in range(horizon):
        nxt = defaultdict(float)
        for k, prob in dist.items():
            for dk, q in ((1, p), (0, 1.0 - p)):
                kk = k + dk
                log_b = kk * log_up + (t + 1 - kk) * log_down
                if log_b <= log_floor:
                    ruin += prob * q
                else:
                    nxt[kk] += prob * q
        dist = nxt
        if not dist:
            break
    return ruin


def analyze(mult=1.0, horizon=200):
    if mult < 0 or horizon < 0:
        raise ValueError("multiplicador/horizonte supuestos >= 0")
    f = mult * F_KELLY
    if f >= 1.0:
        raise ValueError("f supuesto < 1")
    return {
        "mult": mult, "f": f, "horizon": horizon, "p": P,
        "floor": FLOOR, "f_kelly": F_KELLY,
        "ruin": ruin_probability(f, horizon),
        "ruin_half": ruin_probability(0.5 * F_KELLY, horizon),
        "ruin_full": ruin_probability(F_KELLY, horizon),
        "ruin_double": ruin_probability(2.0 * F_KELLY, horizon),
        "growth": growth(f), "growth_full": growth(F_KELLY),
        "growth_half": growth(0.5 * F_KELLY),
        "ladder": [{"mult": m, "f": m * F_KELLY,
                    "ruin": ruin_probability(m * F_KELLY, horizon),
                    "growth": growth(m * F_KELLY)}
                   for m in LADDER_MULT],
        "horizon_ladder": [
            {"horizon": n,
             "ruin_full": ruin_probability(F_KELLY, n),
             "ruin_half": ruin_probability(0.5 * F_KELLY, n)}
            for n in LADDER_N],
    }
