"""Kelly ganar alguna mitad / win either half (ola 64).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto de ambas mitades supuesto (ola 63,
repetir supuesto en cada mitad supuesta) y del
descanso/final supuesto (ola 62): aqui basta supuesta
una mitad supuesta, ganar supuesta alguna mitad
supuesta, empatar supuesta alguna mitad supuesta o
marcar supuesto en alguna mitad supuesta. Con Poisson
supuesto independiente supuesto por mitad supuesta, la
fraccion supuesta de goles supuestos del primer tiempo
supuesto reparte supuesto los lambda supuestos entre
mitades supuestas y cada linea supuesta se suma
supuesta sobre marcadores supuestos de ambas mitades
supuestas. Ganar supuesta alguna es el complemento
supuesto de no ganar supuesta ninguna: mucho mas
probable supuesta que ganar supuestas ambas, con
cuotas supuestas cortas supuestas.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; equipo supuesto alguna
supuesta a cuota supuesta 1,69 supuesta, rival supuesto
alguna supuesta a 2,36 supuesta, empate supuesto alguna
supuesta a 1,60 supuesta, marca supuesto alguna
supuesta a 1,273 supuesta): equipo supuesto alguna
supuesta 59,79 % supuesto con Kelly supuesto 1,51 %
supuesto, rival supuesto alguna supuesta 42,90 %
supuesto con 0,92 % supuesto, empate supuesto alguna
supuesta 62,85 % supuesto con 0,92 % supuesto y marca
supuesto alguna supuesta 78,78 % supuesto con 1,03 %
supuesto. Cuotas supuestas de equilibrio supuesto:
1,673 supuesta / 2,331 supuesta / 1,591 supuesta /
1,269 supuesta. Ganar supuesta alguna supuesta es
simetrico supuesto en la fraccion supuesta: maximo
supuesto al 50 % supuesto y el mismo supuesto valor
supuesto a 35 % supuesto que a 65 % supuesto; el
empate supuesto alguna supuesta es minimo supuesto al
50 % supuesto y marcar supuesto alguna supuesta no
depende supuesto de la fraccion supuesta (solo del
lambda supuesto total supuesto). Declarado: Poisson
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
LINES = (("equipo_alguna", 1.69),
         ("rival_alguna", 2.36),
         ("empate_alguna", 1.60),
         ("marca_alguna", 1.273))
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
    out = {"equipo_alguna": 0.0, "rival_alguna": 0.0,
           "empate_alguna": 0.0, "marca_alguna": 0.0}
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
                    if r1 == 1 or r2 == 1:
                        out["equipo_alguna"] += p
                    if r1 == -1 or r2 == -1:
                        out["rival_alguna"] += p
                    if r1 == 0 or r2 == 0:
                        out["empate_alguna"] += p
                    if a > 0 or c > 0:
                        out["marca_alguna"] += p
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
