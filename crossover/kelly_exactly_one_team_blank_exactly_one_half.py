"""Kelly exactamente un equipo en blanco en
exactamente una mitad / exactly one team blank in
exactly one half (ola 84).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: EXACTAMENTE UN equipo
supuesto queda supuesto en blanco supuesto en
exactamente una mitad supuesta (marca supuesto en la
otra mitad supuesta) y el otro equipo supuesto NO
cumple ese patron supuesto. Distinto de al menos uno
supuesto con ese patron supuesto (ola 83, ahi tambien
cuentan ambos supuestos) y de ambos supuestos con ese
patron supuesto cada uno supuesto (ola 82). La familia
supuesta trae como contraste al menos uno supuesto,
ambos supuestos y ningun equipo supuesto con el patron
supuesto. Identidad declarada: exactamente uno
supuesto mas ambos supuestos suman supuesto al menos
uno supuesto, y exactamente uno supuesto mas ambos
supuestos mas ninguno supuesto suma supuesto uno
supuesto. Con Poisson supuesto independiente supuesto
por equipo supuesto y mitad supuesta, exactamente un
equipo supuesto con el patron supuesto es casi un
volado supuesto con estos lambda supuestos: la cuota
supuesta de equilibrio supuesta es 2,000 supuesta.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; exactamente un equipo
supuesto en blanco supuesto en exactamente una mitad
supuesta a cuota supuesta 2,06 supuesta, al menos uno
supuesto a 1,37 supuesta, ambos supuestos a 4,25
supuesta, ningun equipo supuesto a 4,10 supuesta):
exactamente un equipo supuesto 50,00 % supuesto con
Kelly supuesto 2,83 % supuesto; al menos uno supuesto
74,68 % supuesto con 6,26 % supuesto, ambos supuestos
24,68 % supuesto con 1,51 % supuesto y ninguno
supuesto 25,32 % supuesto con 1,22 % supuesto. Cuotas
supuestas de equilibrio supuesto: 2,000 supuesta /
1,339 supuesta / 4,051 supuesta / 3,950 supuesta.
Declarado: Poisson supuesto independiente supuesto sin
correlacion supuesta ni estado supuesto de marcador
supuesto; cuotas supuestas fijas supuestas al mover
supuesta la fraccion supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("exactamente_un_equipo_en_blanco_exactamente_una",
          2.06),
         ("al_menos_uno_en_blanco_exactamente_una", 1.37),
         ("ambos_en_blanco_exactamente_una_cada_uno", 4.25),
         ("ningun_equipo_en_blanco_exactamente_una", 4.10))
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
    out = {"al_menos_uno_en_blanco_exactamente_una": 0.0,
           "exactamente_un_equipo_en_blanco_"
           "exactamente_una": 0.0,
           "ambos_en_blanco_exactamente_una_cada_uno": 0.0,
           "ningun_equipo_en_blanco_exactamente_una": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    team_pattern = (a == 0) != (c == 0)
                    rival_pattern = (b == 0) != (d == 0)
                    count = team_pattern + rival_pattern
                    if count >= 1:
                        out["al_menos_uno_en_blanco_"
                            "exactamente_una"] += p
                    if count == 1:
                        out["exactamente_un_equipo_en_"
                            "blanco_exactamente_una"] += p
                    elif count == 2:
                        out["ambos_en_blanco_exactamente_"
                            "una_cada_uno"] += p
                    else:
                        out["ningun_equipo_en_blanco_"
                            "exactamente_una"] += p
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
