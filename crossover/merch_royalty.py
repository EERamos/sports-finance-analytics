"""Regalías de merchandising y garantía mínima (ola 29).

ILUSTRATIVO ETIQUETADO: ninguna liga, equipo, marca,
licenciatario, precio ni regalía real (cifras de franquicias
sin fuente verificable, olas 3 y 7; el parche es la ola 22).
La liga supuesta licencia su marca: el licenciatario supuesto
vende Q unidades a precio supuesto $80 con costo supuesto
$35 y paga regalía supuesta del 10 % del precio ($8/unidad)
con garantía mínima supuesta de $2,0 M por temporada:
regalía = max(garantía, Q*$8). El punto donde la garantía
deja de mandar es 250.000 unidades supuestas. Con Q supuesta
200.000 la garantía manda: se pagan $2,0 M, tasa efectiva
12,5 % (no 10 %) y el beneficio del licenciatario supuesto
es $7,0 M; con 100.000 unidades la tasa efectiva salta a
25 %. La garantía traslada el riesgo de demanda al
licenciatario y convierte una regalía variable en costo
fijo: por debajo del equilibrio, vender una unidad más no
paga regalía extra. Declarado fuera: anticipo reembolsable
contra regalías, auditoría de ventas, devoluciones,
exclusividad por categoría. Educación, no valoración.
"""
PRICE = 80.0
COST = 35.0
ROYALTY_RATE = 0.10
MINIMUM_GUARANTEE = 2_000_000.0
LADDER_UNITS = (100_000, 200_000, 250_000, 400_000, 600_000)


def royalty(units, price=PRICE, rate=ROYALTY_RATE,
            minimum=MINIMUM_GUARANTEE):
    if units < 0 or price <= 0 or not 0.0 <= rate < 1.0 \
            or minimum < 0:
        raise ValueError("supuestos fuera de rango")
    return max(minimum, units * price * rate)


def breakeven_units(price=PRICE, rate=ROYALTY_RATE,
                    minimum=MINIMUM_GUARANTEE):
    """Unidades donde la regalía variable alcanza la garantía."""
    if price <= 0 or rate <= 0 or minimum < 0:
        raise ValueError("precio/tasa positivos")
    return minimum / (price * rate)


def analyze(units=200_000, price=PRICE, cost=COST,
            rate=ROYALTY_RATE, minimum=MINIMUM_GUARANTEE):
    if cost < 0:
        raise ValueError("costo no negativo")
    paid = royalty(units, price, rate, minimum)
    sales = units * price
    ladder = []
    for q in LADDER_UNITS:
        r = royalty(q, price, rate, minimum)
        ladder.append({"units": q, "royalty": r,
                       "effective_rate": r / (q * price),
                       "licensee_profit": q * (price - cost) - r})
    return {"units": units, "price": price, "cost": cost,
            "rate": rate, "minimum": minimum,
            "royalty_per_unit": price * rate,
            "royalty": paid, "sales": sales,
            "effective_rate": paid / sales if sales else None,
            "guarantee_binds": units * price * rate < minimum,
            "breakeven_units": breakeven_units(price, rate, minimum),
            "licensee_profit": units * (price - cost) - paid,
            "ladder": ladder}
