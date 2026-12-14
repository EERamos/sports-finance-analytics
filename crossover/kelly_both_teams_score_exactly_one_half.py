"""Kelly ambos equipos marcan en exactamente una mitad /
both teams score in exactly one half (ola 80).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: en exactamente una
mitad supuesta, ambos equipos supuestos marcan supuesto
(cada uno supuesto al menos un gol supuesto en esa
misma mitad supuesta) y en la otra mitad supuesta no
marcan supuesto los dos supuestos. La familia supuesta
pregunta primera mitad supuesta (ambos supuestos en la
primera supuesta y no ambos supuestos en la segunda
supuesta), segunda mitad supuesta simetrica, exactamente
una mitad supuesta (la union disjunta de las dos
anteriores) y ambas mitades supuestas como contraste.
Distinto de ambos equipos supuestos marcan supuesto en
una mitad supuesta (ola 73, ahi alguna mitad supuesta
cuenta aunque pase en las dos supuestas) y de gol
supuesto en exactamente una mitad supuesta (ola 71, ahi
basta un equipo supuesto). Con Poisson supuesto
independiente supuesto por mitad supuesta, si p1/p2 son
las probabilidades supuestas de que ambos supuestos
marquen supuesto en cada mitad supuesta, exactamente
una mitad supuesta es p1(1-p2) + p2(1-p1).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; exactamente primera
mitad supuesta a cuota supuesta 6,90 supuesta,
exactamente segunda mitad supuesta a 4,80 supuesta,
exactamente una mitad supuesta a 2,85 supuesta, ambas
mitades supuestas a 19,0 supuesta): ambos supuestos
marcan supuesto en exactamente una mitad supuesta
36,27 % supuesto con Kelly supuesto 1,82 % supuesto;
exactamente primera mitad supuesta 14,83 % supuesto
con 0,40 % supuesto, exactamente segunda mitad
supuesta 21,43 % supuesto con 0,76 % supuesto y ambas
mitades supuestas 5,46 % supuesto con 0,20 % supuesto.
Cuotas supuestas de equilibrio supuesto: 6,742
supuesta / 4,665 supuesta / 2,757 supuesta / 18,331
supuesta. La suma supuesta de exactamente una mitad
supuesta y ambas mitades supuestas es el evento
supuesto de la ola 73 (41,72 % supuesto), declarado.
Declarado:
Poisson supuesto independiente supuesto por mitad
supuesta sin correlacion supuesta ni estado supuesto de
marcador supuesto; cuotas supuestas fijas supuestas al
mover supuesta la fraccion supuesta. Educacion, no
consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("ambos_marcan_exactamente_primera_mitad", 6.90),
         ("ambos_marcan_exactamente_segunda_mitad", 4.80),
         ("ambos_marcan_exactamente_una_mitad", 2.85),
         ("ambos_marcan_ambas_mitades", 19.0))
LADDER_SHARE = (0.35, 0.40, 0.45, 0.50, 0.55)


def _poisson(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA,
                  first_half_share=FIRST_HALF_SHARE):
    if team_lambda <= 0 or rival_lambda < 0 \
            or not 0.0 < first_half_share < 1.0:
        raise ValueError("supuestos positivos, fraccion en (0,1)")
    f = first_half_share
    out = {"ambos_marcan_exactamente_primera_mitad": 0.0,
           "ambos_marcan_exactamente_segunda_mitad": 0.0,
           "ambos_marcan_exactamente_una_mitad": 0.0,
           "ambos_marcan_ambas_mitades": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            first = a >= 1 and b >= 1
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    second = c >= 1 and d >= 1
                    if first and not second:
                        out["ambos_marcan_exactamente_primera_mitad"] += p
                    if second and not first:
                        out["ambos_marcan_exactamente_segunda_mitad"] += p
                    if first != second:
                        out["ambos_marcan_exactamente_una_mitad"] += p
                    if first and second:
                        out["ambos_marcan_ambas_mitades"] += p
    return out


def line_terms(key, first_half_share=FIRST_HALF_SHARE):
    odds = dict(LINES).get(key)
    if odds is None:
        raise ValueError("linea supuesta no soportada")
    prob = probabilities(first_half_share=first_half_share)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    return {"key": key, "odds": odds, "prob": prob,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob}


def analyze(first_half_share=FIRST_HALF_SHARE):
    if not 0.0 < first_half_share < 1.0:
        raise ValueError("fraccion supuesta en (0,1)")
    return {"team_lambda": TEAM_LAMBDA,
            "rival_lambda": RIVAL_LAMBDA,
            "first_half_share": first_half_share,
            "chosen": {k: line_terms(k, first_half_share)
                       for k, _o in LINES},
            "all": probabilities(
                first_half_share=first_half_share),
            "ladder": [{"first_half_share": x,
                        **{k: line_terms(k, x)
                           for k, _o in LINES}}
                       for x in LADDER_SHARE]}
