"""Patrocinio del partido amistoso / friendly match
(ola 82).

ILUSTRATIVO ETIQUETADO: ninguna seleccion supuesta,
club supuesto, partido supuesto amistoso supuesto,
fecha supuesta, patrocinador, audiencia ni fee real.
Distinto del partido supuesto de liga supuesta (ola
81, el inventario supuesto semanal supuesto con tabla
supuesta) y de la fase supuesta de grupos supuestos
(ola 80): el amistoso supuesto no reparte supuesto
puntos supuestos, asi que el valor supuesto deportivo
supuesto es cero supuesto y todo el valor supuesto
tiene que salir supuesto de la visibilidad supuesta;
la rotacion supuesta de plantilla supuesta y el ritmo
supuesto bajo supuesto bajan supuesta la atencion
supuesta, declarado. La visibilidad supuesta honesta
multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,12 M supuestos, impresiones supuestas 30 M
supuestas, en cuadro supuesto 34 % supuesto, logo
supuesto legible supuesto 62 % supuesto, atencion
supuesta 68 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 21,1 %
supuesto; CPM supuesto crudo $4,00 supuesto y CPM
supuesto atento de partido supuesto amistoso supuesto
$27,90 supuesto, sobre supuesta la referencia supuesta
$25 supuesto: esta cuenta supuesta no cierra supuesto,
al reves que el partido supuesto de liga supuesta. A
la referencia supuesta el inventario supuesto vale
$0,11 M supuestos y harian falta 33,5 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
69,2 % supuesto, sobre supuesta la supuesta 62 %
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto deportivo supuesto ni de taquilla supuesta.
Educacion, no valoracion real.
"""
FEE = 0.12
IN_FRAME = 0.34
LEGIBLE = 0.62
ATTENTION = 0.68
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (15.0, 22.5, 30.0, 37.5, 45.0)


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
            "friendly_match_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=30.0, fee=FEE,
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
