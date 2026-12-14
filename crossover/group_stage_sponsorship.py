"""Patrocinio de la fase de grupos / group stage
(ola 80).

ILUSTRATIVO ETIQUETADO: ninguna fase supuesta de grupos
supuestos, club supuesto, torneo supuesto, fecha
supuesta, patrocinador, audiencia ni fee real. Distinto
de los cuartos supuestos de final supuesta (ola 79, la
ronda supuesta de ocho equipos supuestos) y del partido
supuesto de playoff supuesto (ola 77): en la fase
supuesta de grupos supuestos el inventario supuesto se
reparte entre muchos partidos supuestos y el valor
supuesto de clasificar supuesto a la siguiente ronda
supuesta NO se cuenta supuesto en el CPM supuesto,
declarado. La visibilidad supuesta honesta multiplica
impresiones supuestas por en-cuadro supuesto y por logo
supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,26 M supuestos, impresiones supuestas 58 M
supuestas, en cuadro supuesto 41 % supuesto, logo
supuesto legible supuesto 70 % supuesto, atencion
supuesta 77 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 28,7 %
supuesto; CPM supuesto crudo $4,48 supuesto y CPM
supuesto atento de fase supuesta de grupos supuestos
$20,28 supuesto, bajo supuesta la referencia supuesta
$25 supuesto: esta cuenta supuesta si cierra supuesto,
al reves que los cuartos supuestos. A la referencia
supuesta el inventario supuesto vale $0,32 M supuestos
y harian falta 47,1 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 56,8 % supuesto,
bajo supuesta la supuesta 70 % supuesta. Declarado:
en cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de
clasificacion supuesta ni de taquilla supuesta.
Educacion, no valoracion real.
"""
FEE = 0.26
IN_FRAME = 0.41
LEGIBLE = 0.70
ATTENTION = 0.77
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (29.0, 43.5, 58.0, 72.5, 87.0)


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
            "group_stage_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=58.0, fee=FEE,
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
