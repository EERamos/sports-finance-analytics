"""Patrocinio del partido homenaje / testimonial (ola 64).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto homenaje
supuesto, club, jugador supuesto homenajeado supuesto,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto benefico supuesto (ola 63, causa
supuesta) y de la fundacion supuesta (ola 62): el
homenaje supuesto vende supuesto nostalgia supuesta y
una sola noche supuesta, camiseta supuesta retro
supuesta, vallas supuestas del evento supuesto y
contenido supuesto de la despedida supuesta, con
atencion supuesta mayor supuesta que el benefico
supuesto pero menos impresiones supuestas. La
visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto; el valor supuesto sentimental
supuesto no se cuenta supuesto en el CPM supuesto.

Titular con supuestos por defecto (fee supuesto
$0,18 M supuestos, impresiones supuestas 45 M
supuestas, en cuadro supuesto 34 % supuesto, logo
supuesto legible supuesto 58 % supuesto, atencion
supuesta 76 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 19,7 %
supuesto; CPM supuesto crudo $4,00 supuesto y CPM
supuesto atento del homenaje supuesto $26,69 supuesto,
sobre supuesta la referencia supuesta $25 supuesto, al reves del partido supuesto benefico supuesto
(ola 63). A la referencia supuesta el inventario
supuesto vale $0,17 M supuestos y bastarian 48,0 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 61,9 % supuesto, sobre supuesta la
supuesta 58 % supuesta: la nostalgia supuesta no paga
supuesta el fee supuesto solo con impresiones
supuestas. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto sentimental supuesto ni de recaudacion
supuesta. Educacion, no valoracion real.
"""
FEE = 0.18           # $M supuestos por homenaje supuesto
IN_FRAME = 0.34      # homenaje supuesto en cuadro supuesto
LEGIBLE = 0.58       # logo supuesto legible supuesto
ATTENTION = 0.76     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (25.0, 35.0, 45.0, 55.0, 65.0)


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
            "testimonial_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=45.0, fee=FEE,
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
