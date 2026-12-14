"""Patrocinio de la semifinal / semifinal (ola 78).

ILUSTRATIVO ETIQUETADO: ninguna semifinal supuesta,
club supuesto, ronda supuesta, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto de playoff supuesto (ola 77, la
eliminatoria supuesta generica) y de la final supuesta
de copa supuesta (ola 76, el partido supuesto unico
supuesto de trofeo supuesto): la semifinal supuesta es
la ronda supuesta previa a la final supuesta, y el
valor supuesto de llegar supuesto a la final supuesta
NO se cuenta supuesto en el CPM supuesto, declarado.
La visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,28 M supuestos, impresiones supuestas 44 M
supuestas, en cuadro supuesto 46 % supuesto, logo
supuesto legible supuesto 73 % supuesto, atencion
supuesta 80 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 33,6 %
supuesto; CPM supuesto crudo $6,36 supuesto y CPM
supuesto atento de semifinal supuesta $23,69 supuesto,
bajo supuesta la referencia supuesta $25 supuesto: a
diferencia del playoff supuesto, esta cuenta supuesta
si cierra supuesto. A la referencia supuesta el
inventario supuesto vale $0,30 M supuestos y bastarian
41,7 M de impresiones supuestas. La legibilidad
supuesta de equilibrio es 69,2 % supuesto, bajo
supuesta la supuesta 73 % supuesta. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de final
supuesta ni de taquilla supuesta. Educacion, no
valoracion real.
"""
FEE = 0.28
IN_FRAME = 0.46
LEGIBLE = 0.73
ATTENTION = 0.80
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (22.0, 33.0, 44.0, 55.0, 66.0)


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
            "semifinal_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=44.0, fee=FEE,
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
