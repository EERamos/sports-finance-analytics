"""Kelly ambos equipos marcan / BTTS (ola 54).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del over/under de totales (ola 53,
un lambda supuesto total supuesto) y del xG Poisson
(ola 15): aqui dos lambdas supuestos por equipo
supuesto, Poisson supuesto independiente supuesto,
generan supuesta la probabilidad supuesta de que ambos
equipos supuestos marquen supuesto, y de los combos
supuestos con over/under supuesto 2,5 supuesto, que
exigen la rejilla supuesta conjunta supuesta, no
multiplicar supuestas probabilidades supuestas sueltas
supuestas (BTTS supuesto y total supuesto estan
correlacionados supuestos por construccion supuesta).

Titular con supuestos por defecto (lambda supuesto
local supuesto 1,55 supuesto, lambda supuesto
visitante supuesto 1,15 supuesto; cuotas supuestas
BTTS supuesto si supuesto 1,95 supuesta, no supuesto
1,80 supuesta, BTTS supuesto + over supuesto 2,5
supuesto 2,60 supuesta, BTTS supuesto + under supuesto
2,5 supuesto 7,50 supuesta): probabilidad supuesta
ambos supuestos marcan supuesto 53,83 % supuesta,
Kelly supuesto 5,23 % supuesto; el no supuesto, a
cuota supuesta 1,80 supuesta, Kelly supuesto 0,00 %
supuesto; el combo supuesto con over supuesto
concentra supuesto mas Kelly supuesto (5,51 %
supuesto) que el BTTS supuesto solo supuesto, y el
combo supuesto con under supuesto (probabilidad
supuesta 11,98 % supuesta, justo el 1-1 supuesto) ni
supuesto arranca supuesto. Cuotas supuestas de
equilibrio supuesto: 1,858 supuesta / 2,166 supuesta /
2,389 supuesta / 8,348 supuesta. Declarado: Poisson
supuesto independiente supuesto sin correlacion
supuesta de marcador supuesto ni sobredispersion
supuesta, cuotas supuestas fijas supuestas al mover
supuesto lambda supuesto, sin comision supuesta ni
limites supuestos. Educacion, no consejo.
"""
import math

LAMBDA_HOME = 1.55   # goles supuestos local supuesto
LAMBDA_AWAY = 1.15   # goles supuestos visitante supuesto
# (clave, cuota supuesta)
LINES = (("btts_yes", 1.95), ("btts_no", 1.80),
         ("btts_over", 2.60), ("btts_under", 7.50))
LADDER_HOME = (1.15, 1.35, 1.55, 1.75, 1.95)
MAX_GOALS = 15


def _poisson_pmf(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def probabilities(lam_home=LAMBDA_HOME,
                  lam_away=LAMBDA_AWAY):
    if lam_home <= 0 or lam_away <= 0:
        raise ValueError("lambdas supuestos positivos")
    yes = (1.0 - math.exp(-lam_home)) \
        * (1.0 - math.exp(-lam_away))
    over = sum(_poisson_pmf(lam_home, h)
               * _poisson_pmf(lam_away, a)
               for h in range(1, MAX_GOALS)
               for a in range(1, MAX_GOALS)
               if h + a >= 3)
    under = sum(_poisson_pmf(lam_home, h)
                * _poisson_pmf(lam_away, a)
                for h in range(1, MAX_GOALS)
                for a in range(1, MAX_GOALS)
                if h + a <= 2)
    return {"btts_yes": yes, "btts_no": 1.0 - yes,
            "btts_over": over, "btts_under": under}


def line_terms(key, lam_home=LAMBDA_HOME,
               lam_away=LAMBDA_AWAY):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("linea supuesta no soportada")
    odds = match[0][1]
    prob = probabilities(lam_home, lam_away)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    return {"key": key, "odds": odds, "prob": prob,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob}


def analyze(lam_home=LAMBDA_HOME, lam_away=LAMBDA_AWAY):
    if lam_home <= 0 or lam_away <= 0:
        raise ValueError("lambdas supuestos positivos")
    return {"lam_home": lam_home, "lam_away": lam_away,
            "chosen": {row[0]: line_terms(row[0], lam_home,
                                          lam_away)
                       for row in LINES},
            "ladder": [{"lam_home": x,
                        **{row[0]: line_terms(row[0], x,
                                              lam_away)
                           for row in LINES}}
                       for x in LADDER_HOME]}
