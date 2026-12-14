"""Patrocinio del partido inaugural / opening match
(ola 84).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
inaugural supuesto, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto de liga supuesta (ola 81, una jornada
supuesta cualquiera supuesta de la tabla supuesta) y
del partido supuesto amistoso supuesto (ola 82, sin
puntos supuestos): aqui es el primer partido supuesto
de la temporada supuesta, con la atencion supuesta de
la novedad supuesta y fee supuesto mayor supuesto. El
valor supuesto de abrir supuesta la temporada
supuesta, la ceremonia supuesta y la foto supuesta
historica supuesta NO se cuentan supuestos en el CPM
supuesto, declarado. La visibilidad supuesta honesta
multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,22 M supuestos, impresiones supuestas 56 M
supuestas, en cuadro supuesto 38 % supuesto, logo
supuesto legible supuesto 66 % supuesto, atencion
supuesta 74 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 25,1 %
supuesto; CPM supuesto crudo $3,93 supuesto y CPM
supuesto atento del partido supuesto inaugural
supuesto $21,17 supuesto, bajo supuesta la referencia
supuesta $25 supuesto: esta cuenta supuesta si cierra
supuesto. A la referencia supuesta el inventario
supuesto vale $0,26 M supuestos y bastarian 47,4 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 55,9 % supuesto, bajo supuesta la
supuesta 66 % supuesta. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto de ceremonia
supuesta ni de novedad supuesta. Educacion, no
valoracion real.
"""
FEE = 0.22
IN_FRAME = 0.38
LEGIBLE = 0.66
ATTENTION = 0.74
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (28.0, 42.0, 56.0, 70.0, 84.0)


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
            "opening_match_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=56.0, fee=FEE,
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
