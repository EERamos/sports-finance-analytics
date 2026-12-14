"""Patrocinio del partido de clausura / closing match
(ola 85).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto de
clausura supuesta, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto inaugural supuesto (ola 84, el primero
supuesto de la temporada supuesta) y del partido
supuesto de liga supuesta (ola 81, una jornada supuesta
cualquiera supuesta): aqui es el ultimo partido supuesto
de la temporada supuesta, con la atencion supuesta de la
despedida supuesta y fee supuesto algo menor supuesto
que el inaugural supuesto. El valor supuesto de cerrar
supuesta la temporada supuesta, la ceremonia supuesta y
la foto supuesta de despedida supuesta NO se cuentan
supuestos en el CPM supuesto, declarado. La visibilidad
supuesta honesta multiplica impresiones supuestas por
en-cuadro supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,20 M supuestos, impresiones supuestas 52 M
supuestas, en cuadro supuesto 37 % supuesto, logo
supuesto legible supuesto 65 % supuesto, atencion
supuesta 72 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 24,1 %
supuesto; CPM supuesto crudo $3,85 supuesto y CPM
supuesto atento del partido supuesto de clausura
supuesta $22,21 supuesto, bajo supuesta la referencia
supuesta $25 supuesto: esta cuenta supuesta si cierra
supuesto. A la referencia supuesta el inventario
supuesto vale $0,23 M supuestos y bastarian 46,2 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 57,8 % supuesto, bajo supuesta la
supuesta 65 % supuesta. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto de ceremonia
supuesta ni de despedida supuesta. Educacion, no
valoracion real.
"""
FEE = 0.20
IN_FRAME = 0.37
LEGIBLE = 0.65
ATTENTION = 0.72
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (26.0, 39.0, 52.0, 65.0, 78.0)


def effective_visibility(in_frame=IN_FRAME,
                         legible=LEGIBLE):
    if not 0.0 <= in_frame <= 1.0 \
            or not 0.0 <= legible <= 1.0:
        raise ValueError("visibilidades supuestas fuera de rango")
    return in_frame * legible


def implied_cpm(fee, impressions_millions,
                attention=ATTENTION):
    if fee <= 0 or impressions_millions <= 0 \
            or not 0.0 < attention <= 1.0:
        raise ValueError("supuestos positivos")
    visibility = effective_visibility()
    attentive = impressions_millions * visibility \
        * attention
    return {"fee": fee,
            "impressions_millions": impressions_millions,
            "effective_visibility": visibility,
            "attentive_millions": attentive,
            "raw_cpm": fee * 1000.0 / impressions_millions,
            "closing_match_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=52.0, fee=FEE,
            attention=ATTENTION,
            benchmark_cpm=BENCHMARK_CPM):
    if impressions_millions <= 0 or fee <= 0 \
            or benchmark_cpm <= 0:
        raise ValueError("supuestos positivos")
    chosen = implied_cpm(fee, impressions_millions,
                         attention)
    required_attentive = fee * 1000.0 / benchmark_cpm
    required_raw = required_attentive \
        / (chosen["effective_visibility"] * attention)
    vis_be = required_attentive \
        / (impressions_millions * attention)
    return {"chosen": chosen,
            "benchmark_cpm": benchmark_cpm,
            "value_at_benchmark":
                chosen["attentive_millions"]
                * benchmark_cpm / 1000.0,
            "required_raw_millions": required_raw,
            "breakeven_visibility": vis_be,
            "breakeven_legible": vis_be / IN_FRAME,
            "ladder": [implied_cpm(fee, imp, attention)
                       for imp in LADDER_IMPRESSIONS]}
