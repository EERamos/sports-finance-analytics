"""Patrocinio del tunel / entrada al campo (ola 55).

ILUSTRATIVO ETIQUETADO: ningun tunel supuesto, arco
supuesto de entrada supuesta, patrocinador, audiencia
ni fee real. Distinto del baile supuesto (ola 54, grupo
supuesto en movimiento supuesto) y de la mascota
supuesta (ola 53): el arco supuesto de entrada supuesta
sale supuesto en la toma supuesta breve supuesta de la
salida supuesta de equipos supuestos, poco supuesto
tiempo supuesto en cuadro supuesto, pero el logo
supuesto esta supuesto quieto supuesto, grande
supuesto y legible supuesto, y la atencion supuesta es
supuesta media supuesta porque el espectador supuesto
mira supuestos a los jugadores supuestos, no al arco
supuesto. La visibilidad supuesta honesta multiplica
impresiones supuestas por arco supuesto en cuadro
supuesto y por logo supuesto legible supuesto; la
foto supuesta de la alineacion supuesta no se cuenta
supuesta dos veces supuestas.

Titular con supuestos por defecto (fee supuesto $0,60 M
supuestos/ano supuesto, impresiones supuestas 500 M
supuestas, arco supuesto en cuadro supuesto 12 %
supuesto, logo supuesto legible supuesto 70 % supuesto
de ese tiempo supuesto, atencion supuesta 55 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 8,4 % supuesto; CPM
supuesto crudo $1,20 supuesto pero CPM supuesto atento
del tunel supuesto $25,97 supuesto, apenas supuesto
sobre supuesto la referencia supuesta, a pesar de la
legibilidad supuesta alta supuesta, porque la toma
supuesta es supuesta breve supuesta. A la referencia
supuesta el inventario supuesto vale $0,58 M supuestos
y harian falta 519,5 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 72,7 % supuesto,
casi la supuesta asumida supuesta. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto de contenido
supuesto social supuesto ni de la foto supuesta de
alineacion supuesta. Educacion, no valoracion real.
"""

FEE = 0.60           # $M supuestos por ano supuesto
IN_FRAME = 0.12      # arco supuesto en cuadro supuesto
LEGIBLE = 0.70       # logo supuesto legible supuesto
ATTENTION = 0.55     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (250.0, 500.0, 750.0, 1000.0)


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
            "tunnel_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=500.0, fee=FEE,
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
