"""Patrocinio de ropa de entrenamiento (ola 42), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, patrocinador,
audiencia ni fee real. Distinto del frontal de camiseta
(ola 41, CPM implicito supuesto del activo de partido
supuesto) y del parche (ola 22): la ropa de entrenamiento
supuesta vive en contenido supuesto entre semana, sin
transmision supuesta de partido, y parte de su audiencia
supuesta ya vio al patrocinador frontal supuesto. Por
eso el inventario supuesto honesto es incremental:
impresiones supuestas x (1 - solape supuesto) x
atencion supuesta.

Titular con supuestos por defecto (fee supuesto $1,8 M
supuestos/ano supuesto, impresiones supuestas 150 M
supuestas, solape supuesto 20 % supuesto con el frontal
supuesto, atencion supuesta 50 % supuesta, CPM de
referencia supuesto $25 supuesto): el CPM implicito
supuesto crudo es $12,00 supuesto, parece barato, pero por impresion supuesta incremental atenta es
$30,00 supuesto, sobre la referencia supuesta. A la
referencia supuesta el inventario supuesto vale $1,5 M
supuestos: sobran $0,3 M supuestos de fee supuesto.
Para justificarlo hacen falta 180 M de impresiones
supuestas crudas, 20 % supuesto mas que las supuestas.
Con 300 M de impresiones supuestas el CPM supuesto
incremental atento cae a $15,00 supuesto. Declarado:
solape supuesto y atencion supuesta lineales, sin valor
supuesto de asociacion fuera de impresiones supuestas.
Educacion, no valoracion de ningun activo real.
"""

FEE = 1.8            # $M supuestos por ano supuesto
ATTENTION = 0.50     # atencion supuesta
OVERLAP = 0.20       # solape supuesto con el frontal
BENCHMARK_CPM = 25.0  # CPM supuesto de referencia
LADDER_IMPRESSIONS = (75.0, 150.0, 225.0, 300.0)  # M supuestas


def implied_cpm(fee, impressions_millions,
                attention=ATTENTION, overlap=OVERLAP):
    if fee <= 0 or impressions_millions <= 0 \
            or not 0.0 < attention <= 1.0 \
            or not 0.0 <= overlap < 1.0:
        raise ValueError("supuestos positivos")
    raw = fee * 1e6 / (impressions_millions * 1e6 / 1000.0)
    incremental = impressions_millions * (1.0 - overlap)
    attentive = incremental * attention
    return {"fee": fee,
            "impressions_millions": impressions_millions,
            "attention": attention, "overlap": overlap,
            "raw_cpm": raw,
            "incremental_millions": incremental,
            "attentive_millions": attentive,
            "incremental_attentive_cpm":
                fee * 1e6 / (attentive * 1e6 / 1000.0)}


def analyze(impressions_millions=150.0, fee=FEE,
            attention=ATTENTION, overlap=OVERLAP,
            benchmark_cpm=BENCHMARK_CPM):
    if impressions_millions <= 0 or fee <= 0 \
            or benchmark_cpm <= 0 \
            or not 0.0 < attention <= 1.0 \
            or not 0.0 <= overlap < 1.0:
        raise ValueError("supuestos positivos")
    chosen = implied_cpm(fee, impressions_millions,
                         attention, overlap)
    required_attentive = fee * 1e6 / (benchmark_cpm / 1000.0) / 1e6
    required_raw = required_attentive \
        / ((1.0 - overlap) * attention)
    return {"chosen": chosen,
            "benchmark_cpm": benchmark_cpm,
            "value_at_benchmark":
                chosen["attentive_millions"] * 1e6 / 1000.0
                * benchmark_cpm / 1e6,
            "required_attentive_millions": required_attentive,
            "required_raw_millions": required_raw,
            "shortfall_pct": required_raw
            / impressions_millions - 1.0,
            "ladder": [implied_cpm(fee, imp, attention,
                                   overlap)
                       for imp in LADDER_IMPRESSIONS]}
