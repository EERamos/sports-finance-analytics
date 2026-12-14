"""Patrocinio del partido de pretemporada / preseason
match (ola 86).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto de
pretemporada supuesta, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto de clausura supuesta (ola 85, el
ultimo supuesto de la temporada supuesta), del
inaugural supuesto (ola 84) y del amistoso supuesto
(ola 82): aqui es el partido supuesto de preparacion
supuesta antes supuesta de la temporada supuesta, con
atencion supuesta menor supuesta y fee supuesto menor
supuesto. El valor supuesto de probar supuestos
jugadores supuestos o de vender supuestos abonos
supuestos NO se cuenta supuesto en el CPM supuesto,
declarado. La visibilidad supuesta honesta multiplica
impresiones supuestas por en-cuadro supuesto y por
logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,14 M supuestos, impresiones supuestas 38 M
supuestas, en cuadro supuesto 34 % supuesto, logo
supuesto legible supuesto 60 % supuesto, atencion
supuesta 64 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 20,4 %
supuesto; CPM supuesto crudo $3,68 supuesto y CPM
supuesto atento del partido supuesto de pretemporada
supuesta $28,22 supuesto, sobre supuesta la referencia
supuesta $25 supuesto: esta cuenta supuesta no cierra
supuesto. A la referencia supuesta el inventario
supuesto vale $0,12 M supuestos y bastarian 42,9 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 67,7 % supuesto, sobre supuesta la
supuesta 60 % supuesta. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto de preparacion
supuesta ni de abonos supuestos. Educacion, no
valoracion real.
"""
FEE = 0.14
IN_FRAME = 0.34
LEGIBLE = 0.60
ATTENTION = 0.64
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
            "preseason_match_attentive_cpm":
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
