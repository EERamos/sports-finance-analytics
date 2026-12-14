"""Patrocinio del partido centenario / centenary
match (ola 69).

ILUSTRATIVO ETIQUETADO: ningun partido supuesto
centenario supuesto, club supuesto, fecha supuesta,
patrocinador, audiencia ni fee real. Distinto del
partido supuesto aniversario supuesto (ola 68, anos
supuestos de un club supuesto o un titulo supuesto) y
del partido supuesto despedida supuesta (ola 67): el
partido supuesto centenario supuesto celebra supuestos
cien anos supuestos, atencion supuesta y fee supuesto
mayores supuestos que el aniversario supuesto, y el
valor supuesto historico supuesto del centenario
supuesto no se cuenta supuesto en el CPM supuesto. La
visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,21 M supuestos, impresiones supuestas 62 M
supuestas, en cuadro supuesto 40 % supuesto, logo
supuesto legible supuesto 66 % supuesto, atencion
supuesta 78 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 26,4 %
supuesto; CPM supuesto crudo $3,39 supuesto y CPM
supuesto atento de centenario supuesto $16,45
supuesto, bajo supuesta la referencia supuesta $25
supuesto. A la referencia supuesta el inventario
supuesto vale $0,32 M supuestos y bastarian 40,8 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 43,4 % supuesto, bajo supuesta la
supuesta 66 % supuesta.
Declarado: en cuadro supuesto, legibilidad supuesta y
atencion supuesta independientes, sin valor supuesto
historico supuesto ni de recaudacion supuesta.
Educacion, no valoracion real.
"""
FEE = 0.21           # $M supuestos por centenario supuesto
IN_FRAME = 0.40      # centenario supuesto en cuadro supuesto
LEGIBLE = 0.66       # logo supuesto legible supuesto
ATTENTION = 0.78     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (38.0, 50.0, 62.0, 78.0, 96.0)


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
            "centenary_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=62.0, fee=FEE,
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
