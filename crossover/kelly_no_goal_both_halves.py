"""Kelly sin gol en ambas mitades / no goal both
halves (ola 68).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "sin gol supuesto en
ambas mitades supuestas" es el NO supuesto del mercado
supuesto gol supuesto en ambas supuestas, basta una
mitad supuesta sin gol supuesto (no exige supuesto que
ambas supuestas queden sin gol supuesto; eso es la linea
supuesta ambas mitades supuestas sin gol supuesto, el
0-0 supuesto). Distinto de gol supuesto en ambas
supuestas (ola 67, el SI supuesto): aqui la familia
supuesta es sin gol supuesto en ambas supuestas (el NO
supuesto), gol supuesto en ambas supuestas,
exactamente una mitad supuesta sin gol supuesto y ambas
mitades supuestas sin gol supuesto. Con Poisson
supuesto independiente supuesto por mitad supuesta, el
NO supuesto es minimo supuesto al 50 % supuesto y
simetrico supuesto (espejo supuesto del SI supuesto,
maximo supuesto al 50 % supuesto), y ambas mitades
supuestas sin gol supuesto no se mueve supuesto con la
fraccion supuesta.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; sin gol supuesto en
ambas supuestas a cuota supuesta 2,25 supuesta, gol
supuesto en ambas supuestas a 1,86 supuesta,
exactamente una mitad supuesta sin gol supuesto a 2,60
supuesta, ambas mitades supuestas sin gol supuesto a
15,2 supuesta): sin gol supuesto en ambas supuestas
45,60 % supuesto con Kelly supuesto 2,08 % supuesto,
gol supuesto en ambas supuestas 54,40 % supuesto con
1,38 % supuesto, exactamente una supuesta 38,88 %
supuesto con 0,68 % supuesto y ambas sin gol supuesto
6,72 % supuesto con 0,15 % supuesto. Cuotas supuestas
de equilibrio supuesto: 2,193 supuesta / 1,838 supuesta
/ 2,572 supuesta / 14,880 supuesta. Declarado: Poisson
supuesto independiente supuesto por mitad supuesta sin
correlacion supuesta ni estado supuesto de marcador
supuesto; cuotas supuestas fijas supuestas al mover
supuesta la fraccion supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("sin_gol_en_ambas", 2.25),
         ("gol_en_ambas", 1.86),
         ("exactamente_una_sin_gol", 2.60),
         ("ambas_sin_gol", 15.2))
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
    out = {"sin_gol_en_ambas": 0.0,
           "gol_en_ambas": 0.0,
           "exactamente_una_sin_gol": 0.0,
           "ambas_sin_gol": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    first = a + b > 0
                    second = c + d > 0
                    if not (first and second):
                        out["sin_gol_en_ambas"] += p
                    if first and second:
                        out["gol_en_ambas"] += p
                    if first != second:
                        out["exactamente_una_sin_gol"] += p
                    if not first and not second:
                        out["ambas_sin_gol"] += p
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
