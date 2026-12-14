"""Patrocinio frontal de camiseta: CPM implicito (ola 41), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, patrocinador,
audiencia ni fee real. Distinto del parche (ola 22), que
va hacia adelante (impresiones supuestas x CPM supuesto
= valor de medios supuesto): aqui se invierte el calculo
para el patrocinio frontal supuesto, dado el fee
supuesto, ¿que CPM supuesto estas pagando?, y se ajusta
por atencion supuesta: no toda impresion supuesta mira
el pecho supuesto.

Titular con supuestos por defecto (fee supuesto $8 M
supuestos/ano supuesto, impresiones supuestas 400 M
supuestas, atencion supuesta 65 % supuesta, CPM de
referencia supuesto $25 supuesto): el CPM implicito
supuesto crudo es $20,00 supuesto, pero el CPM supuesto
por impresion supuesta atenta es $30,77 supuesto, por
encima de la referencia supuesta. Para justificar el fee
supuesto a la referencia supuesta hacen falta 320 M de
impresiones supuestas atentas, o 492 M de impresiones
supuestas crudas a la atencion supuesta dada: un 23 %
supuesto mas que las supuestas. Con 800 M de impresiones
supuestas el CPM supuesto atento cae a $15,38 supuesto.
Declarado: atencion supuesta lineal y constante, sin
saturacion supuesta ni valor de asociacion supuesto
fuera de impresiones supuestas. Educacion, no
valoracion de ningun activo real.
"""

FEE = 8.0            # $M supuestos por ano supuesto
ATTENTION = 0.65     # atencion supuesta
BENCHMARK_CPM = 25.0  # CPM supuesto de referencia
LADDER_IMPRESSIONS = (200.0, 400.0, 600.0, 800.0)  # M supuestas


def implied_cpm(fee, impressions_millions,
                attention=ATTENTION):
    if fee <= 0 or impressions_millions <= 0 \
            or not 0.0 < attention <= 1.0:
        raise ValueError("supuestos positivos")
    raw = fee * 1e6 / (impressions_millions * 1e6 / 1000.0)
    return {"fee": fee,
            "impressions_millions": impressions_millions,
            "attention": attention,
            "raw_cpm": raw,
            "attentive_cpm": raw / attention,
            "attentive_impressions_millions":
                impressions_millions * attention}


def analyze(impressions_millions=400.0, fee=FEE,
            attention=ATTENTION,
            benchmark_cpm=BENCHMARK_CPM):
    if impressions_millions <= 0 or fee <= 0 \
            or benchmark_cpm <= 0 \
            or not 0.0 < attention <= 1.0:
        raise ValueError("supuestos positivos")
    chosen = implied_cpm(fee, impressions_millions, attention)
    required_attentive = fee * 1e6 / (benchmark_cpm / 1000.0) / 1e6
    return {"chosen": chosen,
            "benchmark_cpm": benchmark_cpm,
            "required_attentive_millions": required_attentive,
            "required_raw_millions":
                required_attentive / attention,
            "shortfall_pct": required_attentive / attention
            / impressions_millions - 1.0,
            "ladder": [implied_cpm(fee, imp, attention)
                       for imp in LADDER_IMPRESSIONS]}
