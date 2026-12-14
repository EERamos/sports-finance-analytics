"""Patrocinio de ropa de calentamiento (ola 46), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, patrocinador,
audiencia ni fee real. Distinto de calcetines (ola 45,
oclusion supuesta) y ropa de entrenamiento (ola 42): la
ropa supuesta de calentamiento supuesto solo se ve
supuesta antes del inicio supuesto, cuando la audiencia
supuesta aun esta llegando supuesta. La visibilidad
supuesta honesta multiplica por la fraccion supuesta de
audiencia supuesta ya presente supuesta (tune-in
supuesto), no por la audiencia supuesta del partido
supuesto completo.

Titular con supuestos por defecto (fee supuesto $0,40 M
supuestos/ano supuesto, impresiones supuestas 80 M
supuestas del partido supuesto, tune-in supuesto 35 %
supuesto presente supuesto en el calentamiento
supuesto, visibilidad supuesta 60 % supuesta, atencion
supuesta 50 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 21 % supuesto;
CPM supuesto crudo $5,00 supuesto pero CPM supuesto
atento de calentamiento supuesto $47,62 supuesto, casi
el doble de la referencia supuesta. A la referencia
supuesta el inventario supuesto vale $0,21 M supuestos
y harian falta 152,4 M de impresiones supuestas. El
tune-in supuesto de equilibrio es 66,7 % supuesto:
sin dos tercios supuestos de la audiencia supuesta
presentes supuestos, el activo supuesto no se paga a la
referencia supuesta. Declarado: tune-in supuesto,
visibilidad supuesta y atencion supuesta independientes.
Educacion, no valoracion real.
"""

FEE = 0.40            # $M supuestos por ano supuesto
TUNE_IN = 0.35        # audiencia supuesta ya presente
VISIBILITY = 0.60     # logo supuesto visible supuesto
ATTENTION = 0.50      # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (40.0, 80.0, 120.0, 160.0)


def effective_visibility(tune_in=TUNE_IN,
                         visibility=VISIBILITY):
    if not 0.0 <= tune_in <= 1.0 \
            or not 0.0 <= visibility <= 1.0:
        raise ValueError("visibilidades supuestas fuera de rango")
    return tune_in * visibility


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
            "warmup_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=80.0, fee=FEE,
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
            "breakeven_tune_in": vis_be / VISIBILITY,
            "ladder": [implied_cpm(fee, imp, attention)
                       for imp in LADDER_IMPRESSIONS]}
