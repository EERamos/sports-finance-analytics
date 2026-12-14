"""Precio dinámico de renovación de abonos (ola 24).

ILUSTRATIVO ETIQUETADO: ningún equipo, estadio, abono ni
precio real; segmentos y elasticidades son supuestos del
lector, no estimaciones (estimarlos exige datos de
renovación con licencia). Enlaza el precio dinámico de
boletos sueltos (ola 11) y el piso de reventa (ola 20),
pero el activo aquí es distinto: un abonado que renueva
vale varios años, así que subir el precio cobra hoy y
puede costar la base mañana. Modelo declarado: dos
segmentos supuestos, leales (60 %, renovación base 92 %,
sensibilidad 3,0) y en riesgo (40 %, base 70 %,
sensibilidad 5,0), con renovación logística en el log del
multiplicador de precio sobre un abono supuesto de $1.000,
y valor presente a 5 años descontado al 5 % supuesto si la
probabilidad de renovar se repite cada año.

Titular con supuestos por defecto: una subida uniforme del
10 % sube el ingreso del año 1 por abonado inicial ($832
-> $852) pero baja el PV a 5 años ($2.886 -> $2.772),
porque el segmento en riesgo renueva solo 59,2 %. El precio
dinámico por segmento, leales +12 %, en riesgo -5 %, renueva 83,5 % en total, ingresa $884 el año 1 y vale
$3.030 en PV: discriminar precio por elasticidad gana a la
subida uniforme en las tres métricas. Límites declarados:
identificar el segmento sin equivocarse, la reacción a
pagar distinto que tu vecino (equidad/reputación), reventa
entre segmentos y que el rendimiento del equipo mueve la
disposición a pagar de todos a la vez no están en el modelo.
Educación, no consejo de precios.
"""
import math

SEGMENTS = (
    {"name": "leales", "share": 0.60, "base_renewal": 0.92,
     "sensitivity": 3.0},
    {"name": "en riesgo", "share": 0.40, "base_renewal": 0.70,
     "sensitivity": 5.0},
)
BASE_PRICE = 1000.0
DISCOUNT = 0.05
YEARS = 5


def renewal_prob(segment, multiplier, performance=0.0):
    if multiplier <= 0:
        raise ValueError("multiplicador positivo")
    base = segment["base_renewal"]
    logit = math.log(base / (1.0 - base)) \
        - segment["sensitivity"] * math.log(multiplier) \
        + performance
    return 1.0 / (1.0 + math.exp(-logit))


def pv_per_holder(price, renewal, discount=DISCOUNT,
                  years=YEARS):
    """PV de `years` renovaciones anuales a prob. constante."""
    q = renewal / (1.0 + discount)
    return price * renewal * sum(q ** t for t in range(years))


def _scenario(multipliers, performance=0.0):
    rows = []
    for seg, mult in zip(SEGMENTS, multipliers):
        r = renewal_prob(seg, mult, performance)
        price = BASE_PRICE * mult
        rows.append({
            "name": seg["name"], "share": seg["share"],
            "multiplier": mult, "price": price,
            "renewal": r,
            "revenue_per_holder": seg["share"] * price * r,
            "pv_per_holder": seg["share"]
            * pv_per_holder(price, r),
        })
    return {
        "multipliers": list(multipliers),
        "rows": rows,
        "renewal": sum(s["share"] * row["renewal"]
                       for s, row in zip(SEGMENTS, rows)),
        "revenue_per_holder": sum(r["revenue_per_holder"]
                                  for r in rows),
        "pv_per_holder": sum(r["pv_per_holder"] for r in rows),
    }


def analyze(loyal_change=0.12, risk_change=-0.05,
            uniform_change=0.10, performance=0.0):
    if loyal_change <= -1.0 or risk_change <= -1.0 \
            or uniform_change <= -1.0:
        raise ValueError("cambios de precio > -100 %")
    base = _scenario((1.0, 1.0), performance)
    uniform = _scenario((1.0 + uniform_change,) * 2,
                        performance)
    dynamic = _scenario((1.0 + loyal_change,
                         1.0 + risk_change), performance)
    return {
        "loyal_change": loyal_change,
        "risk_change": risk_change,
        "uniform_change": uniform_change,
        "performance": performance,
        "base_price": BASE_PRICE,
        "base": base, "uniform": uniform, "dynamic": dynamic,
        "dynamic_pv_gain": dynamic["pv_per_holder"]
        - uniform["pv_per_holder"],
        "dynamic_revenue_gain": dynamic["revenue_per_holder"]
        - uniform["revenue_per_holder"],
        "uniform_pv_vs_base": uniform["pv_per_holder"]
        - base["pv_per_holder"],
    }
