"""Patrocinio del guante (ola 48), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun guante, liga,
patrocinador, audiencia ni fee real. Distinto del balon
(ola 47, centro supuesto de la accion supuesta) y del
calentamiento (ola 46, tune-in supuesto): el guante
supuesto aparece supuesto en el borde supuesto del
cuadro supuesto y solo se lee supuesto en planos
supuestos cortos supuestos de la mano supuesta. La
visibilidad supuesta honesta multiplica impresiones
supuestas por guante supuesto en cuadro supuesto y por
logo supuesto legible supuesto, no por la audiencia
supuesta completa.

Titular con supuestos por defecto (fee supuesto $0,30 M
supuestos/ano supuesto, impresiones supuestas 150 M
supuestas, guante supuesto en cuadro supuesto 20 %
supuesto, logo supuesto legible supuesto 50 %
supuesto de ese tiempo supuesto, atencion supuesta
50 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 10 %
supuesto; CPM supuesto crudo $2,00 supuesto pero CPM
supuesto atento del guante supuesto $40,00 supuesto. A
la referencia supuesta el inventario supuesto vale
$0,19 M supuestos y harian falta 240 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
80 % supuesto: sin leer supuesto el logo supuesto
cuatro de cada cinco veces supuestas en cuadro
supuesto, el activo supuesto no se paga a la referencia
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes.
Educacion, no valoracion real.
"""

FEE = 0.30           # $M supuestos por ano supuesto
IN_FRAME = 0.20      # guante supuesto en cuadro supuesto
LEGIBLE = 0.50       # logo supuesto legible supuesto
ATTENTION = 0.50     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (75.0, 150.0, 240.0, 300.0)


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
            "glove_attentive_cpm":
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
