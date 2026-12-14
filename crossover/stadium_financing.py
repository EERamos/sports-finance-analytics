"""Financiamiento público de un estadio (ola 23), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna ciudad, equipo, estadio ni
monto real (las cifras de franquicias/medios siguen sin
fuente verificable con licencia, olas 3 y 7). La pregunta es
de VPN público: la ciudad pone un aporte supuesto hoy y
recibe un flujo supuesto de beneficios netos incrementales, impuestos, renta, actividad que no habría ocurrido sin el
estadio, que crece g, descontado a r, con hazard anual
supuesto de que el equipo se vaya o el flujo se corte, como
la anualidad de naming rights (ola 21). Lo que el modelo NO
hace: estimar el beneficio incremental, que es donde vive
toda la pelea (sustitución de gasto local, fugas, costo de
oportunidad del suelo y del presupuesto). Aquí el beneficio
es un supuesto del lector y el producto es el umbral: cuánto
beneficio anual haría falta para que el VPN sea cero.

Titular con supuestos por defecto (aporte público $300 M,
beneficio neto $15 M/año creciendo 2 %, r=5 %, 30 años,
hazard 0,5 %, todo supuesto): el PV de beneficios ronda
$287 M y el VPN queda ligeramente negativo; el beneficio de
equilibrio es ~$15,7 M/año. Con r=3 % el mismo flujo vale
mucho más y el VPN se vuelve positivo; con r=7 %, negativo
con holgura: el signo lo eligen la tasa y el supuesto de
incrementalidad, no el estadio. Educación, no evaluación
de ningún proyecto real.
"""
from .naming_rights import expected_pv


def analyze(public=300.0, benefit=15.0, growth=0.02,
            discount=0.05, years=30, hazard=0.005,
            private=200.0):
    if public < 0 or benefit < 0 or private < 0 \
            or years < 1 or int(years) != years:
        raise ValueError("montos no negativos, años enteros")
    if not 0.0 <= hazard < 1.0 or discount <= -1.0 \
            or growth <= -1.0:
        raise ValueError("tasas fuera de rango")
    pv_benefit = expected_pv(benefit, growth, discount, years,
                             hazard)
    unit_pv = expected_pv(1.0, growth, discount, years, hazard)
    nominal = sum(benefit * (1.0 + growth) ** t
                  for t in range(years))
    ladder = []
    for r in (0.03, 0.05, 0.07):
        pv_r = expected_pv(benefit, growth, r, years, hazard)
        ladder.append({"discount": r, "pv_benefit": pv_r,
                       "npv": pv_r - public})
    return {
        "public": public, "benefit": benefit, "growth": growth,
        "discount": discount, "years": years, "hazard": hazard,
        "private": private,
        "public_share": public / (public + private)
        if public + private else 0.0,
        "pv_benefit": pv_benefit,
        "npv": pv_benefit - public,
        "nominal_benefit": nominal,
        "pv_per_public_dollar": pv_benefit / public
        if public else 0.0,
        "breakeven_benefit": public / unit_pv if unit_pv else 0.0,
        "breakeven_public": pv_benefit,
        "ladder": ladder,
    }
