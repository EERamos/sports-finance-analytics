"""Patrocinio de la academia / academy sponsorship (ola 61).

ILUSTRATIVO ETIQUETADO: ninguna academia supuesta,
club, patrocinador, audiencia ni fee real. Distinto de
la compensacion supuesta de formacion supuesta (ola 36,
lo que se paga supuesto por formar supuesto) y del tour
supuesto del estadio supuesto (ola 60, ruta supuesta
guiada supuesta): la academia supuesta se patrocina
supuesta en camisetas supuestas juveniles supuestas,
vallas supuestas de campos supuestos de entrenamiento
supuesto y contenido supuesto de cantera supuesta, alcance supuesto de familias supuestas y comunidad
supuesta, legibilidad supuesta media supuesta, fee
supuesto chico supuesto. La visibilidad supuesta
honesta multiplica impresiones supuestas por en-cuadro
supuesto y por logo supuesto legible supuesto.

Titular con supuestos por defecto (fee supuesto
$0,05 M supuestos/ano supuesto, impresiones supuestas
18 M supuestas, en cuadro supuesto 38 % supuesto, logo
supuesto legible supuesto 58 % supuesto de ese tiempo
supuesto, atencion supuesta 60 % supuesta, CPM de
referencia supuesto $25 supuesto): visibilidad
supuesta efectiva 22,0 % supuesto; CPM supuesto crudo
$2,78 supuesto y CPM supuesto atento de la academia
supuesta $21,01 supuesto, bajo supuesta la referencia
supuesta $25 supuesto, al reves del tour supuesto
(ola 60). A la referencia supuesta el inventario
supuesto vale $0,06 M supuestos y bastarian 15,1 M de
impresiones supuestas. La legibilidad supuesta de
equilibrio es 48,7 % supuesto, bajo supuesta la
supuesta 58 % supuesta: el fee supuesto chico supuesto
compra supuesta la holgura supuesta. Declarado: en
cuadro supuesto, legibilidad supuesta y atencion
supuesta independientes, sin valor supuesto de
reclutamiento supuesto, cantera supuesta ni buena
voluntad supuesta comunitaria supuesta. Educacion, no
valoracion real.
"""

FEE = 0.05           # $M supuestos por ano supuesto
IN_FRAME = 0.38      # academia supuesta en cuadro supuesto
LEGIBLE = 0.58       # logo supuesto legible supuesto
ATTENTION = 0.60     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (10.0, 18.0, 26.0, 36.0)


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
            "academy_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=18.0, fee=FEE,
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
