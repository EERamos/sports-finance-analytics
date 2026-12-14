"""Kelly con pago anticipado / early payout (ola 49).

SIMULADOR ETIQUETADO: ninguna casa, promocion ni cuota
real. Distinto del odds boost (ola 48, mejora supuesta la
cuota supuesta), del cashback (ola 47, recorta la perdida
supuesta) y del rezago de liquidacion (cuando se cobra):
aqui un disparador supuesto (p. ej. ir ganando supuesto
por cierto margen supuesto) paga supuesta la apuesta
supuesta aunque luego se pierda supuesta. Eso suma una
probabilidad supuesta de rescate supuesta: disparador
supuesto que salta supuesto y resultado supuesto final
que habria perdido supuesto. La probabilidad supuesta
efectiva supuesta es p + rescate supuesto, con la misma
cuota supuesta.

Titular con supuestos por defecto (probabilidad supuesta
55 % supuesta, cuota supuesta decimal 2,0 supuesta,
rescate supuesto 5 pp supuestos): la probabilidad
supuesta efectiva supuesta es 60 % supuesta, Kelly
supuesto sube de 10,00 % supuesto a 20,00 % supuesto y el
valor supuesto esperado supuesto de 0,100 supuesto a
0,200 supuesto por unidad supuesta. La probabilidad
supuesta de equilibrio supuesto baja de 50,00 % supuesta
a 45,00 % supuesta. Para Kelly supuesto 25 % supuesto
haria falta un rescate supuesto de 7,5 pp supuestos.
Declarado: rescate supuesto aditivo supuesto y acotado
supuesto por la probabilidad supuesta de perder supuesta;
sin tope supuesto de stake supuesto ni disparador
supuesto modelado partido a partido supuesto: si el
disparador supuesto casi nunca rescata supuesto, el
rescate supuesto real seria menor supuesto.
Educacion, no consejo.
"""

PROB = 0.55          # probabilidad supuesta de ganar
ODDS = 2.0           # cuota supuesta decimal supuesta
RESCUE = 0.05        # rescate supuesto (disparador y pierde)
TARGET_KELLY = 0.25
LADDER_RESCUE = (0.0, 0.025, 0.05, 0.075, 0.10)


def payout_terms(rescue=RESCUE, prob=PROB, odds=ODDS):
    """Kelly supuesto y valor supuesto con pago anticipado."""
    if rescue < 0.0 or not 0.0 < prob < 1.0 or odds <= 1.0 \
            or prob + rescue > 1.0:
        raise ValueError("supuestos fuera de rango")
    p_eff = prob + rescue
    b = odds - 1.0
    ev = p_eff * b - (1.0 - p_eff)
    return {"rescue": rescue, "prob": prob, "odds": odds,
            "prob_effective": p_eff,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_prob": 1.0 / odds - rescue}


def analyze(rescue=RESCUE, prob=PROB, odds=ODDS):
    chosen = payout_terms(rescue, prob, odds)
    plain = payout_terms(0.0, prob, odds)
    # f = p_eff - (1-p_eff)/b -> p_eff = (f+1/b)/(1+1/b).
    b = odds - 1.0
    p_needed = (TARGET_KELLY + 1.0 / b) / (1.0 + 1.0 / b)
    return {"chosen": chosen, "plain": plain,
            "target_kelly": TARGET_KELLY,
            "breakeven_rescue_for_target": p_needed - prob,
            "ladder": [payout_terms(r, prob, odds)
                       for r in LADDER_RESCUE]}
