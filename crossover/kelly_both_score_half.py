"""Kelly ambos marcan en una mitad / both teams score
in a half (ola 73).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "ambos equipos
supuestos marcan supuesto en una misma mitad supuesta"
exige que equipo supuesto y rival supuesto marquen
supuesto dentro de la misma mitad supuesta (la primera
supuesta o la segunda supuesta); no basta supuesto que
cada uno supuesto marque supuesto en mitades supuestas
distintas supuestas. Distinto de ambos equipos
supuestos marcan supuesto en el partido supuesto
(BTTS supuesto, ola 54, sin importar la mitad supuesta)
y de marcar supuesto en ambas mitades supuestas (ola
63): aqui la pregunta es la coincidencia supuesta en
una mitad supuesta. Con Poisson supuesto independiente
supuesto por mitad supuesta, la probabilidad supuesta
de ambos supuesto en una mitad supuesta es el producto
supuesto de marcar supuesto de cada equipo supuesto en
esa mitad supuesta.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; misma mitad supuesta a
cuota supuesta 2,45 supuesta, primera mitad supuesta a
5,05 supuesta, segunda mitad supuesta a 3,80 supuesta,
cada mitad supuesta a 18,8 supuesta): ambos supuesto
en una misma mitad supuesta 41,72 % supuesto con Kelly
supuesto 1,53 % supuesto; primera mitad supuesta
20,29 % supuesto con 0,61 % supuesto, segunda mitad
supuesta 26,89 % supuesto con 0,78 % supuesto y cada
mitad supuesta 5,46 % supuesto con 0,14 % supuesto.
Cuotas supuestas de equilibrio supuesto: 2,397
supuesta / 4,929 supuesta / 3,719 supuesta / 18,331
supuesta. Declarado: Poisson supuesto independiente
supuesto por mitad supuesta sin correlacion supuesta
ni estado supuesto de marcador supuesto; cuotas
supuestas fijas supuestas al mover supuesta la fraccion
supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("ambos_misma_mitad", 2.45),
         ("ambos_primera_mitad", 5.05),
         ("ambos_segunda_mitad", 3.80),
         ("ambos_cada_mitad", 18.8))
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
    out = {"ambos_misma_mitad": 0.0,
           "ambos_primera_mitad": 0.0,
           "ambos_segunda_mitad": 0.0,
           "ambos_cada_mitad": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            first = a > 0 and b > 0
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    second = c > 0 and d > 0
                    if first or second:
                        out["ambos_misma_mitad"] += p
                    if first:
                        out["ambos_primera_mitad"] += p
                    if second:
                        out["ambos_segunda_mitad"] += p
                    if first and second:
                        out["ambos_cada_mitad"] += p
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
