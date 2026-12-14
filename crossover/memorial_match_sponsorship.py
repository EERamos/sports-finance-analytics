"""Patrocinio del partido memorial / memorial match
(ola 72).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
memorial supuesto, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto de veteranos supuestos (ola 71,
exjugadores supuestos de varias epocas supuestas), del
de exalumnos supuestos (ola 70) y del homenaje supuesto
(ola 64): el partido supuesto memorial supuesto honra
supuesto a una figura supuesta fallecida supuesta o a
una causa supuesta conmemorativa supuesta, audiencia
supuesta mas chica supuesta, atencion supuesta alta
supuesta y un valor supuesto conmemorativo supuesto
que NO se cuenta supuesto en el CPM supuesto, declarado.
La visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,09 M supuestos, impresiones supuestas 24 M
supuestas, en cuadro supuesto 28 % supuesto, logo
supuesto legible supuesto 52 % supuesto, atencion
supuesta 66 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 14,6 %
supuesto; CPM supuesto crudo $3,75 supuesto y CPM
supuesto atento memorial supuesto $39,02 supuesto,
sobre supuesta la referencia supuesta $25 supuesto. A
la referencia supuesta el inventario supuesto vale
$0,06 M supuestos y bastarian 37,5 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
81,2 % supuesto, sobre supuesta la supuesta 52 %
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto conmemorativo supuesto ni de recaudacion
supuesta. Educacion, no valoracion real.
"""
FEE = 0.09           # $M supuestos por partido memorial supuesto
IN_FRAME = 0.28      # memorial supuesto en cuadro supuesto
LEGIBLE = 0.52       # logo supuesto legible supuesto
ATTENTION = 0.66     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (12.0, 18.0, 24.0, 32.0, 42.0)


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
            "memorial_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=24.0, fee=FEE,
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
