"""Kelly marcador exacto / correct score (ola 55).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del BTTS supuesto (ola 54, ambos
supuestos marcan supuesto) y del over/under supuesto
(ola 53): aqui el marcador supuesto exacto supuesto,
que exige acertar los dos goles supuestos a la vez; su
probabilidad supuesta es el producto supuesto de dos
Poisson supuestos independientes supuestos y por eso
hasta el marcador supuesto mas probable supuesto es
improbable supuesto. Kelly supuesto castiga eso: con
cuotas supuestas largas supuestas, una ventaja supuesta
positiva supuesta todavia deja un stake supuesto
minusculo supuesto.

Titular con supuestos por defecto (lambda supuesto
local supuesto 1,55 supuesto, lambda supuesto
visitante supuesto 1,15 supuesto; cuotas supuestas
1-0 supuesto 10,50 supuesta, 2-1 supuesto 11,50
supuesta, 1-1 supuesto 8,00 supuesta, 2-0 supuesto
13,00 supuesta, 0-0 supuesto 15,50 supuesta): el
marcador supuesto mas probable supuesto es el 1-1
supuesto (11,98 % supuesto) y su Kelly supuesto es
0,00 % supuesto a cuota supuesta 8,00 supuesta; el
1-0 supuesto (10,42 % supuesto) concentra el Kelly
supuesto mayor supuesto, apenas 0,99 % supuesto, y el
2-1 supuesto 0,64 % supuesto. Los cinco marcadores
supuestos suman solo 46,47 % supuesto de probabilidad
supuesta. Cuotas supuestas de equilibrio supuesto:
9,600 supuesta / 10,771 supuesta / 8,348 supuesta /
12,387 supuesta / 14,880 supuesta. Declarado: Poisson
supuesto independiente supuesto sin correlacion
supuesta de marcador supuesto ni sobredispersion
supuesta, cuotas supuestas fijas supuestas al mover
supuesto lambda supuesto, sin comision supuesta ni
limites supuestos. Educacion, no consejo.
"""
import math

LAMBDA_HOME = 1.55   # goles supuestos local supuesto
LAMBDA_AWAY = 1.15   # goles supuestos visitante supuesto
# (clave, goles supuestos local, visitante, cuota supuesta)
LINES = (("1-0", 1, 0, 10.50), ("2-1", 2, 1, 11.50),
         ("1-1", 1, 1, 8.00), ("2-0", 2, 0, 13.00),
         ("0-0", 0, 0, 15.50))
LADDER_HOME = (1.15, 1.35, 1.55, 1.75, 1.95)


def _poisson_pmf(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def probabilities(lam_home=LAMBDA_HOME,
                  lam_away=LAMBDA_AWAY):
    if lam_home <= 0 or lam_away <= 0:
        raise ValueError("lambdas supuestos positivos")
    return {key: _poisson_pmf(lam_home, h)
            * _poisson_pmf(lam_away, a)
            for key, h, a, _odds in LINES}


def line_terms(key, lam_home=LAMBDA_HOME,
               lam_away=LAMBDA_AWAY):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("marcador supuesto no soportado")
    odds = match[0][3]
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
    chosen = {row[0]: line_terms(row[0], lam_home,
                                  lam_away)
              for row in LINES}
    return {"lam_home": lam_home, "lam_away": lam_away,
            "chosen": chosen,
            "top5_prob": sum(t["prob"]
                             for t in chosen.values()),
            "ladder": [{"lam_home": x,
                        **{row[0]: line_terms(row[0], x,
                                              lam_away)
                           for row in LINES}}
                       for x in LADDER_HOME]}
