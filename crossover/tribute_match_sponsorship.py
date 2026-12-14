"""Patrocinio del partido tributo / tribute match
(ola 74).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto tributo
supuesto, homenajeado supuesto, club supuesto, fecha
supuesta, patrocinador, audiencia ni fee real.
Distinto de la gala supuesta benefica supuesta (ola
73, el evento supuesto social supuesto), del partido
supuesto memorial supuesto (ola 72) y del testimonial
supuesto: el tributo supuesto honra supuesto a una
figura supuesta viva supuesta o a una trayectoria
supuesta, con atencion supuesta alta supuesta pero
inventario supuesto chico supuesto, y un valor
supuesto de homenaje supuesto que NO se cuenta
supuesto en el CPM supuesto, declarado. La visibilidad
supuesta honesta multiplica impresiones supuestas por
en-cuadro supuesto y por logo supuesto legible
supuesto.

Titular con supuestos por defecto (fee supuesto
$0,10 M supuestos, impresiones supuestas 22 M
supuestas, en cuadro supuesto 30 % supuesto, logo
supuesto legible supuesto 55 % supuesto, atencion
supuesta 68 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 16,5 %
supuesto; CPM supuesto crudo $4,55 supuesto y CPM
supuesto atento de tributo supuesto $40,51 supuesto,
sobre supuesta la referencia supuesta $25 supuesto. A
la referencia supuesta el inventario supuesto vale
$0,06 M supuestos y bastarian 35,7 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
89,1 % supuesto, sobre supuesta la supuesta 55 %
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto de homenaje supuesto ni de recaudacion
supuesta. Educacion, no valoracion real.
"""
FEE = 0.10
IN_FRAME = 0.30
LEGIBLE = 0.55
ATTENTION = 0.68
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (10.0, 15.0, 22.0, 32.0, 45.0)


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
            "tribute_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=22.0, fee=FEE,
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
