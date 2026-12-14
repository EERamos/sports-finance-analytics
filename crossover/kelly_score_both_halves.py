"""Kelly marcar en ambas mitades / score both halves
(ola 66).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto de marcar supuesto en alguna mitad
supuesta (ola 65, basta un gol supuesto) y de ambas
mitades supuestas (ola 63, ganar/empatar supuesto cada
mitad supuesta, con marcar supuesto ambas supuestas
como una linea supuesta mas): aqui la familia supuesta
es solo de goles supuestos repetidos, equipo supuesto
marca supuesto en ambas mitades supuestas, rival
supuesto marca supuesto en ambas supuestas, ambos
supuestos marcan supuestos en ambas supuestas o alguno
supuesto marca supuesto en ambas supuestas. Con Poisson
supuesto independiente supuesto por mitad supuesta,
marcar supuesto en ambas supuestas exige gol supuesto
en cada mitad supuesta, asi que la fraccion supuesta de
primer tiempo supuesto si mueve supuesta la linea
supuesta: es maxima supuesta al 50 % supuesto y
simetrica supuesta (35 % supuesto = 65 % supuesto), al
reves de marcar supuesto en alguna supuesta (ola 65).

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; equipo supuesto marca
supuesto ambas supuestas a cuota supuesta 3,60
supuesta, rival supuesto marca supuesto ambas
supuestas a 5,45 supuesta, ambos supuestos marcan
supuestos ambas supuestas a 18,8 supuesta, alguno
supuesto marca supuesto ambas supuestas a 2,42
supuesta): equipo supuesto marca supuesto ambas
supuestas 28,81 % supuesto con Kelly supuesto 1,43 %
supuesto, rival supuesto 18,94 % supuesto con 0,72 %
supuesto, ambos supuestos 5,46 % supuesto con 0,14 %
supuesto y alguno supuesto 42,29 % supuesto con 1,65 %
supuesto. Cuotas supuestas de equilibrio supuesto:
3,471 supuesta / 5,281 supuesta / 18,331 supuesta /
2,365 supuesta. Declarado: Poisson supuesto
independiente supuesto por mitad supuesta sin
correlacion supuesta ni estado supuesto de marcador
supuesto; cuotas supuestas fijas supuestas al mover
supuesta la fraccion supuesta. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("equipo_marca_ambas", 3.60),
         ("rival_marca_ambas", 5.45),
         ("ambos_marcan_ambas", 18.8),
         ("alguno_marca_ambas", 2.42))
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
    out = {"equipo_marca_ambas": 0.0,
           "rival_marca_ambas": 0.0,
           "ambos_marcan_ambas": 0.0,
           "alguno_marca_ambas": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    team_both = a > 0 and c > 0
                    rival_both = b > 0 and d > 0
                    if team_both:
                        out["equipo_marca_ambas"] += p
                    if rival_both:
                        out["rival_marca_ambas"] += p
                    if team_both and rival_both:
                        out["ambos_marcan_ambas"] += p
                    if team_both or rival_both:
                        out["alguno_marca_ambas"] += p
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
