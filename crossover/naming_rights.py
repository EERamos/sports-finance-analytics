"""Naming rights como anualidad (ola 21), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún estadio, patrocinador ni monto
real (las cifras de franquicias/medios siguen sin fuente
verificable con licencia, olas 3 y 7). Misma matemática que
los derechos de medios (ola 7): un fee anual A que crece g
durante T años, descontado a r, pago al inicio de cada año.
La diferencia es la concentración: los derechos de medios los
pagan varios y renuevan por ciclos; el naming rights es UN
solo patrocinador a plazo larguísimo, así que el modelo añade
el riesgo de contraparte como hazard anual supuesto h: el pago
del año t sobrevive con probabilidad (1-h)^t y el PV esperado
descuenta también eso. Con h=0 se recupera la anualidad de la
ola 7 exacta.

Titular con supuestos por defecto (A=$10 M, g=3 %, r=8 %,
T=20 años, h=1 % supuestos): el nominal suma $268,7 M pero el
PV esperado es $118,6 M, menos de la mitad, y el hazard solo
se lleva $9,4 M del PV sin riesgo. El plazo largo es la otra
cara: a 10 años el PV por año es mayor y el precio se
renegocia antes; a 30, el fee de hoy manda sobre un mercado
que ya no existe. Límites: sin opción de salida ni cláusula de
reputación, hazard constante supuesto, impuestos fuera.
Educación, no valoración de ningún activo real.
"""
from .media_rights import present_value


def expected_pv(first_year=10.0, growth=0.03, discount=0.08,
                years=20, hazard=0.01):
    """PV esperado con supervivencia (1-h)^t por pago."""
    return sum(first_year * (1.0 + growth) ** t
               * (1.0 - hazard) ** t / (1.0 + discount) ** t
               for t in range(years))


def analyze(first_year=10.0, growth=0.03, discount=0.08,
            years=20, hazard=0.01):
    if first_year <= 0 or years < 1 or int(years) != years:
        raise ValueError("fee positivo y años enteros")
    if not 0.0 <= hazard < 1.0 or discount <= -1.0 \
            or growth <= -1.0:
        raise ValueError("tasas fuera de rango")
    pv = expected_pv(first_year, growth, discount, years, hazard)
    pv_no_hazard = present_value(first_year, growth, discount,
                                 years)
    nominal = sum(first_year * (1.0 + growth) ** t
                  for t in range(years))
    ladder = []
    for t_years in (5, 10, 20, 30):
        pv_t = expected_pv(first_year, growth, discount, t_years,
                           hazard)
        ladder.append({"years": t_years, "pv": pv_t,
                       "pv_per_year": pv_t / t_years,
                       "nominal": sum(
                           first_year * (1.0 + growth) ** t
                           for t in range(t_years))})
    return {
        "first_year": first_year, "growth": growth,
        "discount": discount, "years": years, "hazard": hazard,
        "pv": pv, "pv_no_hazard": pv_no_hazard,
        "hazard_cost": pv_no_hazard - pv,
        "nominal_total": nominal,
        "pv_share_nominal": pv / nominal if nominal else 0.0,
        "flat_equivalent": pv / present_value(1.0, 0.0, discount,
                                              years),
        "last_year_fee": first_year * (1.0 + growth) ** (years - 1),
        "ladder": ladder,
    }
