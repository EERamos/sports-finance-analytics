"""Kelly gol en ambas mitades / goal both halves
(ola 67).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto de marcar supuesto en ambas mitades
supuestas (ola 66, un equipo supuesto concreto marca
supuesto en cada mitad supuesta): aqui basta cualquier
gol supuesto de cualquier equipo supuesto en cada mitad
supuesta, la familia supuesta es gol supuesto en ambas
mitades supuestas, gol supuesto en exactamente una mitad
supuesta, gol supuesto en alguna mitad supuesta y sin gol
supuesto en ninguna mitad supuesta. Con Poisson supuesto
independiente supuesto por mitad supuesta, gol supuesto
en ambas supuestas es maxima supuesta al 50 % supuesto y
simetrica supuesta, gol supuesto en exactamente una
supuesta es minima supuesta al 50 % supuesto, y gol
supuesto en alguna supuesta / sin gol supuesto en ninguna
supuesta no se mueven supuestos con la fraccion supuesta
(solo dependen supuestos del lambda supuesto total
supuesto).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; gol supuesto en ambas
supuestas a cuota supuesta 1,86 supuesta, gol supuesto
en exactamente una supuesta a 2,60 supuesta, gol
supuesto en alguna supuesta a 1,073 supuesta, sin gol
supuesto en ninguna supuesta a 15,2 supuesta): gol
supuesto en ambas supuestas 54,40 % supuesto con Kelly
supuesto 1,38 % supuesto, exactamente una supuesta
38,88 % supuesto con 0,68 % supuesto, alguna supuesta
93,28 % supuesto con 1,22 % supuesto y ninguna supuesta
6,72 % supuesto con 0,15 % supuesto. Cuotas supuestas de
equilibrio supuesto: 1,838 supuesta / 2,572 supuesta /
1,072 supuesta / 14,880 supuesta. Declarado: Poisson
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
LINES = (("gol_ambas", 1.86),
         ("gol_exactamente_una", 2.60),
         ("gol_alguna", 1.073),
         ("sin_gol_ninguna", 15.2))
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
    out = {"gol_ambas": 0.0,
           "gol_exactamente_una": 0.0,
           "gol_alguna": 0.0,
           "sin_gol_ninguna": 0.0}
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
                    if first and second:
                        out["gol_ambas"] += p
                    if first != second:
                        out["gol_exactamente_una"] += p
                    if first or second:
                        out["gol_alguna"] += p
                    if not first and not second:
                        out["sin_gol_ninguna"] += p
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
