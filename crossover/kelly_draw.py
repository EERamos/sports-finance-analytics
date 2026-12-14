"""Kelly empate / draw (ola 61).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto de la doble oportunidad supuesta
(ola 51, el empate supuesto como cobertura supuesta) y
del marcador supuesto exacto supuesto (ola 55, un solo
marcador supuesto): aqui el empate supuesto es el
resultado supuesto comprado supuesto. Con Poisson
supuesto independiente supuesto, el empate supuesto
suma supuesta los marcadores supuestos k-k supuestos;
empate supuesto con goles supuestos resta supuesto el
0-0 supuesto, el 1-1 supuesto es una celda supuesta de
esa suma supuesta y sin empate supuesto es el
complemento supuesto.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto; empate supuesto a cuota
supuesta 4,10 supuesta, empate supuesto con goles
supuestos a 5,80 supuesta, 1-1 supuesto a 8,80
supuesta, sin empate supuesto a 1,34 supuesta): empate
supuesto 25,22 % supuesto con Kelly supuesto 1,10 %
supuesto, empate supuesto con goles supuestos
18,50 % supuesto con 1,52 % supuesto, 1-1 supuesto
11,98 % supuesto con 0,69 % supuesto y sin empate
supuesto 74,78 % supuesto con 0,60 % supuesto. Cuotas
supuestas de equilibrio supuesto: 3,965 supuesta /
5,405 supuesta / 8,348 supuesta / 1,337 supuesta. Al
subir supuesto el lambda supuesto rival supuesto hacia
el supuesto propio supuesto, el empate supuesto total
supuesto cae supuesto pero el empate supuesto con
goles supuestos sube supuesto: la composicion supuesta
se mueve supuesta aunque el titular supuesto apenas
supuesto. Declarado: Poisson supuesto independiente
supuesto sin correlacion supuesta de marcador
supuesto; cuotas supuestas fijas supuestas al mover
supuesto el lambda supuesto rival supuesto. Educacion,
no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
# (clave, cuota supuesta)
LINES = (("empate", 4.10),
         ("empate_con_goles", 5.80),
         ("uno_uno", 8.80),
         ("sin_empate", 1.34))
LADDER_RIVAL = (0.75, 0.95, 1.15, 1.35, 1.55)


def _poisson(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    empate = sum(_poisson(team_lambda, k)
                 * _poisson(rival_lambda, k)
                 for k in range(30))
    cero_cero = math.exp(-(team_lambda + rival_lambda))
    return {"empate": empate,
            "empate_con_goles": empate - cero_cero,
            "uno_uno": _poisson(team_lambda, 1)
            * _poisson(rival_lambda, 1),
            "sin_empate": 1.0 - empate}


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
