"""Kelly con pago maximo (ola 42), simulador.

SIMULADOR ETIQUETADO: ninguna casa, cuota ni limite real.
Distinto del limite de stake (ola 19, tope fijo supuesto
en dinero apostado) y de los limites por casa (ola 22):
aqui el tope supuesto es sobre la ganancia supuesta
(pago maximo supuesto), asi que el stake supuesto
permitido cae cuando la cuota supuesta sube: stake tope
supuesto = pago maximo supuesto / (cuota supuesta - 1).
Es un limite de cuota encubierto: muerde justo en los
longshots supuestos donde Kelly ya pide poco.

Titular con supuestos por defecto (p supuesta 12 %,
cuota supuesta 10,00, bankroll supuesto $10.000
supuestos, pago maximo supuesto $1.000 supuestos de
ganancia supuesta): Kelly libre supuesto pide f*
supuesta 2,22 % supuesta ($222 supuestos, ganancia
supuesta $2.000 supuestos), pero el tope supuesto solo
permite $111 supuestos (f supuesta 1,11 % supuesta,
medio Kelly supuesto forzado): g supuesto 0,160 %
supuesto contra 0,210 % supuesto libre (76,3 %
supuesto). Ignorar el tope supuesto y apostar la f*
supuesta trunca la cuota supuesta efectiva a 5,50
supuesta y el g supuesto realizado cae a -0,834 %
supuesto: la ventaja supuesta era real, el precio
supuesto cobrado no. El tope supuesto deja de morder
desde $2.000 supuestos. Declarado: p supuesta conocida,
tope supuesto sobre ganancia supuesta (sin stake
supuesto), sin rechazos parciales supuestos. Educacion,
no consejo.
"""
import math

P = 0.12
ODDS = 10.0
BANKROLL = 10000.0
MAX_PAYOUT = 1000.0  # ganancia supuesta maxima
LADDER_PAYOUT = (250.0, 500.0, 1000.0, 2000.0, 4000.0)


def growth(f, net_odds, p=P):
    if f < 0.0 or f >= 1.0:
        return -math.inf
    return p * math.log(1.0 + net_odds * f) \
        + (1.0 - p) * math.log(1.0 - f)


def optimal(max_payout=MAX_PAYOUT, p=P, odds=ODDS,
            bankroll=BANKROLL):
    if not 0.0 < p < 1.0 or odds <= 1.0 \
            or bankroll <= 0 or max_payout <= 0:
        raise ValueError("supuestos fuera de rango")
    b = odds - 1.0
    f_star = max(0.0, (b * p - (1.0 - p)) / b)
    f_cap = max_payout / (b * bankroll)
    f_used = min(f_star, f_cap)
    naive_net = min(b, max_payout / (f_star * bankroll)) \
        if f_star > 0 else b
    return {"max_payout": max_payout,
            "f_star": f_star,
            "stake_star": f_star * bankroll,
            "profit_star": f_star * bankroll * b,
            "f_cap": f_cap,
            "stake_cap": max_payout / b,
            "f_used": f_used,
            "growth_free": growth(f_star, b, p),
            "growth": growth(f_used, b, p),
            "naive_effective_odds": 1.0 + naive_net,
            "naive_growth": growth(f_star, naive_net, p),
            "binds": f_cap < f_star - 1e-12}


def analyze(max_payout=MAX_PAYOUT):
    if max_payout <= 0:
        raise ValueError("pago maximo supuesto positivo")
    chosen = optimal(max_payout)
    return {"max_payout": max_payout,
            "chosen": chosen,
            "breakeven_payout": chosen["profit_star"],
            "ladder": [optimal(m) for m in LADDER_PAYOUT]}
