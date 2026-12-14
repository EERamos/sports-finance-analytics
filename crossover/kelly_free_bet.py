"""Kelly con apuesta gratis / free bet (ola 46), simulador.

SIMULADOR ETIQUETADO: ninguna casa, token ni cuota real.
Distinto del bono de deposito (ola 45, rollover supuesto):
aqui el token supuesto es una apuesta supuesta cuyo stake
supuesto NO se devuelve si gana (stake-not-returned
supuesto). Su valor supuesto no es el titular supuesto:
es stake supuesto x (cuota supuesta - 1) x probabilidad
supuesta de ganar. Con probabilidad supuesta igual a la
implicita supuesta menos un margen supuesto, convertir
mas exige cuota supuesta mas larga, y mas varianza
supuesta, que Kelly castiga si el token supuesto se
cuenta como bankroll supuesto.

Titular con supuestos por defecto (token supuesto $100
supuestos, cuota supuesta decimal 4,0 supuesta, margen
supuesto 5 % supuesto, probabilidad supuesta 23,75 %
supuesta): valor supuesto esperado $71,25 supuestos,
conversion supuesta 71,25 % supuesta del titular
supuesto. A cuota supuesta 2,0 supuesta convierte solo
47,5 % supuesto; a 10,0 supuesta, 85,5 % supuesto. La
cuota supuesta de equilibrio para convertir 70 %
supuesto es 3,80 supuesta. Si el stake supuesto si se
devolviera supuesto, el mismo token supuesto valdria
$95,00 supuestos brutos supuestos: la letra chica
supuesta manda. Declarado: sin cobertura supuesta
(hedging supuesto), sin limites supuestos de cuota ni
expiracion supuesta. Educacion, no consejo.
"""

TOKEN = 100.0        # $ supuestos del token supuesto
ODDS = 4.0           # cuota supuesta decimal supuesta
EDGE = 0.05          # margen supuesto sobre la implicita
TARGET_CONVERSION = 0.70
LADDER_ODDS = (1.5, 2.0, 3.0, 4.0, 6.0, 10.0)


def free_bet_value(odds=ODDS, token=TOKEN, edge=EDGE,
                   stake_returned=False):
    """Valor supuesto esperado del token supuesto."""
    if odds <= 1.0 or token <= 0 \
            or not 0.0 <= edge < 1.0:
        raise ValueError("supuestos fuera de rango")
    prob = (1.0 - edge) / odds
    payout = token * odds if stake_returned \
        else token * (odds - 1.0)
    value = payout * prob
    return {"odds": odds, "token": token, "prob": prob,
            "payout_if_wins": payout,
            "expected_value": value,
            "conversion": value / token}


def analyze(odds=ODDS, token=TOKEN, edge=EDGE):
    if odds <= 1.0 or token <= 0 or not 0.0 <= edge < 1.0:
        raise ValueError("supuestos fuera de rango")
    chosen = free_bet_value(odds, token, edge)
    # (1-edge)(1-1/o) = target  ->  o de equilibrio.
    denom = 1.0 - TARGET_CONVERSION / (1.0 - edge)
    return {"chosen": chosen, "token": token,
            "edge": edge,
            "target_conversion": TARGET_CONVERSION,
            "breakeven_odds_for_target":
                1.0 / denom if denom > 0 else None,
            "stake_returned_value":
                free_bet_value(odds, token, edge,
                               stake_returned=True)
                ["expected_value"],
            "ladder": [free_bet_value(o, token, edge)
                       for o in LADDER_ODDS]}
