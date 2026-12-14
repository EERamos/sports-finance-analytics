"""Kelly marcar en alguna mitad / score either half (ola 65).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto de ganar alguna mitad supuesta
(ola 64, resultado supuesto por mitad supuesta) y de
ambas mitades supuestas (ola 63): aqui solo importa
supuesto el gol supuesto, marcar supuesto en alguna
mitad supuesta, que cada uno supuesto marque supuesto
en alguna mitad supuesta (no necesariamente la misma
supuesta) o que nadie supuesto marque supuesto en
alguna mitad supuesta. Con Poisson supuesto
independiente supuesto por mitad supuesta, marcar
supuesto en alguna mitad supuesta es el complemento
supuesto de no marcar supuesto en ninguna supuesta y
solo depende supuesto del lambda supuesto total
supuesto: la fraccion supuesta de primer tiempo
supuesto no mueve supuesta ninguna de estas lineas
supuestas, al reves de ganar supuesta alguna mitad
supuesta.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; equipo supuesto marca
supuesto alguna supuesta a cuota supuesta 1,273
supuesta, rival supuesto marca supuesto alguna
supuesta a 1,48 supuesta, ambos supuestos marcan
supuestos alguna supuesta a 1,88 supuesta, nadie
supuesto marca supuesto alguna supuesta a 15,2
supuesta): equipo supuesto marca supuesto alguna
supuesta 78,78 % supuesto con Kelly supuesto 1,03 %
supuesto, rival supuesto 68,34 % supuesto con 2,37 %
supuesto, ambos supuestos 53,83 % supuesto con 1,37 %
supuesto y nadie supuesto 6,72 % supuesto con 0,15 %
supuesto. Cuotas supuestas de equilibrio supuesto:
1,269 supuesta / 1,463 supuesta / 1,858 supuesta /
14,880 supuesta. La escalera supuesta por fraccion
supuesta es plana supuesta: mover supuesta la fraccion
supuesta reparte supuestos los goles supuestos entre
mitades supuestas sin cambiar supuesto el total
supuesto. Declarado: Poisson supuesto independiente
supuesto por mitad supuesta sin correlacion supuesta
ni estado supuesto de marcador supuesto; cuotas
supuestas fijas supuestas. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
FIRST_HALF_SHARE = 0.45  # fraccion supuesta primer tiempo
# (clave, cuota supuesta)
LINES = (("equipo_marca_alguna", 1.273),
         ("rival_marca_alguna", 1.48),
         ("ambos_marcan_alguna", 1.88),
         ("nadie_marca_alguna", 15.2))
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
    out = {"equipo_marca_alguna": 0.0,
           "rival_marca_alguna": 0.0,
           "ambos_marcan_alguna": 0.0,
           "nadie_marca_alguna": 0.0}
    for a in range(15):
        for b in range(15):
            p1 = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    p = p1 * _poisson(
                        team_lambda * (1.0 - f), c) \
                        * _poisson(rival_lambda * (1.0 - f), d)
                    if a > 0 or c > 0:
                        out["equipo_marca_alguna"] += p
                    if b > 0 or d > 0:
                        out["rival_marca_alguna"] += p
                    if (a > 0 or c > 0) and (b > 0 or d > 0):
                        out["ambos_marcan_alguna"] += p
                    if a == 0 and b == 0 and c == 0 and d == 0:
                        out["nadie_marca_alguna"] += p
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
