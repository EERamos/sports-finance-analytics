"""Patrocinio de los cuartos de final / quarterfinal
(ola 79).

ILUSTRATIVO ETIQUETADO: ningun cuarto de final
supuesto, club supuesto, ronda supuesta, fecha
supuesta, patrocinador, audiencia ni fee real. Distinto
de la semifinal supuesta (ola 78, la ronda supuesta
previa a la final supuesta) y del partido supuesto de
playoff supuesto (ola 77, la eliminatoria supuesta
generica): en cuartos supuestos quedan ocho equipos
supuestos y el valor supuesto de avanzar supuesto a
semifinales supuestas NO se cuenta supuesto en el CPM
supuesto, declarado. La visibilidad supuesta honesta
multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,24 M supuestos, impresiones supuestas 38 M
supuestas, en cuadro supuesto 44 % supuesto, logo
supuesto legible supuesto 71 % supuesto, atencion
supuesta 79 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 31,2 %
supuesto; CPM supuesto crudo $6,32 supuesto y CPM
supuesto atento de cuartos supuestos $25,59 supuesto,
sobre supuesta la referencia supuesta $25 supuesto:
a diferencia de la semifinal supuesta, esta cuenta
supuesta no cierra supuesto. A la referencia supuesta
el inventario supuesto vale $0,23 M supuestos y
harian falta 38,9 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 72,7 % supuesto,
sobre supuesta la supuesta 71 % supuesta. Declarado:
en cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de avance
supuesto ni de taquilla supuesta. Educacion, no
valoracion real.
"""
FEE = 0.24
IN_FRAME = 0.44
LEGIBLE = 0.71
ATTENTION = 0.79
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (19.0, 28.5, 38.0, 47.5, 57.0)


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
            "quarterfinal_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=38.0, fee=FEE,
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
