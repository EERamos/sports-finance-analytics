"""Elasticidad precio de la renovación de abonos (ola 34).

ILUSTRATIVO ETIQUETADO: ningún equipo, estadio, abono ni
precio real; la elasticidad es supuesta del lector, no
estimada (estimarla exige datos de renovación con
licencia). Distinto de la ola 24 (precio dinámico por
segmento y PV a 5 años): aquí una sola población y la
pregunta es el UMBRAL, ¿cuánta elasticidad aguanta una
subida antes de que el ingreso caiga? Modelo declarado
de elasticidad constante supuesta ε: renovación
r(p)=r0·(p/p0)^(−ε), con abono supuesto $1.000,
renovación base supuesta 85 % y subida supuesta +10 %.

Titular con ε supuesta 0,60: la renovación supuesta cae
85,0 % -> 80,3 % y el ingreso por abonado inicial
supuesto sube $850 -> $883 supuestos (+3,9 % supuesto).
El umbral es exacto: el ingreso va como p^(1−ε), así
que con ε supuesta =1 la subida no cambia el ingreso
(renovación supuesta 77,3 %, el piso de equilibrio
85/1,10) y con ε supuesta >1 la subida destruye
ingreso (ε supuesta 1,40: $818 supuestos, −3,7 %
supuesto). Con ε<1 el modelo no tiene óptimo interior
(el ingreso crece sin techo): eso declara dónde se
rompe la elasticidad constante, no un precio óptimo.
Límites: sin segmentos, sin rendimiento del equipo, sin
reventa ni valor de por vida del abonado (ola 24), ε
supuesta constante a todo precio. Educación.
"""

BASE_PRICE = 1000.0
BASE_RENEWAL = 0.85
PRICE_CHANGE = 0.10
LADDER_EPS = (0.2, 0.6, 1.0, 1.4, 1.8)


def renewal_rate(elasticity, price_change=PRICE_CHANGE):
    if elasticity < 0 or price_change <= -1.0:
        raise ValueError("ε supuesta >= 0 y subida > -100 %")
    return min(1.0, BASE_RENEWAL
               * (1.0 + price_change) ** (-elasticity))


def revenue_per_holder(elasticity,
                       price_change=PRICE_CHANGE):
    price = BASE_PRICE * (1.0 + price_change)
    return price * renewal_rate(elasticity, price_change)


def analyze(elasticity=0.6, price_change=PRICE_CHANGE):
    if elasticity < 0 or price_change <= -1.0:
        raise ValueError("ε supuesta >= 0 y subida > -100 %")
    base_revenue = BASE_PRICE * BASE_RENEWAL
    revenue = revenue_per_holder(elasticity, price_change)
    return {
        "elasticity": elasticity,
        "price_change": price_change,
        "base_price": BASE_PRICE,
        "price": BASE_PRICE * (1.0 + price_change),
        "base_renewal": BASE_RENEWAL,
        "renewal": renewal_rate(elasticity, price_change),
        "base_revenue": base_revenue,
        "revenue": revenue,
        "revenue_change_pct": revenue / base_revenue - 1.0,
        "breakeven_elasticity": 1.0,
        "breakeven_renewal": BASE_RENEWAL
        / (1.0 + price_change),
        "ladder": [{"elasticity": e,
                    "renewal": renewal_rate(e, price_change),
                    "revenue": revenue_per_holder(
                        e, price_change)}
                   for e in LADDER_EPS],
    }
