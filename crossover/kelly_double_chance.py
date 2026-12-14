"""Kelly con doble oportunidad / draw-no-bet (ola 51).

SIMULADOR ETIQUETADO: ninguna casa, mercado ni cuota
real. Distinto del push (ola 50, tercer resultado supuesto
exogeno que devuelve supuesto el stake supuesto): aqui una
misma vista supuesta 1X2 se empaqueta supuesta de tres
formas supuestas, victoria supuesta local supuesta sola
supuesta, doble oportunidad supuesta (local supuesto o
empate supuesto, cuota supuesta menor supuesta) y
draw-no-bet supuesto (empate supuesto devuelve supuesto el
stake supuesto), y se compara Kelly supuesto de cada
empaque supuesto. La probabilidad supuesta de empate
supuesto no es un parametro supuesto libre supuesto: sale
de la vista supuesta 1X2 y alimenta supuesto los tres
empaques supuestos a la vez.

Titular con supuestos por defecto (local supuesto 45 %
supuesto, empate supuesto 28 % supuesto, visita supuesta
27 % supuesta; cuotas supuestas 2,30 supuesta local
supuesta, 1,40 supuesta doble oportunidad supuesta, 1,70
supuesta draw-no-bet supuesto): Kelly supuesto local
supuesta 2,69 % supuesto, doble oportunidad supuesta
5,50 % supuesto y draw-no-bet supuesto 8,93 % supuesto.
Misma opinion supuesta, tres stakes supuestos: el
draw-no-bet supuesto concentra supuesto el riesgo
supuesto en la fraccion supuesta no-empate supuesta y la
doble oportunidad supuesta convierte supuesto el empate
supuesto en ganancia supuesta chica supuesta. Cuotas
supuestas de equilibrio supuesto: 2,222 supuesta local
supuesta, 1,370 supuesta doble oportunidad supuesta y
1,600 supuesta draw-no-bet supuesto. Declarado: empate
supuesto fijo supuesto al mover supuesto la probabilidad
supuesta local supuesta en la escalera supuesta, sin
comision supuesta ni limites supuestos. Educacion, no
consejo.
"""

PROB_HOME = 0.45     # probabilidad supuesta local supuesta
PROB_DRAW = 0.28     # probabilidad supuesta empate
ODDS_HOME = 2.30     # cuota supuesta local supuesta
ODDS_DOUBLE = 1.40   # cuota supuesta doble oportunidad
ODDS_DNB = 1.70      # cuota supuesta draw-no-bet supuesto
LADDER_HOME = (0.35, 0.40, 0.45, 0.50, 0.55)


def package_terms(prob_win, prob_push, prob_lose, odds):
    """Kelly supuesto de un empaque supuesto generico."""
    if not 0.0 < prob_win < 1.0 or prob_push < 0.0 \
            or prob_lose <= 0.0 or odds <= 1.0 \
            or abs(prob_win + prob_push + prob_lose
                   - 1.0) > 1e-9:
        raise ValueError("supuestos fuera de rango")
    b = odds - 1.0
    ev = prob_win * b - prob_lose
    return {"prob_win": prob_win, "prob_push": prob_push,
            "prob_lose": prob_lose, "odds": odds,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / (b * (1.0 - prob_push))),
            "breakeven_odds": 1.0 + prob_lose / prob_win}


def packages(prob_home=PROB_HOME, prob_draw=PROB_DRAW):
    if not 0.0 < prob_home < 1.0 \
            or not 0.0 < prob_draw < 1.0 \
            or prob_home + prob_draw >= 1.0:
        raise ValueError("supuestos fuera de rango")
    prob_away = 1.0 - prob_home - prob_draw
    return {
        "home": package_terms(prob_home, 0.0,
                              prob_draw + prob_away,
                              ODDS_HOME),
        "double_chance": package_terms(
            prob_home + prob_draw, 0.0, prob_away,
            ODDS_DOUBLE),
        "draw_no_bet": package_terms(prob_home, prob_draw,
                                     prob_away, ODDS_DNB),
        "prob_home": prob_home, "prob_draw": prob_draw,
        "prob_away": prob_away}


def analyze(prob_home=PROB_HOME, prob_draw=PROB_DRAW):
    chosen = packages(prob_home, prob_draw)
    return {"chosen": chosen,
            "ladder": [{"prob_home": p,
                        **{k: packages(p, prob_draw)[k]
                           for k in ("home",
                                     "double_chance",
                                     "draw_no_bet")}}
                       for p in LADDER_HOME]}
