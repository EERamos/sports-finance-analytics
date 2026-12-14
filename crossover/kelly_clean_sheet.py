"""Kelly porteria a cero / clean sheet (ola 59).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del ultimo goleador supuesto
(ola 58) y de ambos marcan supuesto (BTTS): aqui la
linea supuesta es que un equipo supuesto NO reciba
supuesto gol supuesto. Con Poisson supuesto
independiente supuesto, la porteria supuesta a cero
supuesta del local supuesto depende supuesto solo del
lambda supuesto rival supuesto (exp(-lambda supuesto
rival supuesto)), la del visitante supuesto solo del
lambda supuesto local supuesto, ambas supuestas a cero
supuesto es el 0-0 supuesto y ninguna supuesta a cero
supuesta es ambos marcan supuesto. Las cuatro lineas
supuestas forman una particion supuesta con solape
supuesto: ambas supuestas vive supuesta dentro de las
dos porterias supuestas, asi que los Kelly supuestos
NO se suman supuestos.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto; local supuesto a cero supuesto
a cuota supuesta 3,30 supuesta, visitante supuesto a
cero supuesto a 4,90 supuesta, ambas supuestas a cero
supuesto a 15,50 supuesta, ninguna supuesta a cero
supuesta a 1,88 supuesta): local supuesto 31,66 %
supuesto con Kelly supuesto 1,95 % supuesto, visitante
supuesto 21,22 % supuesto con 1,03 % supuesto, ambas
supuestas 6,72 % supuesto con 0,29 % supuesto y
ninguna supuesta 53,83 % supuesto con 1,37 % supuesto.
Cuotas supuestas de equilibrio supuesto: 3,158
supuesta / 4,711 supuesta / 14,880 supuesta / 1,858
supuesta. Declarado: Poisson supuesto independiente
supuesto sin correlacion supuesta de marcador supuesto
ni estado supuesto de partido supuesto; cuotas
supuestas fijas supuestas al mover supuesto el lambda
supuesto rival supuesto (la porteria supuesta del
visitante supuesto ni se entera supuesta). Educacion,
no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
# (clave, cuota supuesta)
LINES = (("local", 3.30),
         ("visitante", 4.90),
         ("ambas", 15.50),
         ("ninguna", 1.88))
LADDER_RIVAL = (0.75, 0.95, 1.15, 1.35, 1.55)


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    local = math.exp(-rival_lambda)
    visitante = math.exp(-team_lambda)
    return {"local": local,
            "visitante": visitante,
            "ambas": local * visitante,
            "ninguna": (1.0 - local) * (1.0 - visitante)}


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
            "ladder": [{"rival_lambda": x,
                        **{row[0]: line_terms(
                            row[0], team_lambda, x)
                           for row in LINES}}
                       for x in LADDER_RIVAL]}
