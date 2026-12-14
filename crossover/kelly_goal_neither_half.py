"""Kelly equipo sin gol en ninguna mitad / team goal in
neither half (ola 72).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Definicion declarada: "equipo supuesto sin
gol supuesto en ninguna mitad supuesta" exige que el
equipo supuesto nombrado supuesto no marque supuesto
en ninguna de las dos mitades supuestas; el rival
supuesto SI puede marcar supuesto. Distinto de sin gol
supuesto en ninguna mitad supuesta del partido supuesto
(ola 70, el 0-0 supuesto, que exige que tampoco marque
supuesto el rival supuesto) y de exactamente una mitad
supuesta con gol supuesto (ola 71): aqui la pregunta es
por un equipo supuesto, no por el partido supuesto. Con
Poisson supuesto independiente supuesto por mitad
supuesta, equipo supuesto sin gol supuesto en ninguna
supuesta es exp(-lambda supuesto de equipo supuesto) y
NO se mueve supuesto con la fraccion supuesta de primer
tiempo supuesto; el producto supuesto de equipo
supuesto y rival supuesto sin gol supuesto en ninguna
supuesta es exactamente el 0-0 supuesto de la ola 70.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; equipo supuesto sin gol
supuesto en ninguna supuesta a cuota supuesta 4,85
supuesta, rival supuesto sin gol supuesto en ninguna
supuesta a 3,25 supuesta, sin gol supuesto en ninguna
supuesta del partido supuesto a 15,4 supuesta, equipo
supuesto marca supuesto en alguna supuesta a 1,275
supuesta): equipo supuesto sin gol supuesto en ninguna
supuesta 21,22 % supuesto con Kelly supuesto 0,76 %
supuesto, rival supuesto sin gol supuesto en ninguna
supuesta 31,66 % supuesto con 1,29 % supuesto, el 0-0
supuesto 6,72 % supuesto con 0,24 % supuesto y equipo
supuesto marca supuesto en alguna supuesta 78,78 %
supuesto con 1,59 % supuesto. Cuotas supuestas de
equilibrio supuesto: 4,711 supuesta / 3,158 supuesta /
14,880 supuesta / 1,269 supuesta. Declarado: Poisson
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
LINES = (("equipo_sin_gol_ninguna", 4.85),
         ("rival_sin_gol_ninguna", 3.25),
         ("sin_gol_en_ninguna", 15.4),
         ("equipo_marca_alguna", 1.275))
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
    out = {"equipo_sin_gol_ninguna": 0.0,
           "rival_sin_gol_ninguna": 0.0,
           "sin_gol_en_ninguna": 0.0,
           "equipo_marca_alguna": 0.0,
           }
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    team = a + c > 0
                    rival = b + d > 0
                    if not team:
                        out["equipo_sin_gol_ninguna"] += p
                    if not rival:
                        out["rival_sin_gol_ninguna"] += p
                    if not team and not rival:
                        out["sin_gol_en_ninguna"] += p
                    if team:
                        out["equipo_marca_alguna"] += p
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
