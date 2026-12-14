"""Patrocinio del partido despedida / farewell match
(ola 67).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
despedida supuesta, figura supuesta, club, patrocinador,
audiencia ni fee real. Distinto del partido supuesto
reencuentro supuesto (ola 66, una generacion supuesta
campeona supuesta) y del partido supuesto homenaje
supuesto (ola 64, tributo supuesto sin retiro supuesto):
el partido supuesto despedida supuesta es el ultimo
supuesto de una figura supuesta que se retira supuesta, atencion supuesta mayor supuesta que el reencuentro
supuesto y fee supuesto mayor supuesto, pero el valor
supuesto emocional supuesto de la despedida supuesta no
se cuenta supuesto en el CPM supuesto. La visibilidad
supuesta honesta multiplica impresiones supuestas por
en-cuadro supuesto y por logo supuesto legible
supuesto.

Titular con supuestos por defecto (fee supuesto
$0,19 M supuestos, impresiones supuestas 55 M
supuestas, en cuadro supuesto 38 % supuesto, logo
supuesto legible supuesto 64 % supuesto, atencion
supuesta 76 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 24,3 %
supuesto; CPM supuesto crudo $3,45 supuesto y CPM
supuesto atento de despedida supuesta $18,69 supuesto,
bajo supuesta la referencia supuesta $25 supuesto. A la
referencia supuesta el inventario supuesto vale $0,25 M
supuestos y bastarian 41,1 M de impresiones supuestas.
La legibilidad supuesta de equilibrio es 47,8 %
supuesto, bajo supuesta la supuesta 64 % supuesta.
Declarado: en cuadro supuesto, legibilidad supuesta y
atencion supuesta independientes, sin valor supuesto
emocional supuesto ni de recaudacion supuesta.
Educacion, no valoracion real.
"""
FEE = 0.19           # $M supuestos por despedida supuesta
IN_FRAME = 0.38      # despedida supuesta en cuadro supuesto
LEGIBLE = 0.64       # logo supuesto legible supuesto
ATTENTION = 0.76     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (32.0, 44.0, 55.0, 68.0, 85.0)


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
            "farewell_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=55.0, fee=FEE,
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
