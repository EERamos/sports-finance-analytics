"""Patrocinio del partido de playoff / playoff match
(ola 77).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto de
playoff supuesto, club supuesto, ronda supuesta, fecha
supuesta, patrocinador, audiencia ni fee real. Distinto
de la final supuesta de copa supuesta (ola 76, el
partido supuesto unico supuesto de trofeo supuesto) y
del partido supuesto derbi supuesto (ola 75): el
partido supuesto de playoff supuesto es eliminatoria
supuesta sin trofeo supuesto, y el valor supuesto de
avanzar supuesto de ronda supuesta NO se cuenta
supuesto en el CPM supuesto, declarado. La visibilidad
supuesta honesta multiplica impresiones supuestas por
en-cuadro supuesto y por logo supuesto legible
supuesto.

Titular con supuestos por defecto (fee supuesto
$0,32 M supuestos, impresiones supuestas 52 M
supuestas, en cuadro supuesto 44 % supuesto, logo
supuesto legible supuesto 71 % supuesto, atencion
supuesta 78 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 31,2 %
supuesto; CPM supuesto crudo $6,15 supuesto y CPM
supuesto atento de partido supuesto de playoff
supuesto $25,25 supuesto, apenas sobre supuesta la
referencia supuesta $25 supuesto. A la referencia
supuesta el inventario supuesto vale $0,32 M supuestos
y bastarian 52,5 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 71,7 % supuesto,
apenas sobre supuesta la supuesta 71 % supuesta: la
cuenta supuesta no cierra supuesto por un pelo
supuesto. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto de avance supuesto ni de taquilla supuesta.
Educacion, no valoracion real.
"""
FEE = 0.32
IN_FRAME = 0.44
LEGIBLE = 0.71
ATTENTION = 0.78
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (26.0, 39.0, 52.0, 65.0, 78.0)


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
            "playoff_match_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=52.0, fee=FEE,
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
