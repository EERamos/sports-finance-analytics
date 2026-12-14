"""Patrocinio: garantía de audiencia y make-good (ola 32).

ILUSTRATIVO ETIQUETADO: ninguna marca, propiedad, liga ni
contrato real; ninguna cifra real se afirma. Supuestos
declarados: fee supuesto $10 M, audiencia garantizada
supuesta 200 M de impresiones (CPM supuesto $50), y tres
estados supuestos de audiencia real (140 M con
probabilidad supuesta 30 %, 200 M con 50 %, 260 M con
20 %). La cláusula make-good supuesta devuelve al
patrocinador la fracción del fee que faltó de audiencia:
rebate = fee * max(0, 1 - audiencia/garantía), o en
especie las impresiones faltantes, cuyo costo de
oportunidad supuesto para la propiedad es 40 % del rate
card supuesto (inventario que quizá no se vendía).
Distinto de la ola 10 (patrocinio como opción) y de la
ola 29 (garantía mínima de regalías): aquí quien garantiza
es la propiedad, no el licenciatario.

Titular: el rebate esperado supuesto es $0,90 M (solo el
estado bajo supuesto paga: 30 % x $3,0 M supuestos), el fee
retenido esperado supuesto $9,10 M; compensar en especie
cuesta en esperanza $0,36 M supuestos, menos de la mitad
que el rebate en efectivo supuesto, porque el inventario
supuesto no vendido vale menos que su precio de lista
supuesto. En el estado bajo supuesto faltan 60 M de
impresiones supuestas y el CPM efectivo supuesto sin
cláusula sería $71,43 contra $50 garantizado supuesto.
Límites declarados: estados y probabilidades supuestos,
sin medición de audiencia ni fraude de impresiones, sin
valor de marca sobre el CPM supuesto. Educación.
"""

FEE = 10.0            # $M supuestos
GUARANTEE = 200.0     # M de impresiones supuestas
OPPORTUNITY = 0.40    # costo supuesto en especie / rate card
STATES = ((0.30, 140.0), (0.50, 200.0), (0.20, 260.0))
LADDER_PCT = (50, 70, 90, 100, 130)


def rebate(audience, fee=FEE, guarantee=GUARANTEE):
    """Rebate supuesto en $M por audiencia bajo la garantía."""
    if audience < 0 or fee <= 0 or guarantee <= 0:
        raise ValueError("supuestos fuera de rango")
    return fee * max(0.0, 1.0 - audience / guarantee)


def shortfall_impressions(audience, guarantee=GUARANTEE):
    if audience < 0 or guarantee <= 0:
        raise ValueError("supuestos fuera de rango")
    return max(0.0, guarantee - audience)


def in_kind_cost(audience):
    """Costo supuesto ($M) de compensar con inventario."""
    cpm = FEE / GUARANTEE  # $M por M de impresiones supuestas
    return shortfall_impressions(audience) * cpm * OPPORTUNITY


def analyze(pct=70):
    """pct: audiencia supuesta como % de la garantía supuesta."""
    if not 0 <= pct <= 200:
        raise ValueError("supuestos fuera de rango")
    audience = GUARANTEE * pct / 100.0
    exp_rebate = sum(p * rebate(a) for p, a in STATES)
    exp_kind = sum(p * in_kind_cost(a) for p, a in STATES)
    return {
        "pct": pct, "audience": audience, "fee": FEE,
        "guarantee": GUARANTEE, "cpm": FEE / GUARANTEE * 1000,
        "rebate": rebate(audience),
        "shortfall": shortfall_impressions(audience),
        "in_kind_cost": in_kind_cost(audience),
        "effective_cpm_no_clause": (
            FEE / audience * 1000 if audience else float("inf")),
        "expected_rebate": exp_rebate,
        "expected_in_kind": exp_kind,
        "expected_fee_retained": FEE - exp_rebate,
        "ladder": [{"pct": x,
                    "rebate": rebate(GUARANTEE * x / 100.0),
                    "shortfall": shortfall_impressions(
                        GUARANTEE * x / 100.0)}
                   for x in LADDER_PCT],
    }
