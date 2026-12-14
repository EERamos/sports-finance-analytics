"""Kelly ambas mitades / both halves (ola 63).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del descanso/final supuesto
(ola 62, el par supuesto descanso/final supuesto) y de
ganar a cero supuesto (ola 60): aqui el resultado
supuesto exige repetir supuesto en cada mitad supuesta, ganar supuesta ambas mitades supuestas, empatar
supuestas ambas mitades supuestas o marcar supuesto en
ambas mitades supuestas. Con Poisson supuesto
independiente supuesto por mitad supuesta, la fraccion
supuesta de goles supuestos del primer tiempo supuesto
reparte supuesto los lambda supuestos entre mitades
supuestas y cada linea supuesta se suma supuesta sobre
marcadores supuestos de ambas mitades supuestas.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; equipo supuesto gana
supuesto ambas supuestas a cuota supuesta 7,80
supuesta, rival supuesto ambas supuestas a 17,50
supuesta, empate supuesto ambas supuestas a 6,90
supuesta, equipo supuesto marca supuesto ambas
supuestas a 3,60 supuesta): equipo supuesto ambas
supuestas 13,35 % supuesto con Kelly supuesto 0,61 %
supuesto, rival supuesto ambas supuestas 5,96 %
supuesto con 0,26 % supuesto, empate supuesto ambas
supuestas 15,15 % supuesto con 0,77 % supuesto y
marca supuesto ambas supuestas 28,81 % supuesto con
1,43 % supuesto. Cuotas supuestas de equilibrio
supuesto: 7,492 supuesta / 16,772 supuesta / 6,600
supuesta / 3,471 supuesta. Ganar supuesta ambas
supuestas es simetrico supuesto en la fraccion
supuesta: maximo supuesto al 50 % supuesto y el mismo
supuesto valor supuesto a 35 % supuesto que a 65 %
supuesto; el empate supuesto ambas supuestas es minimo
supuesto al 50 % supuesto. Declarado: Poisson
supuesto independiente supuesto por mitad supuesta sin
correlacion supuesta entre mitades supuestas ni estado
supuesto de marcador supuesto; cuotas supuestas fijas
supuestas al mover supuesto la fraccion supuesta.
Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("equipo_ambas", 7.80),
         ("rival_ambas", 17.50),
         ("empate_ambas", 6.90),
         ("marca_ambas", 3.60))
LADDER_SHARE = (0.35, 0.40, 0.45, 0.50, 0.55)


def _poisson(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def _result(goals_for, goals_against):
    if goals_for > goals_against:
        return 1
    if goals_for == goals_against:
        return 0
    return -1


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA,
                  first_half_share=FIRST_HALF_SHARE):
    if team_lambda <= 0 or rival_lambda < 0 \
            or not 0.0 < first_half_share < 1.0:
        raise ValueError("supuestos positivos, fraccion en (0,1)")
    f = first_half_share
    out = {"equipo_ambas": 0.0, "rival_ambas": 0.0,
           "empate_ambas": 0.0, "marca_ambas": 0.0}
    for a in range(15):
        for b in range(15):
            r1 = _result(a, b)
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    r2 = _result(c, d)
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    if r1 == 1 and r2 == 1:
                        out["equipo_ambas"] += p
                    if r1 == -1 and r2 == -1:
                        out["rival_ambas"] += p
                    if r1 == 0 and r2 == 0:
                        out["empate_ambas"] += p
                    if a > 0 and c > 0:
                        out["marca_ambas"] += p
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
