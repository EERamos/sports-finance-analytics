"""Kelly goleador en cualquier momento / anytime scorer
(ola 56).

SIMULADOR ETIQUETADO: ninguna casa, mercado, jugador,
equipo ni cuota real. Distinto del marcador exacto
supuesto (ola 55, acertar los dos goles supuestos) y del
BTTS supuesto (ola 54): aqui el jugador supuesto marca
supuesto al menos un gol supuesto en el partido supuesto.
Su lambda supuesto es la cuota supuesta del lambda
supuesto del equipo supuesto que se le asigna supuesto, y
P(marca supuesto) = 1 - exp(-lambda_jugador supuesto):
marcar supuesto dos veces supuesto no paga supuesto mas
supuesto, asi que la cola supuesta de Poisson supuesto se
desperdicia supuesta.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto; delantero supuesto cuota
supuesta 30 % supuesta a cuota supuesta 2,70 supuesta,
extremo supuesto 20 % supuesto a 4,00 supuesta,
mediocampista supuesto 12 % supuesto a 6,50 supuesta,
defensa supuesto 5 % supuesto a 13,00 supuesta): el
delantero supuesto marca supuesto 37,19 % supuesto pero
su Kelly supuesto es apenas 0,24 % supuesto, porque la
cuota supuesta ya lo sabe supuesto; el extremo supuesto
(26,66 % supuesto) concentra el Kelly supuesto mayor
supuesto, 2,21 % supuesto, y el defensa supuesto
(7,46 % supuesto) queda en 0,00 % supuesto. Cuotas
supuestas de equilibrio supuesto: 2,689 supuesta /
3,752 supuesta / 5,892 supuesta / 13,410 supuesta.
Declarado: Poisson supuesto sin minutos supuestos,
titularidad supuesta, penaltis supuestos ni correlacion
supuesta entre jugadores supuestos; cuotas supuestas
fijas supuestas al mover supuesto el lambda supuesto.
Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55   # goles supuestos equipo supuesto
# (clave, cuota supuesta del lambda supuesto, cuota supuesta)
LINES = (("delantero", 0.30, 2.70), ("extremo", 0.20, 4.00),
         ("mediocampista", 0.12, 6.50),
         ("defensa", 0.05, 13.00))
LADDER_TEAM = (1.15, 1.35, 1.55, 1.75, 1.95)


def probabilities(team_lambda=TEAM_LAMBDA):
    if team_lambda <= 0:
        raise ValueError("lambda supuesto positivo")
    return {key: 1.0 - math.exp(-team_lambda * share)
            for key, share, _odds in LINES}


def line_terms(key, team_lambda=TEAM_LAMBDA):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("jugador supuesto no soportado")
    odds = match[0][2]
    prob = probabilities(team_lambda)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    return {"key": key, "share": match[0][1], "odds": odds,
            "player_lambda": team_lambda * match[0][1],
            "prob": prob, "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob}


def analyze(team_lambda=TEAM_LAMBDA):
    if team_lambda <= 0:
        raise ValueError("lambda supuesto positivo")
    chosen = {row[0]: line_terms(row[0], team_lambda)
              for row in LINES}
    return {"team_lambda": team_lambda, "chosen": chosen,
            "ladder": [{"team_lambda": x,
                        **{row[0]: line_terms(row[0], x)
                           for row in LINES}}
                       for x in LADDER_TEAM]}
