"""Kelly ultimo goleador / last scorer (ola 58).

SIMULADOR ETIQUETADO: ninguna casa, mercado, jugador,
equipo ni cuota real. Distinto del primer goleador
supuesto (ola 57) y del goleador en cualquier momento
supuesto (ola 56): aqui el jugador supuesto debe marcar
supuesto el ULTIMO gol supuesto. Con Poisson supuesto
homogeneo supuesto, ultimo supuesto y primero supuesto
coinciden supuesto por simetria supuesta, por eso el
simulador supuesto parte supuesto el partido supuesto en
dos fases supuestas: la fase supuesta tardia supuesta
concentra supuesto el 25 % supuesto de los goles
supuestos y la cuota supuesta del jugador supuesto
cambia supuesta ahi (delantero supuesto 28 % supuesto
temprano supuesto a 36 % supuesto tarde supuesto;
defensa supuesto 4 % supuesto a 6 % supuesto por el
balon supuesto parado supuesto tardio supuesto). Si hay
gol supuesto tardio supuesto, el ultimo supuesto vive
supuesto ahi; si no, vive supuesto en la fase supuesta
temprana supuesta.

Titular con supuestos por defecto (lambda supuesto de
equipo supuesto 1,55 supuesto, lambda supuesto rival
supuesto 1,15 supuesto, fase supuesta tardia supuesta
25 % supuesto; delantero supuesto 28 %/36 % supuestos a
cuota supuesta 6,00 supuesta, extremo supuesto
18 %/22 % supuestos a 9,50 supuesta, mediocampista
supuesto 12 %/10 % supuestos a 15,00 supuesta, defensa
supuesto 4 %/6 % supuestos a 30,00 supuesta): el
delantero supuesto cierra supuesto 17,25 % supuesto, mas supuesto que su 16,06 % supuesto de abrir supuesto
(ola 57), porque su cuota supuesta tardia supuesta es
mayor supuesta, con Kelly supuesto 0,70 % supuesto; el
extremo supuesto cierra supuesto 10,77 % supuesto con
Kelly supuesto 0,27 % supuesto y mediocampista supuesto
y defensa supuesto quedan en 0,00 % supuesto. Sin gol
supuesto: 6,72 % supuesto, y ahi pierden supuestas
todas las lineas supuestas. Cuotas supuestas de
equilibrio supuesto: 5,798 supuesta / 9,289 supuesta /
17,058 supuesta / 36,961 supuesta. Declarado: dos fases
supuestas gruesas supuestas, sin sustituciones
supuestas, marcador supuesto, penaltis supuestos,
autogoles supuestos ni correlacion supuesta; cuotas
supuestas fijas supuestas al mover supuesto el lambda
supuesto rival supuesto. Educacion, no consejo.
"""
import math

TEAM_LAMBDA = 1.55    # goles supuestos equipo supuesto
RIVAL_LAMBDA = 1.15   # goles supuestos rival supuesto
LATE_FRACTION = 0.25  # goles supuestos en fase tardia
# (clave, cuota supuesta temprana, cuota supuesta tardia,
#  cuota supuesta)
LINES = (("delantero", 0.28, 0.36, 6.00),
         ("extremo", 0.18, 0.22, 9.50),
         ("mediocampista", 0.12, 0.10, 15.00),
         ("defensa", 0.04, 0.06, 30.00))
LADDER_RIVAL = (0.75, 0.95, 1.15, 1.35, 1.55)


def _phase_last(team_lambda, rival_lambda, share):
    total = team_lambda + rival_lambda
    if total <= 0:
        return 0.0
    return (team_lambda * share / total
            * (1.0 - math.exp(-total)))


def probabilities(team_lambda=TEAM_LAMBDA,
                  rival_lambda=RIVAL_LAMBDA,
                  late_fraction=LATE_FRACTION):
    if team_lambda <= 0 or rival_lambda < 0 \
            or not 0.0 <= late_fraction <= 1.0:
        raise ValueError("supuestos fuera de rango")
    early = 1.0 - late_fraction
    no_late_goal = math.exp(
        -(team_lambda + rival_lambda) * late_fraction)
    out = {}
    for key, share_early, share_late, _odds in LINES:
        p_early = _phase_last(team_lambda * early,
                              rival_lambda * early,
                              share_early)
        p_late = _phase_last(team_lambda * late_fraction,
                             rival_lambda * late_fraction,
                             share_late)
        out[key] = no_late_goal * p_early + p_late
    return out


def line_terms(key, team_lambda=TEAM_LAMBDA,
               rival_lambda=RIVAL_LAMBDA):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("jugador supuesto no soportado")
    _key, share_early, share_late, odds = match[0]
    prob = probabilities(team_lambda, rival_lambda)[key]
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    mean_share = ((1.0 - LATE_FRACTION) * share_early
                  + LATE_FRACTION * share_late)
    return {"key": key, "share_early": share_early,
            "share_late": share_late, "odds": odds,
            "mean_share": mean_share,
            "player_lambda": team_lambda * mean_share,
            "prob": prob, "ev_per_unit": ev,
            "kelly": max(0.0, ev / b),
            "breakeven_odds": 1.0 / prob,
            "anytime_prob": 1.0 - math.exp(
                -team_lambda * mean_share)}


def analyze(team_lambda=TEAM_LAMBDA,
            rival_lambda=RIVAL_LAMBDA):
    if team_lambda <= 0 or rival_lambda < 0:
        raise ValueError("lambdas supuestos positivos")
    chosen = {row[0]: line_terms(row[0], team_lambda,
                                  rival_lambda)
              for row in LINES}
    total = team_lambda + rival_lambda
    return {"team_lambda": team_lambda,
            "rival_lambda": rival_lambda,
            "late_fraction": LATE_FRACTION,
            "chosen": chosen,
            "no_goal_prob": math.exp(-total),
            "ladder": [{"rival_lambda": x,
                        **{row[0]: line_terms(
                            row[0], team_lambda, x)
                           for row in LINES}}
                       for x in LADDER_RIVAL]}
