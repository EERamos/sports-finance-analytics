"""Kelly ganar a cero / win to nil (ola 60).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto de porteria supuesta a cero
supuesta (ola 59, clean sheet supuesto, que incluye
supuesto el 0-0 supuesto): aqui la linea supuesta exige
supuesto ganar supuesto Y no recibir supuesto gol
supuesto. Con Poisson supuesto independiente supuesto,
ganar supuesto a cero supuesto del local supuesto es
(1-exp(-lambda supuesto local supuesto)) por
exp(-lambda supuesto rival supuesto): el 0-0 supuesto
ya no paga supuesto. Local supuesto y visitante
supuesto a cero supuesto son disjuntos supuestos, asi
que cualquiera supuesto a cero supuesto es su suma
supuesta y ninguno supuesto a cero supuesto es el
complemento supuesto (empate supuesto, ambos marcan
supuesto o ganar supuesto recibiendo supuesto).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto; local supuesto a cero supuesto
a cuota supuesta 4,30 supuesta, visitante supuesto a
6,60 supuesta, cualquiera supuesto a 2,62 supuesta,
ninguno supuesto a 1,68 supuesta): local supuesto
24,94 % supuesto con Kelly supuesto 2,20 % supuesto,
visitante supuesto 14,50 % supuesto con Kelly
supuesto 0 % supuesto (su cuota supuesta 6,60
supuesta queda bajo supuesta el equilibrio supuesto
6,895 supuesto), cualquiera supuesto 39,45 %
supuesto con 2,07 % supuesto y ninguno supuesto
60,55 % supuesto con 2,54 % supuesto. Cuotas
supuestas de equilibrio supuesto: 4,009 supuesta /
6,895 supuesta / 2,535 supuesta / 1,651 supuesta.
Declarado: Poisson supuesto independiente supuesto sin
correlacion supuesta de marcador supuesto; cuotas
supuestas fijas supuestas al mover supuesto el lambda
supuesto rival supuesto. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
# (clave, cuota supuesta)
LINES = (("local", 4.30),
         ("visitante", 6.60),
         ("cualquiera", 2.62),
         ("ninguno", 1.68))
LADDER_RIVAL = (0.75, 0.95, 1.15, 1.35, 1.55)


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    local = (1.0 - math.exp(-team_lambda)) \
        * math.exp(-rival_lambda)
    visitante = (1.0 - math.exp(-rival_lambda)) \
        * math.exp(-team_lambda)
    return {"local": local,
            "visitante": visitante,
            "cualquiera": local + visitante,
            "ninguno": 1.0 - local - visitante}


def line_terms(key, team_lambda=TEAM_LAMBDA,
               rival_lambda=RIVAL_LAMBDA):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("linea supuesta no soportada")
    _key, odds = match[0]
    prob = probabilities(team_lambda, rival_lambda)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    return {"key": key, "odds": odds, "prob": prob,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob}


def analyze(team_lambda=TEAM_LAMBDA,
            rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    chosen = {row[0]: line_terms(row[0], team_lambda,
                                  rival_lambda)
              for row in LINES}
    return {"team_lambda": team_lambda,
            "rival_lambda": rival_lambda,
            "chosen": chosen,
            "no_goal_prob": math.exp(
                -(team_lambda + rival_lambda)),
            "clean_sheet_local": math.exp(-rival_lambda),
            "ladder": [{"rival_lambda": x,
                        **{row[0]: line_terms(
                            row[0], team_lambda, x)
                           for row in LINES}}
                       for x in LADDER_RIVAL]}
