"""Kelly con anulacion / push (ola 50).

SIMULADOR ETIQUETADO: ninguna casa, mercado ni cuota
real. Distinto del pago anticipado (ola 49, suma rescate
supuesto a ganar supuesto) y del cashback (ola 47,
recorta la perdida supuesta): aqui un tercer resultado
supuesto, el push supuesto (empate supuesto o linea
supuesta exacta), devuelve supuesto el stake supuesto
sin ganar ni perder supuesto. La probabilidad supuesta
se reparte en tres: ganar supuesto, push supuesto y
perder supuesto. El push supuesto no cambia el valor
supuesto esperado supuesto por unidad supuesta via el
lado de perder supuesto, pero si cambia Kelly supuesto:
el stake supuesto solo arriesga supuesto en la fraccion
supuesta no-push supuesta, asi que el denominador
supuesto lleva (1 - push supuesto).

Titular con supuestos por defecto (probabilidad supuesta
de ganar 50 % supuesta, push supuesto 10 % supuesto,
perder supuesto 40 % supuesto, cuota supuesta decimal
2,0 supuesta): el valor supuesto esperado supuesto es
0,100 supuesto por unidad supuesta y Kelly supuesto es
11,11 % supuesto. Sin push supuesto (ganar supuesto
50 % supuesto, perder supuesto 50 % supuesto) Kelly
supuesto seria 0,00 % supuesto: tratar el push supuesto
como derrota supuesta borra la ventaja supuesta entera.
La probabilidad supuesta de ganar de equilibrio
supuesto baja de 50,00 % supuesta a 45,00 % supuesta.
Para Kelly supuesto 15 % supuesto haria falta un push
supuesto de 13,0 pp supuestos. Declarado: push supuesto
devuelve supuesto el stake supuesto entero supuesto, sin
comision supuesta ni redondeo supuesto. Educacion, no
consejo.
"""

PROB_WIN = 0.50      # probabilidad supuesta de ganar
PUSH = 0.10          # probabilidad supuesta de push
ODDS = 2.0           # cuota supuesta decimal supuesta
TARGET_KELLY = 0.15
LADDER_PUSH = (0.0, 0.05, 0.10, 0.15, 0.20)


def push_terms(push=PUSH, prob_win=PROB_WIN, odds=ODDS):
    """Kelly supuesto y valor supuesto con push supuesto."""
    if push < 0.0 or not 0.0 < prob_win < 1.0 \
            or odds <= 1.0 or prob_win + push >= 1.0:
        raise ValueError("supuestos fuera de rango")
    prob_lose = 1.0 - prob_win - push
    b = odds - 1.0
    ev = prob_win * b - prob_lose
    return {"push": push, "prob_win": prob_win,
            "prob_lose": prob_lose, "odds": odds,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / (b * (1.0 - push))),
            "breakeven_prob_win":
                (1.0 - push) / (b + 1.0)}


def analyze(push=PUSH, prob_win=PROB_WIN, odds=ODDS):
    chosen = push_terms(push, prob_win, odds)
    plain = push_terms(0.0, prob_win, odds)
    # Con prob_win y cuota fijas, EV = prob_win*b -
    # (1-prob_win-push); f = EV/(b*(1-push)) se invierte
    # en push para el Kelly supuesto objetivo supuesto.
    b = odds - 1.0
    base_ev = prob_win * b - (1.0 - prob_win)
    # EV = base_ev + push; f*b*(1-push) = base_ev + push
    # -> push = (f*b - base_ev)/(1 + f*b).
    f = TARGET_KELLY
    push_needed = (f * b - base_ev) / (1.0 + f * b)
    return {"chosen": chosen, "plain": plain,
            "target_kelly": TARGET_KELLY,
            "breakeven_push_for_target": push_needed,
            "ladder": [push_terms(q, prob_win, odds)
                       for q in LADDER_PUSH]}
