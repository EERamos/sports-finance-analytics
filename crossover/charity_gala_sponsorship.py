"""Patrocinio de la gala benefica / charity gala match
(ola 73).

ILUSTRATIVO ETIQUETADO: ninguna gala supuesta benefica
supuesta, partido supuesto, club supuesto, fecha
supuesta, patrocinador, audiencia ni fee real.
Distinto del partido supuesto benefico supuesto (ola
63, una jornada supuesta de partido supuesto) y del
partido supuesto memorial supuesto (ola 72): la gala
supuesta benefica supuesta es el evento supuesto
social supuesto alrededor del partido supuesto, cena
supuesta, subasta supuesta y alfombra supuesta, con
en-cuadro supuesto y atencion supuesta mayores
supuestos que el partido supuesto solo supuesto, pero
un fee supuesto mayor supuesto y un valor supuesto
filantropico supuesto que NO se cuenta supuesto en el
CPM supuesto, declarado. La visibilidad supuesta
honesta multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,14 M supuestos, impresiones supuestas 30 M
supuestas, en cuadro supuesto 34 % supuesto, logo
supuesto legible supuesto 58 % supuesto, atencion
supuesta 71 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 19,7 %
supuesto; CPM supuesto crudo $4,67 supuesto y CPM
supuesto atento de gala supuesta $33,33 supuesto,
sobre supuesta la referencia supuesta $25 supuesto. A
la referencia supuesta el inventario supuesto vale
$0,11 M supuestos y bastarian 40,0 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
77,3 % supuesto, sobre supuesta la supuesta 58 %
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto filantropico supuesto ni de recaudacion
supuesta. Educacion, no valoracion real.
"""
FEE = 0.14
IN_FRAME = 0.34
LEGIBLE = 0.58
ATTENTION = 0.71
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (15.0, 22.0, 30.0, 40.0, 55.0)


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
            "gala_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=30.0, fee=FEE,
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
