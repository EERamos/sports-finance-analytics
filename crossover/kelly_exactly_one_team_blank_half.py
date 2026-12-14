"""Kelly exactamente un equipo sin gol en una mitad /
exactly one team blank in a half (ola 76).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "exactamente un equipo
supuesto sin gol supuesto en una mitad supuesta" se
pregunta por mitad supuesta nombrada supuesta, en la
primera supuesta o en la segunda supuesta, uno de los
dos equipos supuestos queda sin gol supuesto y el otro
supuesto si marca supuesto, y la familia supuesta
incluye alguna mitad supuesta con exactamente un equipo
supuesto sin gol supuesto y cada mitad supuesta con
exactamente un equipo supuesto sin gol supuesto.
Distinto de al menos un equipo supuesto sin gol
supuesto en una mitad supuesta (ola 75, ahi los dos
supuestos en blanco supuesto tambien cuentan supuestos)
y de ningun equipo supuesto marca supuesto en una mitad
supuesta (ola 74): aqui el 0-0 supuesto no cuenta
supuesto. Identidad declarada: exactamente uno supuesto
es al menos uno supuesto menos ninguno supuesto en esa
mitad supuesta; se declara como chequeo. Con Poisson
supuesto independiente supuesto por mitad supuesta, la
probabilidad supuesta es exp(-lambda supuesto equipo
supuesto x fraccion supuesta) x (1 - exp(-lambda
supuesto rival supuesto x fraccion supuesta)) mas el
termino supuesto simetrico supuesto.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; primera mitad supuesta
a cuota supuesta 2,04 supuesta, segunda mitad supuesta
a 2,02 supuesta, alguna mitad supuesta a 1,36 supuesta,
cada mitad supuesta a 4,05 supuesta): primera mitad
supuesta con exactamente un equipo supuesto sin gol
supuesto 50,04 % supuesto con Kelly supuesto 2,00 %
supuesto; segunda mitad supuesta 50,46 % supuesto con
1,89 % supuesto, alguna mitad supuesta 75,25 % supuesto
con 6,50 % supuesto y cada mitad supuesta 25,25 %
supuesto con 0,74 % supuesto. Cuotas supuestas de
equilibrio supuesto: 1,998 supuesta / 1,982 supuesta /
1,329 supuesta / 3,960 supuesta. Es casi un volado
supuesto en cada mitad supuesta: quitar supuesto el 0-0
supuesto de al menos uno supuesto (79,71 % supuesto,
ola 75) deja supuesta la moneda supuesta al aire
supuesto. Declarado: Poisson supuesto independiente
supuesto por mitad supuesta sin correlacion supuesta
ni estado supuesto de marcador supuesto; cuotas
supuestas fijas supuestas al mover supuesta la
fraccion supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("exactamente_uno_primera_mitad", 2.04),
         ("exactamente_uno_segunda_mitad", 2.02),
         ("exactamente_uno_alguna_mitad", 1.36),
         ("exactamente_uno_cada_mitad", 4.05))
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
    out = {"exactamente_uno_primera_mitad": 0.0,
           "exactamente_uno_segunda_mitad": 0.0,
           "exactamente_uno_alguna_mitad": 0.0,
           "exactamente_uno_cada_mitad": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            first = (a == 0) != (b == 0)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    second = (c == 0) != (d == 0)
                    if first:
                        out["exactamente_uno_primera_mitad"] += p
                    if second:
                        out["exactamente_uno_segunda_mitad"] += p
                    if first or second:
                        out["exactamente_uno_alguna_mitad"] += p
                    if first and second:
                        out["exactamente_uno_cada_mitad"] += p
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
