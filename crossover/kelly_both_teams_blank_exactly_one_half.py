"""Kelly ambos equipos en blanco en exactamente una
mitad / both teams blank in exactly one half (ola 82).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: CADA equipo supuesto
queda supuesto en blanco supuesto en exactamente una
mitad supuesta (marca supuesto en la otra mitad
supuesta). La familia supuesta parte ese evento
supuesto en dos mitades supuestas de la cuenta: en
blanco supuesto en la MISMA mitad supuesta exactamente
una (los dos supuestos en blanco supuesto en una mitad
supuesta y los dos supuestos marcando supuesto en la
otra mitad supuesta) y en blanco supuesto en mitades
supuestas OPUESTAS (cada equipo supuesto en blanco
supuesto en una mitad supuesta distinta supuesta),
mas ambos supuestos en blanco supuesto en ambas
mitades supuestas (partido supuesto 0-0 supuesto)
como contraste. Distinto de ninguno supuesto marca
supuesto en exactamente una mitad supuesta (ola 81,
ahi en la otra mitad supuesta basta que marque
supuesto uno supuesto) y de ambos supuestos marcan
supuesto en exactamente una mitad supuesta (ola 80,
el espejo con gol supuesto). Con Poisson supuesto
independiente supuesto por equipo supuesto y mitad
supuesta, cada equipo supuesto en blanco supuesto en
exactamente una mitad supuesta es el producto supuesto
de los dos supuestos, y misma mas opuestas suman
supuesto el total supuesto, declarado.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; cada uno supuesto en
blanco supuesto en exactamente una mitad supuesta a
cuota supuesta 4,20 supuesta, misma mitad supuesta a
8,30 supuesta, mitades supuestas opuestas a 8,60
supuesta, ambas mitades supuestas en blanco supuesto
a 15,5 supuesta): ambos supuestos en blanco supuesto
en exactamente una mitad supuesta cada uno supuesto
24,68 % supuesto con Kelly supuesto 1,15 % supuesto;
misma mitad supuesta 12,57 % supuesto con 0,60 %
supuesto, mitades supuestas opuestas 12,11 % supuesto
con 0,55 % supuesto y ambas mitades supuestas 6,72 %
supuesto con 0,29 % supuesto. Cuotas supuestas de
equilibrio supuesto: 4,051 supuesta / 7,953 supuesta /
8,257 supuesta / 14,880 supuesta. Declarado: Poisson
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
LINES = (("ambos_en_blanco_exactamente_una_cada_uno", 4.20),
         ("en_blanco_misma_mitad_exactamente_una", 8.30),
         ("en_blanco_mitades_opuestas", 8.60),
         ("ambos_en_blanco_ambas_mitades", 15.5))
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
    out = {"ambos_en_blanco_exactamente_una_cada_uno": 0.0,
           "en_blanco_misma_mitad_exactamente_una": 0.0,
           "en_blanco_mitades_opuestas": 0.0,
           "ambos_en_blanco_ambas_mitades": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    tb1, tb2 = a == 0, c == 0
                    rb1, rb2 = b == 0, d == 0
                    if (tb1 != tb2) and (rb1 != rb2):
                        out["ambos_en_blanco_exactamente_"
                            "una_cada_uno"] += p
                        if tb1 == rb1:
                            out["en_blanco_misma_mitad_"
                                "exactamente_una"] += p
                        else:
                            out["en_blanco_mitades_"
                                "opuestas"] += p
                    if tb1 and tb2 and rb1 and rb2:
                        out["ambos_en_blanco_ambas_"
                            "mitades"] += p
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
