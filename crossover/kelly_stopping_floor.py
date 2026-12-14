"""Kelly con bankroll minimo y regla de parada (ola 38).

SIMULADOR ETIQUETADO: ninguna casa, cuota ni bankroll
real. Distinto de la apuesta minima (ola 25, piso de
STAKE) y de la ruina en horizonte (ola 35, piso RELATIVO
al 10 % inicial): aqui hay un bankroll minimo OPERATIVO
supuesto en dinero absoluto ($500 supuestos: por debajo
no se puede operar, declarado) y una regla de parada
supuesta: si el bankroll toca ese piso, se para para
siempre (absorbente, sin recuperacion). Pregunta: ¿que
bankroll inicial supuesto hace falta para que parar sea
raro? Supuestos: p supuesta 55 %, cuota supuesta 2,00
(Kelly pleno supuesto f=10 %, se apuesta medio Kelly
supuesto f=5 %), 200 apuestas supuestas. Calculo EXACTO
por programacion dinamica sobre (apuestas, aciertos),
sin Monte Carlo.

Titular con supuestos por defecto: empezar con $1.000
supuestos (2x el piso supuesto) para con probabilidad
supuesta 7,94 % dentro de 200 apuestas supuestas, y
cuando para, para pronto: apuesta supuesta ~100 de
media. El bankroll inicial minimo supuesto para bajar la
parada a <=1 % supuesto es $1.630 supuestos (3,26x el
piso supuesto); para <=0,1 % supuesto, $2.590 supuestos.
Con Kelly pleno supuesto la parada desde $1.000
supuestos sube a 38,21 % supuesto: el tamano, no la
ventaja supuesta, decide si llegas al piso. Con cuarto
de Kelly supuesto (f=2,5 %) baja a 0,22 % supuesto.
Declarado: piso supuesto arbitrario, p supuesta conocida
e identica, independencia supuesta, sin costos/limites.
Educacion, no consejo de apuesta.
"""
P = 0.55
F = 0.05
FLOOR = 500.0
N_BETS = 200
LADDER_BANKROLL = (600.0, 750.0, 1000.0, 1500.0, 2000.0)
LADDER_F = (0.025, 0.05, 0.10)
TARGETS = (0.05, 0.01, 0.001)


def stopping(bankroll, f=F, floor=FLOOR, n_bets=N_BETS):
    """DP exacto: P(parar), apuesta media de parada,
    P(terminar vivo y sobre el inicial supuesto)."""
    if bankroll <= floor or not 0.0 < f < 1.0 \
            or floor <= 0.0 or n_bets <= 0:
        raise ValueError("supuestos fuera de rango")
    alive = {0: 1.0}
    stopped = 0.0
    stop_time = 0.0
    for t in range(n_bets):
        nxt = {}
        for k, prob in alive.items():
            for dk, q in ((1, P), (0, 1.0 - P)):
                kk = k + dk
                bank = bankroll * (1.0 + f) ** kk \
                    * (1.0 - f) ** (t + 1 - kk)
                if bank <= floor:
                    stopped += prob * q
                    stop_time += (t + 1) * prob * q
                else:
                    nxt[kk] = nxt.get(kk, 0.0) + prob * q
        alive = nxt
    above = sum(prob for k, prob in alive.items()
                if bankroll * (1.0 + f) ** k
                * (1.0 - f) ** (n_bets - k) > bankroll)
    return {"bankroll": bankroll, "f": f, "floor": floor,
            "n_bets": n_bets, "stop_prob": stopped,
            "mean_stop_bet": stop_time / stopped
            if stopped else None,
            "survive_prob": sum(alive.values()),
            "finish_above_prob": above}


def min_bankroll(target, f=F, floor=FLOOR, step=10.0):
    """Menor bankroll inicial supuesto (rejilla $10
    supuestos) con P(parada supuesta) <= objetivo
    supuesto."""
    if not 0.0 < target < 1.0 or step <= 0.0:
        raise ValueError("objetivo supuesto en (0,1)")
    # P(parada) decrece con el bankroll: busqueda binaria
    # sobre la rejilla de $10 supuestos.
    lo, hi = 1, 100
    while stopping(floor + hi * step, f, floor)[
            "stop_prob"] > target:
        hi *= 2
        if hi > 10000:
            raise ValueError("objetivo inalcanzable")
    while lo < hi:
        mid = (lo + hi) // 2
        if stopping(floor + mid * step, f, floor)[
                "stop_prob"] <= target:
            hi = mid
        else:
            lo = mid + 1
    return floor + lo * step


def analyze(bankroll=1000.0, f=F):
    base = stopping(bankroll, f)
    return {"p": P, "f": f, "floor": FLOOR,
            "n_bets": N_BETS, "base": base,
            "ladder": [stopping(b, f)
                       for b in LADDER_BANKROLL],
            "ladder_f": [stopping(bankroll, ff)
                         for ff in LADDER_F],
            "min_bankrolls": [
                {"target": t,
                 "bankroll": min_bankroll(t, f)}
                for t in TARGETS]}
