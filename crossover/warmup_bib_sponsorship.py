"""Patrocinio del peto de calentamiento / warmup bib
(ola 57).

ILUSTRATIVO ETIQUETADO: ningun peto supuesto, equipo,
patrocinador, audiencia ni fee real. Distinto de la ropa
supuesta de calentamiento supuesta (ola 46, tune-in
supuesto antes del inicio supuesto) y del banquillo
supuesto (ola 56): el peto supuesto (bib supuesto de
entrenamiento supuesto) solo existe supuesto en el
calentamiento supuesto y en el banquillo supuesto de
suplentes supuestos, se ve supuesto de frente supuesto
cuando el jugador supuesto calienta supuesto de cara
supuesta a la camara supuesta, pero el logo supuesto
compite supuesto con el dorsal supuesto y la audiencia
supuesta aun llega supuesta. La visibilidad supuesta
honesta multiplica impresiones supuestas por peto
supuesto en cuadro supuesto y por logo supuesto legible
supuesto.

Titular con supuestos por defecto (fee supuesto $0,18 M
supuestos/ano supuesto, impresiones supuestas 120 M
supuestas, peto supuesto en cuadro supuesto 22 %
supuesto, logo supuesto legible supuesto 48 % supuesto
de ese tiempo supuesto, atencion supuesta 45 %
supuesta, CPM de referencia supuesto $25 supuesto):
visibilidad supuesta efectiva 10,6 % supuesto; CPM
supuesto crudo $1,50 supuesto pero CPM supuesto atento
del peto supuesto $31,57 supuesto, sobre supuesto la
referencia supuesta, porque legibilidad supuesta y
atencion supuesta recortan supuestas. A la referencia
supuesta el inventario supuesto vale $0,14 M supuestos
y harian falta 151,5 M de impresiones supuestas. La
legibilidad supuesta de equilibrio es 60,6 % supuesto.
Declarado: en cuadro supuesto, legibilidad supuesta y
atencion supuesta independientes, sin valor supuesto de
fotos supuestas de entrenamiento supuesto ni de redes
supuestas sociales supuestas. Educacion, no valoracion
real.
"""

FEE = 0.18           # $M supuestos por ano supuesto
IN_FRAME = 0.22      # peto supuesto en cuadro supuesto
LEGIBLE = 0.48       # logo supuesto legible supuesto
ATTENTION = 0.45     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (60.0, 120.0, 180.0, 240.0)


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
            "bib_attentive_cpm":
                fee * 1000.0 / attentive}


def analyze(impressions_millions=120.0, fee=FEE,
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
