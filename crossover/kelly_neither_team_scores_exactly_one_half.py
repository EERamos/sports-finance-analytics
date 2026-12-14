"""Kelly ninguno marca en exactamente una mitad /
neither team scores in exactly one half (ola 81).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: en exactamente una
mitad supuesta ninguno supuesto marca supuesto (mitad
supuesta 0-0 supuesta) y en la otra mitad supuesta al
menos un equipo supuesto marca supuesto. La familia
supuesta pregunta exactamente primera mitad supuesta
sin gol supuesto, exactamente segunda mitad supuesta
simetrica, exactamente una mitad supuesta sin gol
supuesto (la union disjunta de las dos anteriores) y
ninguno supuesto en ambas mitades supuestas (partido
supuesto 0-0 supuesto) como contraste. Distinto de
ninguno supuesto marca supuesto en una mitad supuesta
(ola 74, ahi alguna mitad supuesta 0-0 supuesta cuenta
aunque pase en las dos supuestas) y de ambos equipos
supuestos marcan supuesto en exactamente una mitad
supuesta (ola 80, el espejo con gol supuesto de los dos
supuestos). Con Poisson supuesto independiente supuesto
por mitad supuesta, si q1/q2 son las probabilidades
supuestas de mitad supuesta sin gol supuesto,
exactamente una mitad supuesta es q1(1-q2) + q2(1-q1).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; exactamente primera
mitad supuesta sin gol supuesto a cuota supuesta 4,55
supuesta, exactamente segunda mitad supuesta a 6,60
supuesta, exactamente una mitad supuesta a 2,70
supuesta, ambas mitades supuestas sin gol supuesto a
15,5 supuesta): ninguno supuesto marca supuesto en
exactamente una mitad supuesta 38,88 % supuesto con
Kelly supuesto 2,93 % supuesto; exactamente primera
mitad supuesta 22,95 % supuesto con 1,25 % supuesto,
exactamente segunda mitad supuesta 15,93 % supuesto
con 0,92 % supuesto y ambas mitades supuestas 6,72 %
supuesto con 0,29 % supuesto. Cuotas supuestas de
equilibrio supuesto: 4,357 supuesta / 6,278 supuesta /
2,572 supuesta / 14,880 supuesta. La suma supuesta de
exactamente una mitad supuesta y ambas mitades
supuestas es el evento supuesto de la ola 74 (45,60 %
supuesto), declarado. Declarado: Poisson supuesto
independiente supuesto por mitad supuesta sin
correlacion supuesta ni estado supuesto de marcador
supuesto; cuotas supuestas fijas supuestas al mover
supuesta la fraccion supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("ninguno_exactamente_primera_mitad", 4.55),
         ("ninguno_exactamente_segunda_mitad", 6.60),
         ("ninguno_exactamente_una_mitad", 2.70),
         ("ninguno_ambas_mitades", 15.5))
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
    out = {"ninguno_exactamente_primera_mitad": 0.0,
           "ninguno_exactamente_segunda_mitad": 0.0,
           "ninguno_exactamente_una_mitad": 0.0,
           "ninguno_ambas_mitades": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            first = a == 0 and b == 0
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    second = c == 0 and d == 0
                    if first and not second:
                        out["ninguno_exactamente_primera_mitad"] += p
                    if second and not first:
                        out["ninguno_exactamente_segunda_mitad"] += p
                    if first != second:
                        out["ninguno_exactamente_una_mitad"] += p
                    if first and second:
                        out["ninguno_ambas_mitades"] += p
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
