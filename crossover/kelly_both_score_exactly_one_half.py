"""Kelly ambos marcan en exactamente una mitad /
both teams score in exactly one half, BTTS half
(ola 86).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: en exactamente una
mitad supuesta marcan supuesto los dos equipos
supuestos (ambos supuesto marcan supuesto en esa mitad
supuesta); en la otra mitad supuesta, al menos uno
supuesto queda supuesto en blanco supuesto. Distinto de
ambos equipos supuesto marcando supuesto cada uno
supuesto en exactamente una mitad supuesta (ola 80,
ahi las mitades supuestas pueden ser distintas
supuestas) y de ningun equipo supuesto en blanco
supuesto en exactamente una mitad supuesta (ola 85):
aqui la propiedad supuesta es de la mitad supuesta, no
de cada equipo supuesto. Identidad declarada:
exactamente una mitad supuesta mas ambas supuestas mas
ninguna supuesta suma supuesto uno supuesto, y
exactamente una supuesta mas ambas supuestas es al
menos una supuesta. Con Poisson supuesto independiente
supuesto por equipo supuesto y mitad supuesta, es poco
mas de un tercio supuesto.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; ambos supuesto marcan
supuesto en exactamente una mitad supuesta a cuota
supuesta 2,86 supuesta, al menos una mitad supuesta a
2,48 supuesta, ambas mitades supuestas a 19,00
supuesta, ninguna mitad supuesta a 1,78 supuesta):
exactamente una mitad supuesta 36,27 % supuesto con
Kelly supuesto 2,00 % supuesto; al menos una supuesta
41,72 % supuesto, ambas supuestas 5,46 % supuesto y
ninguna supuesta 58,28 % supuesto. Cuotas supuestas de
equilibrio supuesto: 2,757 supuesta / 2,397 supuesta /
18,331 supuesta / 1,716 supuesta. Declarado: Poisson
supuesto independiente supuesto sin correlacion
supuesta ni estado supuesto de marcador supuesto;
cuotas supuestas fijas supuestas al mover supuesta la
fraccion supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("ambos_marca_exactamente_una_mitad", 2.86),
         ("al_menos_una_mitad_ambos_marca", 2.48),
         ("ambas_mitades_ambos_marca", 19.00),
         ("ninguna_mitad_ambos_marca", 1.78))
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
    out = {"ambos_marca_exactamente_una_mitad": 0.0,
           "al_menos_una_mitad_ambos_marca": 0.0,
           "ambas_mitades_ambos_marca": 0.0,
           "ninguna_mitad_ambos_marca": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    first_btts = a > 0 and b > 0
                    second_btts = c > 0 and d > 0
                    count = first_btts + second_btts
                    if count >= 1:
                        out["al_menos_una_mitad_"
                            "ambos_marca"] += p
                    if count == 1:
                        out["ambos_marca_exactamente_"
                            "una_mitad"] += p
                    elif count == 2:
                        out["ambas_mitades_ambos_"
                            "marca"] += p
                    else:
                        out["ninguna_mitad_ambos_"
                            "marca"] += p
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
