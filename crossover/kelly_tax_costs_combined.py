"""Kelly con impuestos + costos combinados (ola 37).

SIMULADOR ETIQUETADO: ninguna jurisdicción, casa, tasa ni
costo real. Distinto de la ola 20, que retuvo el impuesto
supuesto apuesta a apuesta SIN compensar pérdidas: aquí
el impuesto supuesto se liquida UNA vez al año sobre el
beneficio neto anual supuesto (las pérdidas del año
compensan, sin arrastre a años siguientes, declarado) y
se combina con costos supuestos de dos tipos: comisión
supuesta 0,5 % del stake y costo fijo supuesto $2 por
apuesta sobre bankroll supuesto $10.000 (declarado como
% del bankroll inicial, así que rompe la invarianza de
escala). Supuestos: p supuesta 55 %, cuota supuesta 2,00,
200 apuestas supuestas/año, tau supuesto 20 %. Distribución
exacta binomial de aciertos; f óptima por rejilla fina.

Titular con supuestos por defecto: sin drag, f* supuesta
10,0 % y g supuesto 0,501 %/apuesta. Impuesto anual solo:
f* supuesta sigue 10,0 % y g supuesto cae a 0,444 % (el
impuesto anual comparte el lado bueno, apenas mueve el
tamaño). Costos solos: f* supuesta 9,5 %, g supuesto
0,432 %. Combinados: f* supuesta 9,5 %, g supuesto
0,379 %/apuesta, la pérdida combinada supuesta
(0,122 pp) es algo MENOR que la suma de pérdidas
supuestas por separado (0,057 + 0,069 = 0,125 pp):
subaditiva, porque los costos encogen la base imponible.
El contraste que importa es contra la ola 20: con el
mismo tau supuesto 20 % retenido por apuesta sin
compensar, el EV neto supuesto es negativo y f* supuesta
es cero, la misma tasa supuesta mata o no la ventaja
según CUÁNDO y sobre qué se liquida. Declarado fuera:
arrastre de pérdidas, tramos, impuesto sobre el stake,
costos que escalan con el bankroll real. Educación, no
consejo fiscal ni de apuesta.
"""
import math
from math import comb

P = 0.55
ODDS = 2.0
N_BETS = 200
TAU = 0.20
FEE = 0.005
FIXED = 2.0
BANKROLL = 10000.0
LADDER_TAU = (0.0, 0.10, 0.20, 0.30, 0.40)
_PROBS = [comb(N_BETS, k) * P ** k * (1.0 - P) ** (N_BETS - k)
          for k in range(N_BETS + 1)]


def expected_log(f, tau=TAU, fee=FEE, fixed=FIXED):
    """E[ln multiplicador anual tras impuesto] / apuesta."""
    if f < 0.0 or not 0.0 <= tau < 1.0 or fee < 0.0 \
            or fixed < 0.0:
        raise ValueError("supuestos fuera de rango")
    c = fixed / BANKROLL
    win = 1.0 + f * ((ODDS - 1.0) - fee) - c
    loss = 1.0 - f * (1.0 + fee) - c
    if win <= 0.0 or loss <= 0.0:
        return -math.inf
    total = 0.0
    for k, prob in enumerate(_PROBS):
        m = win ** k * loss ** (N_BETS - k)
        total += prob * math.log(m - tau * max(m - 1.0, 0.0))
    return total / N_BETS


def _optimal(tau, fee, fixed):
    best_g, best_f = 0.0, 0.0
    for i in range(0, 601):
        f = i * 0.00025
        g = expected_log(f, tau, fee, fixed)
        if g > best_g:
            best_g, best_f = g, f
    return {"f_star": best_f, "growth": best_g}


def analyze(tau=TAU, fee=FEE, fixed=FIXED):
    if not 0.0 <= tau < 1.0 or fee < 0.0 or fixed < 0.0:
        raise ValueError("supuestos fuera de rango")
    none = _optimal(0.0, 0.0, 0.0)
    tax_only = _optimal(tau, 0.0, 0.0)
    costs_only = _optimal(0.0, fee, fixed)
    both = _optimal(tau, fee, fixed)
    # Ola 20: mismo tau retenido por apuesta, sin compensar.
    a = (ODDS - 1.0) * (1.0 - tau) - fee
    ev_per_bet = P * a - (1.0 - P) * (1.0 + fee)
    f_per_bet = max(0.0, ev_per_bet / (a * (1.0 + fee))) \
        if a > 0 else 0.0
    ladder = []
    for t in LADDER_TAU:
        row = _optimal(t, fee, fixed)
        ladder.append({"tau": t, "f_star": row["f_star"],
                       "growth": row["growth"]})
    loss_tax = none["growth"] - tax_only["growth"]
    loss_costs = none["growth"] - costs_only["growth"]
    loss_both = none["growth"] - both["growth"]
    return {"p": P, "odds": ODDS, "n_bets": N_BETS, "tau": tau,
            "fee": fee, "fixed": fixed, "bankroll": BANKROLL,
            "none": none, "tax_only": tax_only,
            "costs_only": costs_only, "both": both,
            "loss_tax": loss_tax, "loss_costs": loss_costs,
            "loss_both": loss_both,
            "interaction": loss_both - loss_tax - loss_costs,
            "growth_naive_both": expected_log(
                none["f_star"], tau, fee, fixed),
            "ev_per_bet_withholding": ev_per_bet,
            "f_per_bet_withholding": f_per_bet,
            "ladder": ladder}
