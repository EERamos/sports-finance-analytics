"""Patrocinio del tour del estadio / stadium tour (ola 60).

ILUSTRATIVO ETIQUETADO: ningun tour supuesto, estadio,
equipo, patrocinador, audiencia ni fee real. Distinto
de la zona supuesta mixta supuesta (ola 59, barreras
supuestas ante camaras supuestas): el tour supuesto se
patrocina supuesto en la ruta supuesta guiada supuesta, senaletica supuesta de cerca supuesta, parada
supuesta larga supuesta, logo supuesto muy legible
supuesto, pero el alcance supuesto es el de quien
visita supuesto y quien comparte supuesto el recorte
supuesto, mucho menor supuesto que una transmision
supuesta. La visibilidad supuesta honesta multiplica
impresiones supuestas por ruta supuesta en cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto $0,08 M
supuestos/ano supuesto, impresiones supuestas 15 M
supuestas, ruta supuesta en cuadro supuesto 35 %
supuesto, logo supuesto legible supuesto 74 % supuesto
de ese tiempo supuesto, atencion supuesta 68 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 25,9 % supuesto; CPM
supuesto crudo $5,33 supuesto y CPM supuesto atento del
tour supuesto $30,28 supuesto, sobre supuesta la
referencia supuesta $25 supuesto. A la referencia
supuesta el inventario supuesto vale $0,07 M supuestos
y harian falta 18,2 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 89,6 % supuesto,
muy sobre supuesta la supuesta 74 % supuesta: ni la
cercania supuesta salva supuesto el alcance supuesto
chico supuesto. Declarado: en cuadro supuesto,
legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto de venta supuesta
de entradas supuestas del tour supuesto ni de
hospitalidad supuesta. Educacion, no valoracion real.
"""

FEE = 0.08           # $M supuestos por ano supuesto
IN_FRAME = 0.35      # ruta supuesta en cuadro supuesto
LEGIBLE = 0.74       # logo supuesto legible supuesto
ATTENTION = 0.68     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (8.0, 15.0, 22.0, 32.0)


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
            "stadium_tour_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=15.0, fee=FEE,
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
