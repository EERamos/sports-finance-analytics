"""Patrocinio del equipo de baile / porras (ola 54).

ILUSTRATIVO ETIQUETADO: ningun equipo supuesto de baile
supuesto o porras supuestas, patrocinador, audiencia ni
fee real. Distinto de la mascota (ola 53, un disfraz
supuesto gigante supuesto) y del kit arbitral (ola 52):
el grupo supuesto sale supuesto en rutinas supuestas de
pausa supuesta y presentacion supuesta, mas supuesto
en cuadro supuesto que la mascota supuesta, con logo
supuesto en uniforme supuesto menos supuesto legible
supuesto por el movimiento supuesto, pero mirado
supuesto con atencion supuesta alta supuesta porque la
rutina supuesta es el espectaculo supuesto de la pausa
supuesta. La visibilidad supuesta honesta multiplica
impresiones supuestas por grupo supuesto en cuadro
supuesto y por logo supuesto legible supuesto; que
sean muchos supuestos uniformes supuestos no multiplica
supuesta la impresion supuesta.

Titular con supuestos por defecto (fee supuesto $0,30 M
supuestos/ano supuesto, impresiones supuestas 400 M
supuestas, grupo supuesto en cuadro supuesto 20 %
supuesto, logo supuesto legible supuesto 45 % supuesto
de ese tiempo supuesto, atencion supuesta 65 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 9,0 % supuesto; CPM
supuesto crudo $0,75 supuesto pero CPM supuesto atento
del baile supuesto $12,82 supuesto, muy supuesto bajo
supuesto la referencia supuesta. A la referencia
supuesta el inventario supuesto vale $0,59 M supuestos
y bastarian 205,1 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 23,1 % supuesto.
Declarado: en cuadro supuesto, legibilidad supuesta y
atencion supuesta independientes, sin valor supuesto de
contenido supuesto social supuesto ni de apariciones
supuestas fuera del estadio supuesto. Educacion, no
valoracion real.
"""

FEE = 0.30           # $M supuestos por ano supuesto
IN_FRAME = 0.20      # grupo supuesto en cuadro supuesto
LEGIBLE = 0.45       # logo supuesto legible supuesto
ATTENTION = 0.65     # atencion supuesta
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
            "dance_attentive_cpm":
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
