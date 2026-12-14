"""Seguro y cobertura para equipos (ola 6), metodología + modelo ilustrativo.

La pregunta: un equipo pierde L de ingresos si no clasifica (playoffs,
descenso, no vender entradas). ¿Cuánto vale cubrir ese riesgo y cuánto
riesgo queda tras cubrirlo? MODELO ILUSTRATIVO con supuestos del lector:
ningún equipo, liga, prima ni contrato real.

Dos estados: con prob. q ocurre la pérdida L. Una cobertura paga H si el
disparador se activa; el disparador acierta con prob. a cuando hay pérdida
y se activa con prob. b cuando no la hay (riesgo de base / basis risk:
a=1, b=0 es cobertura perfecta; a=b es un disparador inútil). La prima es
(1+lambda) * pago esperado. Calculamos media y sigma del ingreso neto sin
y con cobertura, y el H que minimiza la varianza:
    H* = Cov(pérdida, pago unitario) / Var(pago unitario)
Con disparador perfecto H* = L y la sigma cae a cero; con riesgo de base
queda sigma residual aunque pagues la prima, esa es la lección.
Educación únicamente; no es consejo de seguros ni financiero.
"""
import math


def _moments(outcomes):
    mean = sum(p * x for p, x in outcomes)
    var = sum(p * (x - mean) ** 2 for p, x in outcomes)
    return mean, math.sqrt(var)


def analyze(q, loss, hedge, hit_rate, false_alarm, loading, base_revenue=0.0):
    """q=P(pérdida), loss=L, hedge=H (pago si dispara), hit_rate=a,
    false_alarm=b, loading=lambda. Unidades monetarias del lector."""
    p_trigger = q * hit_rate + (1 - q) * false_alarm
    premium = (1 + loading) * p_trigger * hedge
    unhedged = [(q, base_revenue - loss), (1 - q, base_revenue)]
    hedged = [
        (q * hit_rate, base_revenue - loss + hedge - premium),
        (q * (1 - hit_rate), base_revenue - loss - premium),
        ((1 - q) * false_alarm, base_revenue + hedge - premium),
        ((1 - q) * (1 - false_alarm), base_revenue - premium),
    ]
    mean_un, sd_un = _moments(unhedged)
    mean_he, sd_he = _moments(hedged)
    # H* que minimiza Var(neto): Cov(L*1{pérdida}, 1{dispara}) / Var(1{dispara})
    cov = loss * (q * hit_rate - q * p_trigger)
    var_trig = p_trigger * (1 - p_trigger)
    h_star = cov / var_trig if var_trig > 0 else 0.0
    return {
        "p_trigger": p_trigger, "premium": premium,
        "fair_premium": p_trigger * hedge,
        "mean_unhedged": mean_un, "sd_unhedged": sd_un,
        "mean_hedged": mean_he, "sd_hedged": sd_he,
        "expected_cost": mean_un - mean_he,  # = lambda * pago esperado
        "sd_reduction": 1 - sd_he / sd_un if sd_un else 0.0,
        "h_star": h_star,
    }
