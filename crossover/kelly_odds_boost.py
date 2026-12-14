"""Kelly con odds boost / cuota mejorada (ola 48).

SIMULADOR ETIQUETADO: ninguna casa, promocion ni cuota
real. Distinto del cashback (ola 47, recorta la perdida
supuesta) y de la apuesta gratis (ola 46, token
supuesto): aqui un boost supuesto mejora la cuota
supuesta sobre la ganancia supuesta neta supuesta, asi
que Kelly supuesto sube por el lado supuesto de ganar
supuesto, no por el de perder supuesto. La cuota
supuesta mejorada supuesta es 1 + (cuota supuesta - 1)
x (1 + boost supuesto).

Titular con supuestos por defecto (probabilidad
supuesta 55 % supuesta, cuota supuesta decimal 2,0
supuesta, boost supuesto 25 % supuesto sobre la
ganancia supuesta neta supuesta): la cuota supuesta
mejorada supuesta es 2,25 supuesta, Kelly supuesto
sube de 10,00 % supuesto a 19,00 % supuesto y el valor
supuesto esperado supuesto de 0,100 supuesto a 0,238
supuesto por unidad supuesta. La probabilidad supuesta
de equilibrio supuesto baja de 50,00 % supuesta a
44,44 % supuesta. Para Kelly supuesto 20 % supuesto
haria falta un boost supuesto de 28,57 % supuesto.
Declarado: boost supuesto sin tope supuesto de stake
supuesto, sin limite supuesto de ganancia supuesta y
aplicado supuesto a cada apuesta supuesta; un boost
supuesto real con tope supuesto valdria menos
supuesto y el stake supuesto optimo supuesto podria
chocar con el tope supuesto. Educacion, no consejo.
"""

PROB = 0.55          # probabilidad supuesta de ganar
ODDS = 2.0           # cuota supuesta decimal supuesta
BOOST = 0.25         # boost supuesto sobre ganancia neta
TARGET_KELLY = 0.20
LADDER_BOOST = (0.0, 0.10, 0.25, 0.50, 1.0)


def boost_terms(boost=BOOST, prob=PROB, odds=ODDS):
    """Kelly supuesto y valor supuesto con odds boost."""
    if boost < 0.0 or not 0.0 < prob < 1.0 or odds <= 1.0:
        raise ValueError("supuestos fuera de rango")
    b = (odds - 1.0) * (1.0 + boost)
    boosted_odds = 1.0 + b
    ev = prob * b - (1.0 - prob)
    kelly = ev / b if b else 0.0
    return {"boost": boost, "prob": prob, "odds": odds,
            "boosted_odds": boosted_odds,
            "ev_per_unit": ev,
            "kelly": max(0.0, kelly),
            "breakeven_prob": 1.0 / boosted_odds}


def analyze(boost=BOOST, prob=PROB, odds=ODDS):
    chosen = boost_terms(boost, prob, odds)
    plain = boost_terms(0.0, prob, odds)
    # f = p - q/b = target -> b = q/(p-target).
    if prob <= TARGET_KELLY:
        raise ValueError("probabilidad supuesta bajo el objetivo")
    b_needed = (1.0 - prob) / (prob - TARGET_KELLY)
    return {"chosen": chosen, "plain": plain,
            "target_kelly": TARGET_KELLY,
            "breakeven_boost_for_target":
                b_needed / (odds - 1.0) - 1.0,
            "ladder": [boost_terms(r, prob, odds)
                       for r in LADDER_BOOST]}
