"""Patrocinio de calcetines/medias (ola 45), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, patrocinador,
audiencia ni fee real. Distinto de shorts (ola 44,
mezcla supuesta por estado supuesto de camara) y manga
(ola 43, union supuesta): el logo supuesto del calcetin
supuesto sufre oclusion supuesta, la zapatilla
supuesta, el short supuesto y el angulo supuesto lo
tapan la mayor parte del tiempo supuesto. La
visibilidad supuesta honesta es lo no ocluido supuesto
por lo legible supuesto cuando se ve.

Titular con supuestos por defecto (fee supuesto $0,25 M
supuestos/ano supuesto, impresiones supuestas 150 M
supuestas, oclusion supuesta 70 % supuesta, legibilidad
supuesta 40 % supuesta cuando no esta ocluido,
atencion supuesta 40 % supuesta, CPM de referencia
supuesto $25 supuesto): visibilidad supuesta efectiva
12 % supuesto; CPM supuesto crudo $1,67 supuesto pero
CPM supuesto atento ocluido $34,72 supuesto, sobre la
referencia supuesta. A la referencia supuesta el
inventario supuesto vale $0,18 M supuestos y harian
falta 208,3 M de impresiones supuestas crudas. La
occlusion supuesta de equilibrio es 58,3 % supuesta:
con mas oclusion supuesta que eso, el activo supuesto
no se paga a la referencia supuesta. Declarado:
occlusion supuesta y legibilidad supuesta
independientes. Educacion, no valoracion real.
"""

FEE = 0.25            # $M supuestos por ano supuesto
OCCLUSION = 0.70      # fraccion supuesta tapada
LEGIBILITY = 0.40     # legible supuesto si no tapado
ATTENTION = 0.40      # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (75.0, 150.0, 225.0, 300.0)


def effective_visibility(occlusion=OCCLUSION,
                         legibility=LEGIBILITY):
    if not 0.0 <= occlusion <= 1.0 \
            or not 0.0 <= legibility <= 1.0:
        raise ValueError("visibilidades supuestas fuera de rango")
    return (1.0 - occlusion) * legibility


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
            "occluded_attentive_cpm":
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
            "breakeven_occlusion":
                1.0 - vis_be / LEGIBILITY,
            "ladder": [implied_cpm(fee, imp, attention)
                       for imp in LADDER_IMPRESSIONS]}
