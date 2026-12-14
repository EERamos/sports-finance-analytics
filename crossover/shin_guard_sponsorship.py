"""Patrocinio de las espinilleras (ola 50), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningunas espinilleras, liga,
patrocinador, audiencia ni fee real. Distinto de las
botas (ola 49, parte supuesta baja supuesta del cuadro
supuesto) y del guante (ola 48, borde supuesto): las
espinilleras supuestas van bajo la media supuesta casi
siempre supuesta, asi que solo asoman supuestas en
planos supuestos muy cortos supuestos o cuando la media
supuesta se baja supuesta. La visibilidad supuesta
honesta multiplica impresiones supuestas por
espinilleras supuestas en cuadro supuesto y por logo
supuesto legible supuesto, no por la audiencia supuesta
completa.

Titular con supuestos por defecto (fee supuesto $0,15 M
supuestos/ano supuesto, impresiones supuestas 200 M
supuestas, espinilleras supuestas en cuadro supuesto
8 % supuesto, logo supuesto legible supuesto 30 %
supuesto de ese tiempo supuesto, atencion supuesta
40 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 2,4 %
supuesto; CPM supuesto crudo $0,75 supuesto pero CPM
supuesto atento de las espinilleras supuestas $78,13
supuesto, mas de tres veces la referencia supuesta. A
la referencia supuesta el inventario supuesto vale
$0,05 M supuestos y harian falta 625,0 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
93,8 % supuesto: casi todo el tiempo supuesto en cuadro
supuesto tendria que leerse supuesto, justo lo que la
media supuesta impide supuesta. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes. Educacion, no valoracion real.
"""

FEE = 0.15           # $M supuestos por ano supuesto
IN_FRAME = 0.08      # espinilleras supuestas en cuadro
LEGIBLE = 0.30       # logo supuesto legible supuesto
ATTENTION = 0.40     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (100.0, 200.0, 400.0, 625.0)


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
            "shin_guard_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=200.0, fee=FEE,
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
