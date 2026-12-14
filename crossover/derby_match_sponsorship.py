"""Patrocinio del partido derbi / derby match (ola 75).

ILUSTRATIVO ETIQUETADO: ningun derbi supuesto, club
supuesto, rivalidad supuesta, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto tributo supuesto (ola 74, el homenaje
supuesto con inventario supuesto chico supuesto) y de
la gala supuesta benefica supuesta (ola 73): el derbi
supuesto es el partido supuesto de rivalidad supuesta,
con audiencia supuesta grande supuesta, atencion
supuesta alta supuesta y un valor supuesto de
rivalidad supuesta que NO se cuenta supuesto en el CPM
supuesto, declarado. La visibilidad supuesta honesta
multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,28 M supuestos, impresiones supuestas 48 M
supuestas, en cuadro supuesto 42 % supuesto, logo
supuesto legible supuesto 62 % supuesto, atencion
supuesta 74 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 26,0 %
supuesto; CPM supuesto crudo $5,83 supuesto y CPM
supuesto atento de derbi supuesto $30,27 supuesto,
sobre supuesta la referencia supuesta $25 supuesto. A
la referencia supuesta el inventario supuesto vale
$0,23 M supuestos y bastarian 58,1 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
75,1 % supuesto, sobre supuesta la supuesta 62 %
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto de rivalidad supuesta ni de taquilla
supuesta. Educacion, no valoracion real.
"""
FEE = 0.28
IN_FRAME = 0.42
LEGIBLE = 0.62
ATTENTION = 0.74
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (24.0, 36.0, 48.0, 60.0, 80.0)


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
            "derby_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=48.0, fee=FEE,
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
