"""Patrocinio del brazalete de capitan (ola 51), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun brazalete, liga,
patrocinador, audiencia ni fee real. Distinto de las
espinilleras (ola 50, bajo la media supuesta casi siempre
supuesta) y de la manga (ola 43, todos los jugadores
supuestos): el brazalete supuesto lo lleva supuesto UN
solo jugador supuesto por equipo supuesto, pero supuesto
ese jugador supuesto concentra supuestos los planos
supuestos cortos supuestos, sorteo supuesto, protesta
supuesta, celebracion supuesta. Escasez supuesta contra
concentracion supuesta: la visibilidad supuesta honesta
multiplica impresiones supuestas por brazalete supuesto
en cuadro supuesto y por logo supuesto legible supuesto,
no por la audiencia supuesta completa.

Titular con supuestos por defecto (fee supuesto $0,60 M
supuestos/ano supuesto, impresiones supuestas 300 M
supuestas, brazalete supuesto en cuadro supuesto 25 %
supuesto, logo supuesto legible supuesto 50 % supuesto
de ese tiempo supuesto, atencion supuesta 45 % supuesta,
CPM de referencia supuesto $25 supuesto): visibilidad
supuesta efectiva 12,5 % supuesto; CPM supuesto crudo
$2,00 supuesto pero CPM supuesto atento del brazalete
supuesto $35,56 supuesto. A la referencia supuesta el
inventario supuesto vale $0,42 M supuestos y harian falta
426,7 M de impresiones supuestas. La legibilidad supuesta
de equilibrio es 71,1 % supuesto: el plano supuesto corto
supuesto tendria que leerse supuesto casi siempre
supuesto. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, un solo
brazalete supuesto por equipo supuesto. Educacion, no
valoracion real.
"""

FEE = 0.60           # $M supuestos por ano supuesto
IN_FRAME = 0.25      # brazalete supuesto en cuadro
LEGIBLE = 0.50       # logo supuesto legible supuesto
ATTENTION = 0.45     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (150.0, 300.0, 450.0, 600.0)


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
            "armband_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=300.0, fee=FEE,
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
