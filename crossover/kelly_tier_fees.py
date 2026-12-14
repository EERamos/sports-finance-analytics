"""Kelly por tramos con comisiones (ola 40), simulador.

SIMULADOR ETIQUETADO: ninguna casa, exchange, comision ni
probabilidad real. Distinto de la ola 27 (tramos de
lambda segun bankroll, sin comisiones) y de la ola 37
(impuesto anual + costos, sin tramos): aqui la COMISION
supuesta sobre la ganancia baja por tramos de bankroll
supuesto (5 % bajo $1.000 supuestos, 3 % de $1.000 a
$5.000 supuestos, 1,5 % desde $5.000 supuestos) y hay un
costo fijo supuesto $1 por apuesta supuesta. Supuestos:
p supuesta 55 %, cuota supuesta 2,00. f optima por
rejilla fina 0,01 pp incluyendo el costo fijo.

Titular con supuestos por defecto: sin comisiones f*
supuesta 10,0 % y g supuesto 0,501 %/apuesta supuesta.
Tramo chico supuesto ($500 supuestos, comision supuesta
5 %): f* supuesta 7,62 %, g supuesto 0,077 %, el costo
fijo supuesto se come casi todo. Tramo medio supuesto
($1.000 supuestos, 3 % supuestos): f* supuesta 8,60 %,
g supuesto 0,260 %. Tramo grande supuesto ($5.000
supuestos, 1,5 % supuestos): f* supuesta 9,31 %, g
supuesto 0,408 %. El acantilado del tramo: con $999
supuestos el stake supuesto es $76,12 supuestos y con
$1.000 supuestos salta a $86,00 supuestos (+13,0 %)
sin que la ventaja cambie. La comision supuesta que mata
la ventaja es 18,18 % supuesta (p(1-c)=1-p). Declarado:
p supuesta conocida, comision solo sobre ganancia
supuesta, sin impuesto. Educacion, no consejo.
"""
import math

P = 0.55
ODDS = 2.0
FIXED = 1.0
# (bankroll minimo supuesto, comision supuesta)
TIERS = ((0.0, 0.05), (1000.0, 0.03), (5000.0, 0.015))
LADDER_BANKROLLS = (250.0, 500.0, 999.0, 1000.0, 2500.0,
                    4999.0, 5000.0, 10000.0)


def commission_for(bankroll):
    if bankroll <= 0:
        raise ValueError("bankroll supuesto positivo")
    comm = TIERS[0][1]
    for floor, value in TIERS:
        if bankroll >= floor:
            comm = value
    return comm


def growth(f, bankroll, commission, fixed=FIXED, p=P,
           odds=ODDS):
    b = (odds - 1.0) * (1.0 - commission)
    c = fixed / bankroll
    win = 1.0 + f * b - c
    loss = 1.0 - f - c
    if win <= 0.0 or loss <= 0.0:
        return -math.inf
    return p * math.log(win) + (1.0 - p) * math.log(loss)


def optimal(bankroll, commission=None, fixed=FIXED):
    if bankroll <= 0:
        raise ValueError("bankroll supuesto positivo")
    if commission is None:
        commission = commission_for(bankroll)
    if not 0.0 <= commission < 1.0 or fixed < 0.0:
        raise ValueError("comision supuesta en [0,1)")
    best_f, best_g = 0.0, growth(0.0, bankroll, commission,
                                 fixed)
    for i in range(1, 2001):
        f = i * 0.0001
        g = growth(f, bankroll, commission, fixed)
        if g > best_g:
            best_f, best_g = f, g
    return {"bankroll": bankroll, "commission": commission,
            "f_star": best_f, "stake": best_f * bankroll,
            "growth": best_g}


def analyze(bankroll=1000.0):
    if bankroll <= 0:
        raise ValueError("bankroll supuesto positivo")
    chosen = optimal(bankroll)
    no_fee = optimal(10000.0, commission=0.0, fixed=0.0)
    ladder = [optimal(b) for b in LADDER_BANKROLLS]
    return {"bankroll": bankroll, "chosen": chosen,
            "no_fee": no_fee, "ladder": ladder,
            "breakeven_commission": 1.0 - (1.0 - P) / P,
            "cliff_1000": (ladder[3]["stake"]
                           / ladder[2]["stake"] - 1.0),
            "cliff_5000": (ladder[6]["stake"]
                           / ladder[5]["stake"] - 1.0)}
