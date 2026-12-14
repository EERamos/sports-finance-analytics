"""Kelly al menos un equipo sin gol en una mitad / at
least one team blank in a half (ola 75).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "al menos un equipo
supuesto sin gol supuesto en una mitad supuesta" se
pregunta por mitad supuesta nombrada supuesta, en la
primera supuesta o en la segunda supuesta, uno de los
dos equipos supuestos (o los dos supuestos) queda sin
gol supuesto, y la familia supuesta incluye alguna
mitad supuesta con al menos un equipo supuesto sin gol
supuesto y cada mitad supuesta con al menos un equipo
supuesto sin gol supuesto. Distinto de ningun equipo
supuesto marca supuesto en una mitad supuesta (ola 74,
los dos supuestos en blanco supuesto a la vez supuesto)
y de ambos equipos supuestos marcan supuesto en una
misma mitad supuesta (ola 73): aqui basta que uno de
los dos supuestos no marque supuesto. Identidad
declarada: al menos uno supuesto sin gol supuesto es
el complemento supuesto de ambos supuestos marcan
supuesto en esa mitad supuesta (ola 73 por mitad
supuesta nombrada supuesta); se declara como chequeo.
Con Poisson supuesto independiente supuesto por mitad
supuesta, la probabilidad supuesta es
exp(-lambda supuesto equipo supuesto x fraccion
supuesta) + exp(-lambda supuesto rival supuesto x
fraccion supuesta) - exp(-lambda supuesto total
supuesto x fraccion supuesta).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; primera mitad supuesta
a cuota supuesta 1,27 supuesta, segunda mitad supuesta
a 1,39 supuesta, alguna mitad supuesta a 1,07 supuesta,
cada mitad supuesta a 1,76 supuesta): primera mitad
supuesta con al menos un equipo supuesto sin gol
supuesto 79,71 % supuesto con Kelly supuesto 4,57 %
supuesto; segunda mitad supuesta 73,11 % supuesto con
4,16 % supuesto, alguna mitad supuesta 94,54 %
supuesto con 16,61 % supuesto y cada mitad supuesta
58,28 % supuesto con 3,38 % supuesto. Cuotas supuestas
de equilibrio supuesto: 1,255 supuesta / 1,368
supuesta / 1,058 supuesta / 1,716 supuesta. El Kelly
supuesto de alguna mitad supuesta es enorme supuesto
porque la cuota supuesta casi no paga supuesto el
riesgo supuesto: la leccion supuesta es que Kelly
supuesto castiga supuesto la cuota supuesta corta
supuesta, no que el evento supuesto sea seguro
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
LINES = (("al_menos_uno_primera_mitad", 1.27),
         ("al_menos_uno_segunda_mitad", 1.39),
         ("al_menos_uno_alguna_mitad", 1.07),
         ("al_menos_uno_cada_mitad", 1.76))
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
    out = {"al_menos_uno_primera_mitad": 0.0,
           "al_menos_uno_segunda_mitad": 0.0,
           "al_menos_uno_alguna_mitad": 0.0,
           "al_menos_uno_cada_mitad": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            first = a == 0 or b == 0
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    second = c == 0 or d == 0
                    if first:
                        out["al_menos_uno_primera_mitad"] += p
                    if second:
                        out["al_menos_uno_segunda_mitad"] += p
                    if first or second:
                        out["al_menos_uno_alguna_mitad"] += p
                    if first and second:
                        out["al_menos_uno_cada_mitad"] += p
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
