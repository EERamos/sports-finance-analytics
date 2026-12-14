"""Patrocinio del partido reencuentro / reunion match
(ola 66).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
reencuentro supuesto, club, generacion supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto de leyendas supuestas (ola 65, plantel
supuesto completo supuesto de nostalgia supuesta) y del
partido supuesto homenaje supuesto (ola 64, una sola
figura supuesta): el partido supuesto reencuentro
supuesto junta supuesta a una sola generacion supuesta
campeona supuesta, menos impresiones supuestas que
leyendas supuestas, atencion supuesta algo menor
supuesta y fee supuesto menor supuesto. La visibilidad
supuesta honesta multiplica impresiones supuestas por
en-cuadro supuesto y por logo supuesto legible
supuesto; el valor supuesto sentimental supuesto del
reencuentro supuesto no se cuenta supuesto en el CPM
supuesto.

Titular con supuestos por defecto (fee supuesto
$0,16 M supuestos, impresiones supuestas 48 M
supuestas, en cuadro supuesto 36 % supuesto, logo
supuesto legible supuesto 60 % supuesto, atencion
supuesta 72 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 21,6 %
supuesto; CPM supuesto crudo $3,33 supuesto y CPM
supuesto atento de reencuentro supuesto $21,43
supuesto, bajo supuesta la referencia supuesta $25
supuesto. A la referencia supuesta el inventario
supuesto vale $0,19 M supuestos y bastarian 41,2 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 51,4 % supuesto, bajo supuesta la
supuesta 60 % supuesta. Declarado: en cuadro supuesto,
legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto sentimental
supuesto ni de recaudacion supuesta. Educacion, no
valoracion real.
"""
FEE = 0.16           # $M supuestos por reencuentro supuesto
IN_FRAME = 0.36      # reencuentro supuesto en cuadro supuesto
LEGIBLE = 0.60       # logo supuesto legible supuesto
ATTENTION = 0.72     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (28.0, 38.0, 48.0, 60.0, 75.0)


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
            "reunion_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=48.0, fee=FEE,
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
