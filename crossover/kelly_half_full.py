"""Kelly descanso/final, half-time/full-time (ola 62).

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del empate supuesto (ola 61, el
resultado supuesto final supuesto) y del marcador
supuesto exacto supuesto (ola 55, un solo marcador
supuesto): aqui el resultado supuesto es el par supuesto
descanso/final supuesto (1/1, X/1, X/X, 2/2 supuestos).
Con Poisson supuesto independiente supuesto por mitad
supuesta, la fraccion supuesta de goles supuestos del
primer tiempo supuesto reparte supuesto los lambda
supuestos entre mitades supuestas; el par supuesto se
suma supuesto sobre marcadores supuestos de ambas
mitades supuestas.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fraccion supuesta de primer
tiempo supuesto 45 % supuesto; 1/1 supuesto a cuota
supuesta 3,70 supuesta, X/1 supuesto a 6,60 supuesta,
X/X supuesto a 6,90 supuesta, 2/2 supuesto a 6,50
supuesta): 1/1 supuesto 28,20 % supuesto con Kelly
supuesto 1,60 % supuesto, X/1 supuesto 15,79 %
supuesto con 0,75 % supuesto, X/X supuesto 15,15 %
supuesto con 0,77 % supuesto y 2/2 supuesto 16,03 %
supuesto con 0,76 % supuesto. Cuotas supuestas de
equilibrio supuesto: 3,547 supuesta / 6,333 supuesta /
6,600 supuesta / 6,238 supuesta. Al subir supuesto la
fraccion supuesta de primer tiempo supuesto, el 1/1
supuesto y el 2/2 supuesto suben supuestos y el X/1
supuesto cae supuesto: el descanso supuesto pesa
supuesto mas supuesto sin cambiar supuesto el lambda
supuesto total supuesto. Declarado: Poisson supuesto
independiente supuesto por mitad supuesta sin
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
LINES = (("uno_uno", 3.70),
         ("equis_uno", 6.60),
         ("equis_equis", 6.90),
         ("dos_dos", 6.50))
LADDER_SHARE = (0.35, 0.40, 0.45, 0.50, 0.55)


def _poisson(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def _result(goals_for, goals_against):
    if goals_for > goals_against:
        return "1"
    if goals_for == goals_against:
        return "X"
    return "2"


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA,
                  first_half_share=FIRST_HALF_SHARE):
    if team_lambda <= 0 or rival_lambda < 0 \
            or not 0.0 < first_half_share < 1.0:
        raise ValueError("supuestos positivos, fraccion en (0,1)")
    f = first_half_share
    out = {}
    for a in range(15):
        for b in range(15):
            ht = _result(a, b)
            p_ht = _poisson(team_lambda * f, a) \
                * _poisson(rival_lambda * f, b)
            for c in range(15):
                for d in range(15):
                    ft = _result(a + c, b + d)
                    key = ht + "/" + ft
                    out[key] = out.get(key, 0.0) + p_ht \
                        * _poisson(team_lambda * (1 - f), c) \
                        * _poisson(rival_lambda * (1 - f), d)
    return {"uno_uno": out.get("1/1", 0.0),
            "equis_uno": out.get("X/1", 0.0),
            "equis_equis": out.get("X/X", 0.0),
            "dos_dos": out.get("2/2", 0.0),
            "all": out}


def line_terms(key, team_lambda=TEAM_LAMBDA,
               rival_lambda=RIVAL_LAMBDA,
               first_half_share=FIRST_HALF_SHARE):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("linea supuesta no soportada")
    _key, odds = match[0]
    prob = probabilities(team_lambda, rival_lambda,
                         first_half_share)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    return {"key": key, "odds": odds, "prob": prob,
            "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob}


def analyze(first_half_share=FIRST_HALF_SHARE,
            team_lambda=TEAM_LAMBDA,
            rival_lambda=RIVAL_LAMBDA):
    if not 0.0 < first_half_share < 1.0:
        raise ValueError("fraccion supuesta en (0,1)")
    chosen = {row[0]: line_terms(row[0], team_lambda,
                                  rival_lambda,
                                  first_half_share)
              for row in LINES}
    return {"team_lambda": team_lambda,
            "rival_lambda": rival_lambda,
            "first_half_share": first_half_share,
            "chosen": chosen,
            "all": probabilities(team_lambda, rival_lambda,
                                 first_half_share)["all"],
            "ladder": [{"first_half_share": x,
                        **{row[0]: line_terms(
                            row[0], team_lambda,
                            rival_lambda, x)
                           for row in LINES}}
                       for x in LADDER_SHARE]}
