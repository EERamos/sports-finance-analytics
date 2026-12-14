"""Kelly con rezago de liquidacion (ola 43), simulador.

SIMULADOR ETIQUETADO: ninguna casa, cuota ni plazo real.
Distinto de retiros (ola 23, sacar dinero supuesto del
bankroll supuesto) y de rebalanceo (ola 33): aqui el stake
supuesto queda bloqueado supuestos dias hasta que la
apuesta supuesta liquida, y cada dia supuesto llega una
oportunidad supuesta nueva. En estado estacionario
supuesto el capital supuesto bloqueado es f x rezago
supuesto (ignorando retornos supuestos en transito), asi
que f supuesta <= 1/rezago supuesto: el rezago supuesto es
un tope de concurrencia supuesto, no un descuento.

Titular con supuestos por defecto (p supuesta 55 %,
cuota supuesta 2,00, rezago supuesto 14 dias supuestos):
Kelly libre supuesto pide f* supuesta 10,00 % supuesta,
pero 14 apuestas supuestas concurrentes supuestas
bloquearian 140 % supuesto del bankroll supuesto. El
tope supuesto deja f supuesta 7,14 % supuesta (1/14
supuesto): g supuesto 0,460 % supuesto por apuesta
supuesta contra 0,501 % supuesto libre (91,8 %
supuesto). El rezago supuesto empieza a morder desde
10 dias supuestos (1/f* supuesta); con 30 dias supuestos
f supuesta cae a 3,33 % supuesta y g supuesto a 0,278 %
supuesto. Declarado: una oportunidad supuesta diaria
supuesta, sin credito supuesto ni retornos supuestos en
transito, p supuesta conocida. Educacion, no consejo.
"""
import math

P = 0.55
ODDS = 2.0
LAG_DAYS = 14
LADDER_LAG = (1, 7, 10, 14, 30)


def growth(f, p=P, odds=ODDS):
    if f < 0.0 or f >= 1.0:
        return -math.inf
    b = odds - 1.0
    return p * math.log(1.0 + b * f) \
        + (1.0 - p) * math.log(1.0 - f)


def optimal(lag_days=LAG_DAYS, p=P, odds=ODDS):
    if lag_days < 1 or int(lag_days) != lag_days \
            or not 0.0 < p < 1.0 or odds <= 1.0:
        raise ValueError("supuestos fuera de rango")
    b = odds - 1.0
    f_star = max(0.0, (b * p - (1.0 - p)) / b)
    f_cap = 1.0 / lag_days
    f_used = min(f_star, f_cap)
    return {"lag_days": int(lag_days),
            "f_star": f_star, "f_cap": f_cap,
            "f_used": f_used,
            "locked_free": f_star * lag_days,
            "locked_used": f_used * lag_days,
            "growth_free": growth(f_star, p, odds),
            "growth": growth(f_used, p, odds),
            "binds": f_cap < f_star - 1e-12}


def analyze(lag_days=LAG_DAYS):
    chosen = optimal(lag_days)
    return {"lag_days": int(lag_days), "chosen": chosen,
            "breakeven_lag": 1.0 / chosen["f_star"]
            if chosen["f_star"] > 0 else math.inf,
            "ladder": [optimal(d) for d in LADDER_LAG]}
