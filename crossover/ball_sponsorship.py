"""Patrocinio del balon de partido (ola 47), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun balon, liga, patrocinador,
audiencia ni fee real. Distinto de la ropa de
calentamiento (ola 46, tune-in supuesto) y los
calcetines (ola 45, oclusion supuesta): el balon
supuesto esta supuesto en el centro supuesto de la
accion supuesta, pero su logo supuesto es chico
supuesto, gira supuesto y solo se lee supuesto en
primeros planos supuestos. La visibilidad supuesta
honesta multiplica impresiones supuestas por balon
supuesto en cuadro supuesto y por logo supuesto
legible supuesto, no por la audiencia supuesta completa.

Titular con supuestos por defecto (fee supuesto $0,45 M
supuestos/ano supuesto, impresiones supuestas 200 M
supuestas, balon supuesto en cuadro supuesto 30 %
supuesto, logo supuesto legible supuesto 40 % supuesto
de ese tiempo supuesto, atencion supuesta 50 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 12 % supuesto; CPM
supuesto crudo $2,25 supuesto pero CPM supuesto atento
del balon supuesto $37,50 supuesto. A la referencia
supuesta el inventario supuesto vale $0,30 M supuestos
y harian falta 300 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 60 % supuesto:
sin leer supuesto el logo supuesto tres de cada cinco
veces supuestas en cuadro supuesto, el activo supuesto
no se paga a la referencia supuesta. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes. Educacion, no valoracion real.
"""

FEE = 0.45           # $M supuestos por ano supuesto
IN_FRAME = 0.30      # balon supuesto en cuadro supuesto
LEGIBLE = 0.40       # logo supuesto legible supuesto
ATTENTION = 0.50     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (100.0, 200.0, 300.0, 400.0)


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
            "ball_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=200.0, fee=FEE,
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
