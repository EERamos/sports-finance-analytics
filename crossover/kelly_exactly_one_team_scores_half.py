"""Kelly exactamente un equipo marca en una mitad /
exactly one team scores in a half (ola 79).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "exactamente un equipo
supuesto marca supuesto en una mitad supuesta" se
pregunta por mitad supuesta nombrada supuesta, en la
primera supuesta o en la segunda supuesta, uno de los
dos equipos supuestos marca supuesto y el otro supuesto
queda sin gol supuesto, y la familia supuesta incluye
alguna mitad supuesta y cada mitad supuesta con
exactamente un equipo supuesto que marca supuesto.
Identidad declarada, no titular nuevo: es el mismo
evento supuesto que exactamente un equipo supuesto sin
gol supuesto en una mitad supuesta (ola 76), porque si
exactamente uno supuesto marca supuesto, el otro
supuesto es exactamente el que queda sin gol supuesto;
lo que cambia aqui son las cuotas supuestas. Distinto
de al menos un equipo supuesto marca supuesto (ola 78,
ahi los dos supuestos tambien cuentan supuestos) y de
ambos equipos supuestos marcan supuesto (ola 73). Con
Poisson supuesto independiente supuesto por mitad
supuesta, la probabilidad supuesta es
(1 - exp(-lambda supuesto equipo supuesto x fraccion
supuesta)) x exp(-lambda supuesto rival supuesto x
fraccion supuesta) mas el termino supuesto simetrico
supuesto.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; primera mitad supuesta
a cuota supuesta 2,06 supuesta, segunda mitad supuesta
a 2,00 supuesta, alguna mitad supuesta a 1,38
supuesta, cada mitad supuesta a 4,10 supuesta): primera
mitad supuesta con exactamente un equipo supuesto que
marca supuesto 50,04 % supuesto con Kelly supuesto
2,91 % supuesto; segunda mitad supuesta 50,46 %
supuesto con 0,92 % supuesto, alguna mitad supuesta
75,25 % supuesto con 10,12 % supuesto y cada mitad
supuesta 25,25 % supuesto con 1,14 % supuesto. Cuotas
supuestas de equilibrio supuesto: 1,998 supuesta /
1,982 supuesta / 1,329 supuesta / 3,960 supuesta, las
mismas supuestas que en la ola 76 porque el evento
supuesto es el mismo supuesto. Declarado: Poisson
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
LINES = (("exactamente_uno_marca_primera_mitad", 2.06),
         ("exactamente_uno_marca_segunda_mitad", 2.00),
         ("exactamente_uno_marca_alguna_mitad", 1.38),
         ("exactamente_uno_marca_cada_mitad", 4.10))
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
    out = {"exactamente_uno_marca_primera_mitad": 0.0,
           "exactamente_uno_marca_segunda_mitad": 0.0,
           "exactamente_uno_marca_alguna_mitad": 0.0,
           "exactamente_uno_marca_cada_mitad": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            first = (a >= 1) != (b >= 1)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    second = (c >= 1) != (d >= 1)
                    if first:
                        out["exactamente_uno_marca_primera_mitad"] += p
                    if second:
                        out["exactamente_uno_marca_segunda_mitad"] += p
                    if first or second:
                        out["exactamente_uno_marca_alguna_mitad"] += p
                    if first and second:
                        out["exactamente_uno_marca_cada_mitad"] += p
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
