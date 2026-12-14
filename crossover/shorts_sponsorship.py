"""Patrocinio de shorts/pantalon (ola 44), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, patrocinador,
audiencia ni fee real. Distinto de manga (ola 43,
visibilidad union supuesta de dos mangas supuestas) y
de ropa de entrenamiento (ola 42, solape supuesto de
audiencia supuesta): el logo supuesto del short
supuesto se ve segun el estado supuesto de la camara
supuesta, en plano abierto supuesto casi no se lee y
en primer plano supuesto de pausa supuesta se lee
bien. La visibilidad supuesta honesta es la mezcla
supuesta ponderada por estado supuesto, no el mejor
estado supuesto ni el promedio simple supuesto.

Titular con supuestos por defecto (fee supuesto $0,6 M
supuestos/ano supuesto, impresiones supuestas 150 M
supuestas, plano abierto supuesto 70 % supuesto del
tiempo supuesto con visibilidad supuesta 15 % supuesto,
primer plano supuesto 30 % supuesto con visibilidad
supuesta 60 % supuesto, atencion supuesta 55 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta mezclada 28,5 % supuesto; CPM
supuesto crudo $4,00 supuesto pero CPM supuesto atento
por estado supuesto $25,52 supuesto, apenas sobre la
referencia supuesta. A la referencia supuesta el
inventario supuesto vale $0,59 M supuestos y harian
falta 153,1 M de impresiones supuestas crudas. El
primer plano supuesto de equilibrio es 31,3 %
supuesto del tiempo supuesto: un poco mas de pausa
supuesta y el activo supuesto se paga solo. Declarado:
mezcla supuesta lineal, sin valor supuesto de
asociacion. Educacion, no valoracion real.
"""

FEE = 0.6             # $M supuestos por ano supuesto
WIDE_SHARE = 0.70     # tiempo supuesto en plano abierto
WIDE_VIS = 0.15       # visibilidad supuesta en abierto
CLOSE_VIS = 0.60      # visibilidad supuesta en primer plano
ATTENTION = 0.55      # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (75.0, 150.0, 225.0, 300.0)


def blended_visibility(wide_share=WIDE_SHARE,
                       wide_vis=WIDE_VIS,
                       close_vis=CLOSE_VIS):
    if not 0.0 <= wide_share <= 1.0 \
            or not 0.0 <= wide_vis <= 1.0 \
            or not 0.0 <= close_vis <= 1.0:
        raise ValueError("visibilidades supuestas fuera de rango")
    return wide_share * wide_vis \
        + (1.0 - wide_share) * close_vis


def implied_cpm(fee, impressions_millions,
                attention=ATTENTION):
    if fee <= 0 or impressions_millions <= 0 \
            or not 0.0 < attention <= 1.0:
        raise ValueError("supuestos positivos")
    blended = blended_visibility()
    attentive = impressions_millions * blended * attention
    return {"fee": fee,
            "impressions_millions": impressions_millions,
            "blended_visibility": blended,
            "attentive_millions": attentive,
            "raw_cpm": fee * 1000.0 / impressions_millions,
            "state_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=150.0, fee=FEE,
            attention=ATTENTION,
            benchmark_cpm=BENCHMARK_CPM):
    if impressions_millions <= 0 or fee <= 0 \
            or benchmark_cpm <= 0:
        raise ValueError("supuestos positivos")
    chosen = implied_cpm(fee, impressions_millions,
                         attention)
    required_attentive = fee * 1000.0 / benchmark_cpm
    required_raw = required_attentive \
        / (chosen["blended_visibility"] * attention)
    # Visibilidad supuesta de equilibrio y primer plano
    # supuesto que la logra: vis = WIDE_VIS + x*(CLOSE-WIDE).
    vis_be = required_attentive \
        / (impressions_millions * attention)
    close_be = (vis_be - WIDE_VIS) / (CLOSE_VIS - WIDE_VIS)
    return {"chosen": chosen,
            "benchmark_cpm": benchmark_cpm,
            "value_at_benchmark":
                chosen["attentive_millions"]
                * benchmark_cpm / 1000.0,
            "required_raw_millions": required_raw,
            "breakeven_visibility": vis_be,
            "breakeven_close_share": close_be,
            "ladder": [implied_cpm(fee, imp, attention)
                       for imp in LADDER_IMPRESSIONS]}
