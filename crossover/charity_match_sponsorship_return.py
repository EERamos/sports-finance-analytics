"""Patrocinio del partido benefico de vuelta / charity
match return fixture (ola 83).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
benefico supuesto, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto de la
gala supuesta benefica supuesta (ola 73, el evento
supuesto social supuesto alrededor del partido
supuesto: cena supuesta, subasta supuesta y alfombra
supuesta) y del partido supuesto benefico supuesto de
la ola 63 (una sola jornada supuesta): aqui es la
vuelta supuesta, la segunda edicion supuesta del
partido supuesto benefico supuesto, con fee supuesto e
impresiones supuestas menores supuestos porque la
novedad supuesta ya se gasto supuesta. La recaudacion
supuesta y el valor supuesto de la causa supuesta NO se
cuentan supuestos en el CPM supuesto, declarado. La
visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,18 M supuestos, impresiones supuestas 48 M
supuestas, en cuadro supuesto 36 % supuesto, logo
supuesto legible supuesto 64 % supuesto, atencion
supuesta 70 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 23,0 %
supuesto; CPM supuesto crudo $3,75 supuesto y CPM
supuesto atento del partido supuesto benefico supuesto
de vuelta supuesta $23,25 supuesto, bajo supuesta la
referencia supuesta $25 supuesto: esta cuenta supuesta
si cierra supuesto, al reves que la gala supuesta. A la
referencia supuesta el inventario supuesto vale
$0,19 M supuestos y bastarian 44,6 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
59,5 % supuesto, bajo supuesta la supuesta 64 %
supuesta. Declarado: en cuadro supuesto, legibilidad
supuesta y atencion supuesta independientes, sin valor
supuesto de recaudacion supuesta, donaciones supuestas
ni causa supuesta. Educacion, no valoracion real.
"""
FEE = 0.18
IN_FRAME = 0.36
LEGIBLE = 0.64
ATTENTION = 0.70
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (24.0, 36.0, 48.0, 60.0, 72.0)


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
            "charity_match_return_attentive_cpm":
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
