"""Patrocinio del partido de leyendas / legends match (ola 65).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto de
leyendas supuestas, club, jugador supuesto retirado
supuesto, patrocinador, audiencia ni fee real. Distinto
del partido supuesto homenaje supuesto (ola 64, una sola
figura supuesta homenajeada supuesta) y del partido
supuesto benefico supuesto (ola 63, causa supuesta): el
partido supuesto de leyendas supuestas vende supuesto
un plantel supuesto completo supuesto de nostalgia
supuesta, camiseta supuesta retro supuesta de varias
generaciones supuestas y contenido supuesto de reencuentro
supuesto, con mas impresiones supuestas que el homenaje
supuesto y atencion supuesta algo menor supuesta. La
visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto; el valor supuesto sentimental supuesto
no se cuenta supuesto en el CPM supuesto.

Titular con supuestos por defecto (fee supuesto
$0,21 M supuestos, impresiones supuestas 62 M
supuestas, en cuadro supuesto 38 % supuesto, logo
supuesto legible supuesto 62 % supuesto, atencion
supuesta 74 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 23,6 %
supuesto; CPM supuesto crudo $3,39 supuesto y CPM
supuesto atento de leyendas supuestas $19,43 supuesto,
bajo supuesta la referencia supuesta $25 supuesto, al
reves del partido supuesto homenaje supuesto (ola 64).
A la referencia supuesta el inventario supuesto vale
$0,27 M supuestos y bastarian 48,2 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
48,2 % supuesto, bajo supuesta la supuesta 62 %
supuesta: el plantel supuesto completo supuesto paga
supuesto el fee supuesto solo con impresiones
supuestas. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto sentimental supuesto ni de recaudacion
supuesta. Educacion, no valoracion real.
"""
FEE = 0.21           # $M supuestos por leyendas supuestas
IN_FRAME = 0.38      # leyendas supuestas en cuadro supuesto
LEGIBLE = 0.62       # logo supuesto legible supuesto
ATTENTION = 0.74     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (35.0, 45.0, 62.0, 75.0, 90.0)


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
            "legends_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=62.0, fee=FEE,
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
