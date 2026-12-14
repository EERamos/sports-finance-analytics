"""Patrocinio del partido benefico / charity match (ola 63).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
benefico supuesto, club, patrocinador, audiencia ni fee
real. Distinto de la fundacion supuesta (ola 62, causa
supuesta todo el ano supuesto) y de la academia
supuesta (ola 61, cantera supuesta): el partido supuesto
benefico supuesto concentra supuesto la causa supuesta
en un solo evento supuesto, camisetas supuestas
especiales supuestas, vallas supuestas del evento
supuesto y contenido supuesto de la jornada supuesta, con en-cuadro supuesto y legibilidad supuesta mayores
supuestos que la fundacion supuesta, pero una sola
ventana supuesta de impresiones supuestas. La
visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto; la recaudacion supuesta no se cuenta
supuesta en el CPM supuesto.

Titular con supuestos por defecto (fee supuesto
$0,22 M supuestos, impresiones supuestas 60 M
supuestas, en cuadro supuesto 38 % supuesto, logo
supuesto legible supuesto 62 % supuesto, atencion
supuesta 72 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 23,6 %
supuesto; CPM supuesto crudo $3,67 supuesto y CPM
supuesto atento del partido supuesto benefico supuesto
$21,62 supuesto, bajo supuesta la referencia
supuesta $25 supuesto, al reves de la fundacion
supuesta (ola 62). A la referencia supuesta el
inventario supuesto vale $0,25 M supuestos y
bastarian 51,9 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 53,6 %
supuesto, bajo supuesta la supuesta 62 % supuesta: el
evento supuesto concentrado supuesto paga supuesto el
fee supuesto con margen supuesto. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto de recaudacion
supuesta, donaciones supuestas ni causa supuesta.
Educacion, no valoracion real.
"""

FEE = 0.22           # $M supuestos por evento supuesto
IN_FRAME = 0.38      # partido supuesto en cuadro supuesto
LEGIBLE = 0.62       # logo supuesto legible supuesto
ATTENTION = 0.72     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (30.0, 45.0, 60.0, 75.0, 90.0)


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
            "charity_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=60.0, fee=FEE,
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
