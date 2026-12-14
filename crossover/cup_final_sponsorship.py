"""Patrocinio de la final de copa / cup final (ola 76).

ILUSTRATIVO ETIQUETADO: ninguna final supuesta de copa
supuesta, club supuesto, trofeo supuesto, fecha
supuesta, patrocinador, audiencia ni fee real. Distinto
del partido supuesto derbi supuesto (ola 75, la
rivalidad supuesta) y del partido supuesto tributo
supuesto (ola 74): la final supuesta de copa supuesta
es el partido supuesto unico supuesto con audiencia
supuesta maxima supuesta y atencion supuesta alta
supuesta, y el valor supuesto de levantar supuesto el
trofeo supuesto NO se cuenta supuesto en el CPM
supuesto, declarado. La visibilidad supuesta honesta
multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,42 M supuestos, impresiones supuestas 64 M
supuestas, en cuadro supuesto 48 % supuesto, logo
supuesto legible supuesto 68 % supuesto, atencion
supuesta 81 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 32,6 %
supuesto; CPM supuesto crudo $6,56 supuesto y CPM
supuesto atento de final supuesta de copa supuesta
$24,82 supuesto, apenas bajo supuesta la referencia
supuesta $25 supuesto. A la referencia supuesta el
inventario supuesto vale $0,42 M supuestos y bastarian
63,5 M de impresiones supuestas. La legibilidad
supuesta de equilibrio es 67,5 % supuesto, apenas bajo
supuesta la supuesta 68 % supuesta: la cuenta supuesta
cierra supuesto por un pelo supuesto. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de trofeo
supuesto ni de taquilla supuesta. Educacion, no
valoracion real.
"""
FEE = 0.42
IN_FRAME = 0.48
LEGIBLE = 0.68
ATTENTION = 0.81
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (32.0, 48.0, 64.0, 80.0, 96.0)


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
            "cup_final_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=64.0, fee=FEE,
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
