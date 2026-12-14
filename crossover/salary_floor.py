"""Piso salarial y penalización al tanking (ola 29).

ILUSTRATIVO ETIQUETADO: ninguna liga, equipo, nómina, piso ni
penalización real (bloqueo de nóminas/CBA sin cambios; el cap
es la ola 5 y la lotería la 21). Un equipo supuesto elige
nómina P ($M supuestos): ingreso supuesto
170 + 100*ln(P/90), valor de draft supuesto
30*exp(-(P-50)/40) (perder paga en picks), beneficio =
ingreso + draft - P - penalización*max(0, piso-P), con piso
supuesto $90 M. Sin penalización el óptimo supuesto es
nómina $67,2 M con beneficio $93,10 M supuestos: tankear
gana $2,06 M supuestos contra cumplir el piso ($91,04 M).
La derivada en el piso es -0,165, así que una penalización
supuesta mayor que $0,165 por cada $1 bajo el piso ya mueve
el óptimo exactamente al piso; con penalización $1 por $1
(pagar el faltante de todos modos) tankear a $60 M deja el
beneficio en $62,82 M supuestos. El piso no necesita castigo
enorme: necesita que ahorrar nómina deje de ahorrar dinero.
Declarado fuera: revenue sharing, reputación, jugadores que
no quieren venir, lotería real. Educación.
"""
import math

FLOOR = 90.0
BASE_REVENUE = 170.0
REVENUE_SLOPE = 100.0
DRAFT_VALUE = 30.0
DRAFT_TAU = 40.0
LADDER_PENALTY = (0.0, 0.10, 0.25, 1.0)
PAYROLL_MIN, PAYROLL_MAX = 40.0, 200.0


def revenue(payroll):
    if payroll <= 0:
        raise ValueError("nómina positiva")
    return BASE_REVENUE + REVENUE_SLOPE * math.log(payroll / FLOOR)


def draft_value(payroll):
    if payroll <= 0:
        raise ValueError("nómina positiva")
    return DRAFT_VALUE * math.exp(-(payroll - 50.0) / DRAFT_TAU)


def profit(payroll, penalty=0.0, floor=FLOOR):
    if penalty < 0.0 or floor <= 0:
        raise ValueError("penalización >= 0, piso positivo")
    return (revenue(payroll) + draft_value(payroll) - payroll
            - penalty * max(0.0, floor - payroll))


def optimal_payroll(penalty=0.0, floor=FLOOR):
    """Óptimo en rejilla $0,1 M sobre el rango declarado."""
    steps = int(round((PAYROLL_MAX - PAYROLL_MIN) * 10))
    best = max((profit(PAYROLL_MIN + i / 10.0, penalty, floor),
                PAYROLL_MIN + i / 10.0) for i in range(steps + 1))
    return best[1], best[0]


def penalty_threshold(floor=FLOOR):
    """Penalización que anula la derivada bajo el piso."""
    deriv = (REVENUE_SLOPE / floor
             - draft_value(floor) / DRAFT_TAU - 1.0)
    return max(0.0, -deriv)


def analyze(penalty=0.10, floor=FLOOR):
    payroll, best = optimal_payroll(penalty, floor)
    free_payroll, free_best = optimal_payroll(0.0, floor)
    ladder = []
    for pen in LADDER_PENALTY:
        p_opt, profit_opt = optimal_payroll(pen, floor)
        ladder.append({"penalty": pen, "payroll": p_opt,
                       "profit": profit_opt})
    return {"penalty": penalty, "floor": floor,
            "payroll": payroll, "profit": best,
            "profit_at_floor": profit(floor, penalty, floor),
            "free_payroll": free_payroll, "free_profit": free_best,
            "tanking_gain": free_best - profit(floor, 0.0, floor),
            "penalty_threshold": penalty_threshold(floor),
            "profit_tank60_penalty1": profit(60.0, 1.0, floor),
            "ladder": ladder}
