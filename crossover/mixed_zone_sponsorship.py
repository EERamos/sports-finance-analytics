"""Patrocinio de la zona mixta / mixed zone (ola 59).

ILUSTRATIVO ETIQUETADO: ninguna zona supuesta, equipo,
patrocinador, audiencia ni fee real. Distinto del fondo
supuesto de medios supuesto (ola 58, backdrop supuesto
de rueda supuesta de prensa supuesta): la zona supuesta
mixta supuesta se patrocina supuesta en las barreras
supuestas, el suelo supuesto y las posiciones supuestas
de entrevista supuesta por donde pasa supuesto el
jugador supuesto caminando supuesto, entra supuesto en
cuadro supuesto menos supuesto que el backdrop supuesto
quieto supuesto, pero el logo supuesto se ve supuesto
mas cerca supuesto y mas legible supuesto, y la
atencion supuesta es de entrevista supuesta cercana
supuesta. La visibilidad supuesta honesta multiplica
impresiones supuestas por zona supuesta en cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto $0,26 M
supuestos/ano supuesto, impresiones supuestas 55 M
supuestas, zona supuesta en cuadro supuesto 46 %
supuesto, logo supuesto legible supuesto 62 % supuesto
de ese tiempo supuesto, atencion supuesta 58 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 28,5 % supuesto; CPM
supuesto crudo $4,73 supuesto y CPM supuesto atento de
la zona supuesta $28,58 supuesto, sobre supuesta la
referencia supuesta $25 supuesto, al reves del fondo
supuesto de medios supuesto (ola 58), que quedaba
supuesto justo bajo supuesto. A la referencia supuesta
el inventario supuesto vale $0,23 M supuestos y harian
falta 62,9 M de impresiones supuestas. La legibilidad
supuesta de equilibrio es 70,9 % supuesto, muy sobre
supuesta la supuesta 62 % supuesta. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de
activacion supuesta presencial supuesta ni de recortes
supuestos sociales supuestos. Educacion, no valoracion
real.
"""

FEE = 0.26           # $M supuestos por ano supuesto
IN_FRAME = 0.46      # zona supuesta en cuadro supuesto
LEGIBLE = 0.62       # logo supuesto legible supuesto
ATTENTION = 0.58     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (30.0, 55.0, 80.0, 110.0)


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
            "mixed_zone_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=55.0, fee=FEE,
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
