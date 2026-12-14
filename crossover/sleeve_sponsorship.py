"""Patrocinio de manga (sleeve) (ola 43), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, patrocinador,
audiencia ni fee real. Distinto del parche (ola 22,
visibilidad supuesta x multiplicador social supuesto) y
de la ropa de entrenamiento (ola 42, solape supuesto de
audiencia supuesta): las dos mangas supuestas comparten
geometria supuesta de camara supuesta, rara vez se ven
ambas supuestas a la vez. Sumar la visibilidad supuesta
de cada manga supuesta cuenta dos veces la union
supuesta: el denominador supuesto honesto es
visibilidad union supuesta = izquierda supuesta +
derecha supuesta - ambas supuestas, por atencion
supuesta.

Titular con supuestos por defecto (fee supuesto $0,9 M
supuestos/ano supuesto por ambas mangas supuestas,
impresiones supuestas 120 M supuestas, manga izquierda
supuesta visible 40 % supuesto, derecha supuesta 25 %
supuesto, ambas supuestas 10 % supuesto, atencion
supuesta 65 % supuesta, CPM de referencia supuesto $25
supuesto): CPM supuesto crudo $7,50 supuesto; union
supuesta 55 % supuesto (no 65 % supuesto sumando), CPM
supuesto union atento $20,98 supuesto, bajo la
referencia supuesta. A la referencia supuesta el
inventario supuesto vale $1,07 M supuestos y bastarian
100,7 M de impresiones supuestas crudas. Vender las
mangas supuestas por separado sumando visibilidades
supuestas sobrevalora el inventario supuesto 18,2 %
supuesto. Declarado: union supuesta lineal, sin valor
supuesto de asociacion. Educacion, no valoracion real.
"""

FEE = 0.9            # $M supuestos por ano supuesto
LEFT = 0.40          # visibilidad supuesta izquierda
RIGHT = 0.25         # visibilidad supuesta derecha
BOTH = 0.10          # ambas supuestas visibles
ATTENTION = 0.65     # atencion supuesta
BENCHMARK_CPM = 25.0
LADDER_IMPRESSIONS = (60.0, 120.0, 180.0, 240.0)


def union_visibility(left=LEFT, right=RIGHT, both=BOTH):
    if not 0.0 < left <= 1.0 or not 0.0 < right <= 1.0 \
            or not 0.0 <= both <= min(left, right):
        raise ValueError("visibilidades supuestas fuera de rango")
    return left + right - both


def implied_cpm(fee, impressions_millions,
                attention=ATTENTION):
    if fee <= 0 or impressions_millions <= 0 \
            or not 0.0 < attention <= 1.0:
        raise ValueError("supuestos positivos")
    union = union_visibility()
    attentive = impressions_millions * union * attention
    return {"fee": fee,
            "impressions_millions": impressions_millions,
            "union_visibility": union,
            "summed_visibility": LEFT + RIGHT,
            "attentive_millions": attentive,
            "raw_cpm": fee * 1000.0 / impressions_millions,
            "union_attentive_cpm":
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
        / (chosen["union_visibility"] * attention)
    return {"chosen": chosen,
            "benchmark_cpm": benchmark_cpm,
            "value_at_benchmark":
                chosen["attentive_millions"]
                * benchmark_cpm / 1000.0,
            "required_raw_millions": required_raw,
            "separate_overstatement":
                (LEFT + RIGHT)
                / chosen["union_visibility"] - 1.0,
            "ladder": [implied_cpm(fee, imp, attention)
                       for imp in LADDER_IMPRESSIONS]}
