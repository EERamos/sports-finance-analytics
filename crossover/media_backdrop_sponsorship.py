"""Patrocinio del fondo de medios / media backdrop
(ola 58).

ILUSTRATIVO ETIQUETADO: ningun fondo supuesto, equipo,
patrocinador, audiencia ni fee real. Distinto del peto
supuesto de calentamiento supuesto (ola 57) y del
banquillo supuesto (ola 56): el fondo supuesto de
medios supuesto (backdrop supuesto de rueda supuesta de
prensa supuesta y zona supuesta mixta supuesta) esta
supuesto quieto supuesto detras supuesto del jugador
supuesto, asi que entra supuesto en cuadro supuesto
casi siempre supuesto, pero el logo supuesto compite
supuesto con toda la parrilla supuesta de logos
supuestos y la atencion supuesta va supuesta a la cara
supuesta y a la respuesta supuesta, no al fondo
supuesto. La visibilidad supuesta honesta multiplica
impresiones supuestas por fondo supuesto en cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto $0,42 M
supuestos/ano supuesto, impresiones supuestas 90 M
supuestas, fondo supuesto en cuadro supuesto 68 %
supuesto, logo supuesto legible supuesto 55 % supuesto
de ese tiempo supuesto, atencion supuesta 50 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 37,4 % supuesto, la mas
alta supuesta de la serie supuesta de activos supuestos
de borde supuesto -; CPM supuesto crudo $4,67 supuesto
y CPM supuesto atento del fondo supuesto $24,96
supuesto, justo bajo supuesto la referencia supuesta
$25 supuesto. A la referencia supuesta el inventario
supuesto vale $0,42 M supuestos y harian falta 89,8 M
de impresiones supuestas: el fee supuesto esta supuesto
calibrado supuesto al borde supuesto. La legibilidad
supuesta de equilibrio es 54,9 % supuesto, apenas bajo
supuesto la supuesta 55 % supuesta. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de fotos
supuestas de archivo supuesto ni de recortes supuestos
sociales supuestos. Educacion, no valoracion real.
"""

FEE = 0.42           # $M supuestos por ano supuesto
IN_FRAME = 0.68      # fondo supuesto en cuadro supuesto
LEGIBLE = 0.55       # logo supuesto legible supuesto
ATTENTION = 0.50     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (45.0, 90.0, 135.0, 180.0)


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
            "backdrop_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=90.0, fee=FEE,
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
