"""Kelly con cashback / reembolso de perdida (ola 47).

SIMULADOR ETIQUETADO: ninguna casa, promocion ni cuota
real. Distinto de la apuesta gratis (ola 46, token
supuesto con stake supuesto no devuelto supuesto) y del
bono de deposito (ola 45, rollover supuesto): aqui un
cashback supuesto devuelve en efectivo supuesto una
fraccion supuesta de la perdida supuesta neta supuesta
si se pierde supuesto. Eso recorta la cola supuesta
izquierda supuesta: perder supuesto cuesta supuesto
(1 - cashback supuesto) por unidad supuesta, y Kelly
supuesto sube supuesto por dos vias supuestas, mas
valor supuesto esperado supuesto y menos perdida
supuesta por unidad supuesta.

Titular con supuestos por defecto (probabilidad
supuesta 55 % supuesta, cuota supuesta decimal 2,0
supuesta, cashback supuesto 10 % supuesto en efectivo
supuesto): sin cashback supuesto Kelly supuesto es
10,00 % supuesto y el valor supuesto esperado supuesto
0,100 supuesto por unidad supuesta; con cashback
supuesto Kelly supuesto sube a 16,11 % supuesto y el
valor supuesto a 0,145 supuesto. La probabilidad
supuesta de equilibrio supuesto baja de 50,00 %
supuesta a 47,37 % supuesta. Para llevar Kelly
supuesto a 20 % supuesto haria falta un cashback
supuesto de 15,38 % supuesto. Declarado: cashback
supuesto en efectivo supuesto sin rollover supuesto,
sin tope supuesto, sin expiracion supuesta y aplicado
supuesto a cada perdida supuesta; si fuera bono
supuesto con rollover supuesto valdria menos supuesto.
Educacion, no consejo.
"""

PROB = 0.55          # probabilidad supuesta de ganar
ODDS = 2.0           # cuota supuesta decimal supuesta
CASHBACK = 0.10      # fraccion supuesta devuelta supuesta
TARGET_KELLY = 0.20
LADDER_CASHBACK = (0.0, 0.05, 0.10, 0.20, 0.30)


def cashback_terms(cashback=CASHBACK, prob=PROB, odds=ODDS):
    """Kelly supuesto y valor supuesto con cashback."""
    if not 0.0 <= cashback < 1.0 \
            or not 0.0 < prob < 1.0 or odds <= 1.0:
        raise ValueError("supuestos fuera de rango")
    b = odds - 1.0
    loss = 1.0 - cashback
    ev = prob * b - (1.0 - prob) * loss
    kelly = ev / (b * loss)
    return {"cashback": cashback, "prob": prob,
            "odds": odds, "loss_per_unit": loss,
            "ev_per_unit": ev, "kelly": max(0.0, kelly),
            "breakeven_prob": loss / (b + loss)}


def analyze(cashback=CASHBACK, prob=PROB, odds=ODDS):
    chosen = cashback_terms(cashback, prob, odds)
    plain = cashback_terms(0.0, prob, odds)
    # f = (p*b-(1-p)(1-r))/(b(1-r)) = target -> r.
    b = odds - 1.0
    denom = (1.0 - prob) + TARGET_KELLY * b
    numer = TARGET_KELLY * b - prob * b + (1.0 - prob)
    return {"chosen": chosen, "plain": plain,
            "target_kelly": TARGET_KELLY,
            "breakeven_cashback_for_target":
                numer / denom if denom else None,
            "ladder": [cashback_terms(r, prob, odds)
                       for r in LADDER_CASHBACK]}
