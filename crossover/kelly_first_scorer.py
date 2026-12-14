"""Kelly primer goleador / first scorer (ola 57).

SIMULADOR ETIQUETADO: ninguna casa, mercado, jugador,
equipo ni cuota real. Distinto del goleador en cualquier
momento supuesto (ola 56, marcar supuesto al menos una
vez supuesta): aqui el jugador supuesto debe marcar
supuesto el PRIMER gol supuesto del partido supuesto, asi
que compite supuesto contra todos los demas goles
supuestos, incluidos los del rival supuesto. Con procesos
de Poisson supuestos independientes, P(primer gol
supuesto del jugador supuesto) = lambda_jugador supuesto
/ lambda_total supuesto x (1 - exp(-lambda_total
supuesto)); el termino entre parentesis es que haya
algun gol supuesto. El lambda supuesto del jugador
supuesto es su cuota supuesta del lambda supuesto de su
equipo supuesto (como en la ola 56).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, total supuesto 2,70 supuesto;
delantero supuesto cuota supuesta 30 % supuesta a cuota
supuesta 6,50 supuesta, extremo supuesto 20 % supuesto
a 10,00 supuesta, mediocampista supuesto 12 % supuesto
a 16,00 supuesta, defensa supuesto 5 % supuesto a 34,00
supuesta): el delantero supuesto abre supuesto el
marcador supuesto 16,06 % supuesto, menos de la mitad
supuesta de su 37,19 % supuesto de marcar supuesto en
cualquier momento supuesto, con Kelly supuesto 0,80 %
supuesto; el extremo supuesto (10,71 % supuesto) casi lo
empata supuesto en Kelly supuesto (0,79 % supuesto) y el
defensa supuesto queda en 0,00 % supuesto. Sin gol
supuesto: 6,72 % supuesto, y ahi pierden supuestas
todas las lineas supuestas. Cuotas supuestas de
equilibrio supuesto: 6,225 supuesta / 9,337 supuesta /
15,562 supuesta / 37,349 supuesta. Declarado: Poisson
supuesto sin minutos supuestos, titularidad supuesta,
penaltis supuestos, autogoles supuestos ni correlacion
supuesta; cuotas supuestas fijas supuestas al mover
supuesto el lambda supuesto rival supuesto. Educacion,
no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
# (clave, cuota supuesta del lambda supuesto, cuota supuesta)
LINES = (("delantero", 0.30, 6.50), ("extremo", 0.20, 10.00),
         ("mediocampista", 0.12, 16.00),
         ("defensa", 0.05, 34.00))
LADDER_RIVAL = (0.75, 0.95, 1.15, 1.35, 1.55)


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    total = team_lambda + rival_lambda
    any_goal = 1.0 - math.exp(-total)
    return {key: team_lambda * share / total * any_goal
            for key, share, _odds in LINES}


def line_terms(key, team_lambda=TEAM_LAMBDA,
               rival_lambda=RIVAL_LAMBDA):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("jugador supuesto no soportado")
    odds = match[0][2]
    prob = probabilities(team_lambda, rival_lambda)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    return {"key": key, "share": match[0][1], "odds": odds,
            "player_lambda": team_lambda * match[0][1],
            "prob": prob, "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob,
            "anytime_prob": 1.0 - math.exp(
                -team_lambda * match[0][1])}


def analyze(team_lambda=TEAM_LAMBDA,
            rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    chosen = {row[0]: line_terms(row[0], team_lambda,
                                  rival_lambda)
              for row in LINES}
    total = team_lambda + rival_lambda
    return {"team_lambda": team_lambda,
            "rival_lambda": rival_lambda, "chosen": chosen,
            "no_goal_prob": math.exp(-total),
            "ladder": [{"rival_lambda": x,
                        **{row[0]: line_terms(
                            row[0], team_lambda, x)
                           for row in LINES}}
                       for x in LADDER_RIVAL]}
