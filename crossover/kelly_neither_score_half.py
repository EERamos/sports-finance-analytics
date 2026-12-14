"""Kelly ningun equipo marca en una mitad / neither
team scores in a half (ola 74).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "ningun equipo
supuesto marca supuesto en una mitad supuesta" se
pregunta por mitad supuesta nombrada supuesta, la
primera supuesta o la segunda supuesta queda 0-0
supuesto, y la familia supuesta incluye cualquiera
supuesta de las dos mitades supuestas sin gol supuesto
y cada mitad supuesta sin gol supuesto. Distinto de
ambos equipos supuestos marcan supuesto en una misma
mitad supuesta (ola 73, la coincidencia supuesta de
goles supuestos) y de equipo supuesto sin gol supuesto
en ninguna mitad supuesta (ola 72, un solo equipo
supuesto): aqui ninguno de los dos equipos supuestos
marca supuesto en la mitad supuesta nombrada supuesta.
Identidad declarada: cualquiera supuesta sin gol
supuesto es el mismo evento supuesto que sin gol
supuesto en ambas supuestas de la ola 68, y cada
mitad supuesta sin gol supuesto es el 0-0 supuesto de
la ola 70; se declaran como chequeo, no como titular
nuevo. Con Poisson supuesto independiente supuesto por
mitad supuesta, ninguna mitad supuesta nombrada
supuesta sin gol supuesto es exp(-lambda supuesto
total supuesto x fraccion supuesta de esa mitad
supuesta).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; primera mitad supuesta
sin gol supuesto a cuota supuesta 3,55 supuesta,
segunda mitad supuesta a 4,60 supuesta, cualquiera
supuesta a 2,25 supuesta, cada mitad supuesta a 15,4
supuesta): primera mitad supuesta sin gol supuesto
29,67 % supuesto con Kelly supuesto 2,09 % supuesto;
segunda mitad supuesta 22,65 % supuesto con 1,16 %
supuesto, cualquiera supuesta 45,60 % supuesto con
2,08 % supuesto y cada mitad supuesta 6,72 % supuesto
con 0,24 % supuesto. Cuotas supuestas de equilibrio
supuesto: 3,370 supuesta / 4,415 supuesta / 2,193
supuesta / 14,880 supuesta. Declarado: Poisson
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
LINES = (("ninguno_primera_mitad", 3.55),
         ("ninguno_segunda_mitad", 4.60),
         ("ninguno_cualquiera_mitad", 2.25),
         ("ninguno_cada_mitad", 15.4))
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
    out = {"ninguno_primera_mitad": 0.0,
           "ninguno_segunda_mitad": 0.0,
           "ninguno_cualquiera_mitad": 0.0,
           "ninguno_cada_mitad": 0.0}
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
                    if first:
                        out["ninguno_primera_mitad"] += p
                    if second:
                        out["ninguno_segunda_mitad"] += p
                    if first or second:
                        out["ninguno_cualquiera_mitad"] += p
                    if first and second:
                        out["ninguno_cada_mitad"] += p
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
