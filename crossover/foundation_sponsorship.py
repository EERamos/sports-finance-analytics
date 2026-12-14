"""Patrocinio de la fundacion / foundation sponsorship (ola 62).

ILUSTRATIVO ETIQUETADO: ninguna fundacion supuesta,
club, patrocinador, audiencia ni fee real. Distinto de
la academia supuesta (ola 61, cantera supuesta) y del
tour supuesto del estadio supuesto (ola 60, ruta
supuesta guiada supuesta): la fundacion supuesta se
patrocina supuesta en camisetas supuestas solidarias
supuestas, vallas supuestas de actos supuestos
beneficos supuestos y contenido supuesto comunitario
supuesto, atencion supuesta alta supuesta por la causa
supuesta, legibilidad supuesta media supuesta, fee
supuesto mayor supuesto que la academia supuesta. La
visibilidad supuesta honesta multiplica impresiones
supuestas por en-cuadro supuesto y por logo supuesto
legible supuesto; la buena voluntad supuesta no se
cuenta supuesta en el CPM supuesto.

Titular con supuestos por defecto (fee supuesto
$0,15 M supuestos/ano supuesto, impresiones supuestas
45 M supuestas, en cuadro supuesto 30 % supuesto, logo
supuesto legible supuesto 55 % supuesto, atencion
supuesta 68 % supuesta, CPM de referencia supuesto $25
supuesto): visibilidad supuesta efectiva 16,5 %
supuesto; CPM supuesto crudo $3,33 supuesto y CPM
supuesto atento de la fundacion supuesta $29,71
supuesto, sobre supuesta la referencia supuesta $25
supuesto, al reves de la academia supuesta (ola 61).
A la referencia supuesta el inventario supuesto vale
$0,13 M supuestos y bastarian 53,5 M de impresiones
supuestas. La legibilidad supuesta de equilibrio es
65,4 % supuesto, sobre supuesta la supuesta 55 %
supuesta: la atencion supuesta alta supuesta no paga
supuesta el fee supuesto sin legibilidad supuesta.
Declarado: en cuadro supuesto, legibilidad supuesta y
atencion supuesta independientes, sin valor supuesto de
buena voluntad supuesta, donaciones supuestas ni causa
supuesta. Educacion, no valoracion real.
"""

FEE = 0.15           # $M supuestos por ano supuesto
IN_FRAME = 0.30      # fundacion supuesta en cuadro supuesto
LEGIBLE = 0.55       # logo supuesto legible supuesto
ATTENTION = 0.68     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (25.0, 35.0, 45.0, 55.0, 65.0)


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
            "foundation_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=45.0, fee=FEE,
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
