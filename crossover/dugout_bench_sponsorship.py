"""Patrocinio del banquillo / dugout (ola 56).

ILUSTRATIVO ETIQUETADO: ningun banquillo supuesto,
dugout supuesto, patrocinador, audiencia ni fee real.
Distinto del tunel supuesto (ola 55, toma supuesta breve
supuesta) y del baile supuesto (ola 54): el banquillo
supuesto sale supuesto mucho supuesto en cuadro supuesto, cada cambio supuesto, cada reaccion supuesta del
entrenador supuesto, pero el logo supuesto del respaldo
supuesto se tapa supuesto con cuerpos supuestos, queda
supuesto de lado supuesto y la atencion supuesta es
supuesta baja supuesta porque el espectador supuesto
mira supuestos las caras supuestas, no el respaldo
supuesto. La visibilidad supuesta honesta multiplica
impresiones supuestas por banquillo supuesto en cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto $0,85 M
supuestos/ano supuesto, impresiones supuestas 600 M
supuestas, banquillo supuesto en cuadro supuesto 18 %
supuesto, logo supuesto legible supuesto 55 % supuesto
de ese tiempo supuesto, atencion supuesta 40 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 9,9 % supuesto; CPM
supuesto crudo $1,42 supuesto pero CPM supuesto atento
del banquillo supuesto $35,77 supuesto, sobre supuesto
la referencia supuesta a pesar del en-cuadro supuesto
alto supuesto, porque legibilidad supuesta y atencion
supuesta recortan supuestas. A la referencia supuesta el
inventario supuesto vale $0,59 M supuestos y harian
falta 858,6 M de impresiones supuestas. La legibilidad
supuesta de equilibrio es 78,7 % supuesto, lejos
supuesta de la supuesta asumida supuesta. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de contenido
supuesto social supuesto ni de entrevistas supuestas.
Educacion, no valoracion real.
"""

FEE = 0.85           # $M supuestos por ano supuesto
IN_FRAME = 0.18      # banquillo supuesto en cuadro supuesto
LEGIBLE = 0.55       # logo supuesto legible supuesto
ATTENTION = 0.40     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (300.0, 600.0, 900.0, 1200.0)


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
            "dugout_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=600.0, fee=FEE,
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
