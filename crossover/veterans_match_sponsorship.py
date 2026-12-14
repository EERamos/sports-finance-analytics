"""Patrocinio del partido de veteranos / veterans match
(ola 71).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto de
veteranos supuestos, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto de exalumnos supuestos (ola 70,
egresados supuestos de una institucion supuesta), del
centenario supuesto (ola 69), del aniversario supuesto
(ola 68), del reencuentro supuesto (ola 66, una
generacion supuesta campeona supuesta) y del de
leyendas supuestas (ola 65, plantel supuesto retirado
supuesto de elite supuesta): el partido supuesto de
veteranos supuestos junta supuesta a exjugadores
supuestos de varias epocas supuestas en formato
supuesto de exhibicion supuesta, audiencia supuesta
mas chica supuesta y atencion supuesta menor supuesta
que el de exalumnos supuestos, y el valor supuesto
nostalgico supuesto no se cuenta supuesto en el CPM
supuesto. La visibilidad supuesta honesta multiplica
impresiones supuestas por en-cuadro supuesto y por
logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,11 M supuestos, impresiones supuestas 29 M
supuestas, en cuadro supuesto 31 % supuesto, logo
supuesto legible supuesto 55 % supuesto, atencion
supuesta 62 % supuesta, CPM de referencia supuesto
$25 supuesto): visibilidad supuesta efectiva 17,1 %
supuesto; CPM supuesto crudo $3,79 supuesto y CPM
supuesto atento de veteranos supuesto $35,88
supuesto, sobre supuesta la referencia supuesta $25
supuesto. A la referencia supuesta el inventario
supuesto vale $0,08 M supuestos y bastarian 41,6 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 78,9 % supuesto, sobre supuesta la
supuesta 55 % supuesta. Declarado: en cuadro
supuesto, legibilidad supuesta y atencion supuesta
independientes, sin valor supuesto nostalgico
supuesto ni de recaudacion supuesta. Educacion, no
valoracion real.
"""
FEE = 0.11           # $M supuestos por partido veteranos supuesto
IN_FRAME = 0.31      # veteranos supuesto en cuadro supuesto
LEGIBLE = 0.55       # logo supuesto legible supuesto
ATTENTION = 0.62     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (16.0, 22.0, 29.0, 38.0, 48.0)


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
            "veterans_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=29.0, fee=FEE,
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
