"""Patrocinio de la mascota (ola 53), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna mascota, equipo,
patrocinador, audiencia ni fee real. Distinto del kit
arbitral (ola 52, equipo supuesto arbitral supuesto en
cada pausa supuesta) y del brazalete (ola 51, un jugador
supuesto): la mascota supuesta sale supuesto poco
supuesto en cuadro supuesto, entradas supuestas,
descanso supuesto, celebraciones supuestas infantiles
supuestas, pero cuando sale supuesto, el logo supuesto
del disfraz supuesto es grande supuesto, legible
supuesto y mirado supuesto con atencion supuesta alta
supuesta. La visibilidad supuesta honesta multiplica
impresiones supuestas por mascota supuesta en cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto $0,45 M
supuestos/ano supuesto, impresiones supuestas 500 M
supuestas, mascota supuesta en cuadro supuesto 12 %
supuesto, logo supuesto legible supuesto 60 % supuesto
de ese tiempo supuesto, atencion supuesta 55 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 7,2 % supuesto; CPM
supuesto crudo $0,90 supuesto pero CPM supuesto atento
de la mascota supuesta $22,73 supuesto, bajo la
referencia supuesta, al reves del kit arbitral. A la
referencia supuesta el inventario supuesto vale $0,50 M
supuestos y bastarian 454,5 M de impresiones supuestas.
La legibilidad supuesta de equilibrio es 54,5 %
supuesto. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto de apariciones supuestas fuera del estadio
supuesto. Educacion, no valoracion real.
"""

FEE = 0.45           # $M supuestos por ano supuesto
IN_FRAME = 0.12      # mascota supuesta en cuadro supuesto
LEGIBLE = 0.60       # logo supuesto legible supuesto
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
            "mascot_attentive_cpm":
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
