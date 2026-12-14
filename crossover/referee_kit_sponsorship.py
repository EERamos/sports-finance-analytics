"""Patrocinio del kit arbitral (ola 52), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun arbitro, liga,
patrocinador, audiencia ni fee real. Distinto del
brazalete (ola 51, un jugador supuesto por equipo
supuesto que concentra supuestos planos supuestos) y de
la manga (ola 43, todos los jugadores supuestos): el kit
supuesto arbitral supuesto lo lleva supuesto el equipo
supuesto arbitral supuesto completo supuesto, que sale
supuesto en cuadro supuesto en cada pausa supuesta y
protesta supuesta pero supuesto rara vez supuesto en el
plano supuesto de la celebracion supuesta, y cuya
neutralidad supuesta puede supuesta limitar supuesto el
inventario supuesto vendible supuesto, declarado, no
modelado supuesto. La visibilidad supuesta honesta
multiplica impresiones supuestas por kit supuesto en
cuadro supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto $0,35 M
supuestos/ano supuesto, impresiones supuestas 400 M
supuestas, kit supuesto arbitral supuesto en cuadro
supuesto 18 % supuesto, logo supuesto legible supuesto
35 % supuesto de ese tiempo supuesto, atencion supuesta
40 % supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 6,3 % supuesto; CPM
supuesto crudo $0,88 supuesto pero CPM supuesto atento
del kit supuesto arbitral supuesto $34,72 supuesto. A la
referencia supuesta el inventario supuesto vale $0,25 M
supuestos y harian falta 555,6 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
48,6 % supuesto. Declarado: en cuadro supuesto,
legibilidad supuesta y atencion supuesta independientes,
sin restriccion supuesta de neutralidad supuesta
modelada supuesta. Educacion, no valoracion real.
"""

FEE = 0.35           # $M supuestos por ano supuesto
IN_FRAME = 0.18      # kit supuesto arbitral en cuadro
LEGIBLE = 0.35       # logo supuesto legible supuesto
ATTENTION = 0.40     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (200.0, 400.0, 600.0, 800.0)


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
            "referee_kit_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=400.0, fee=FEE,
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
