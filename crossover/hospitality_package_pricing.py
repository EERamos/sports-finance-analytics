"""Precio del paquete hospitality (ola 37), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún estadio, suite, precio,
demanda ni cliente real. Distinto de boletos dinámicos
(ola 11), concesiones (olas 28/35) y estacionamiento
(ola 36): aquí se vende un PAQUETE supuesto (suite +
catering + parking + merchandising supuestos) con
capacidad supuesta de suites, y la pregunta es el precio
del paquete contra la suma de sus partes supuestas y
contra la canibalización supuesta de ventas a la carta.
Supuestos: demanda supuesta Q = 120 - 0,008*P paquetes,
capacidad supuesta 50 suites, costo marginal supuesto
$3.000/paquete, costo fijo supuesto $80.000/partido,
suma de partes supuesta $10.500, fracción supuesta 50 %
de compradores que desplazan un margen a la carta
supuesto de $4.000.

Titular con supuestos por defecto: el precio supuesto
que maximiza beneficio es $9.000 supuesto (48 paquetes
supuestos, beneficio supuesto $208.000), un descuento
supuesto de 14,3 % contra la suma de partes supuesta;
vender al precio de la suma ($10.500 supuestos) deja
$190.000 supuestos. Llenar las 50 suites supuestas pide
$8.750 supuestos y casi empata ($207.500 supuestos):
con capacidad casi atando, llenar y optimizar casi
coinciden. La canibalización supuesta se come $96.000
supuestos del beneficio (48 x 50 % x $4.000 supuestos),
dejando un incremental supuesto de $112.000: el paquete
supuesto sigue pagando, pero la mitad de su titular es
venta que ya existía. Equilibrio supuesto: 13,3 paquetes
a $9.000 supuestos cubren el fijo supuesto. Declarado
fuera: segmentación corporativa, contratos multianuales,
valor de relaciones, demanda por rival. Educación, no
consejo de precios.
"""
A = 120.0
B = 0.008
CAPACITY = 50.0
MARGINAL_COST = 3000.0
FIXED_COST = 80000.0
SUM_OF_PARTS = 10500.0
CANNIBAL_SHARE = 0.50
A_LA_CARTE_MARGIN = 4000.0
LADDER_CAPACITY = (30.0, 40.0, 50.0, 60.0)


def _at(price, capacity):
    demand = max(0.0, A - B * price)
    sold = min(capacity, demand)
    return {"price": price, "demand": demand, "sold": sold,
            "occupancy": sold / capacity,
            "revenue": price * sold,
            "profit": (price - MARGINAL_COST) * sold
            - FIXED_COST}


def _optimal(capacity):
    monopoly = (A / B + MARGINAL_COST) / 2.0
    fill = (A - capacity) / B
    price = max(monopoly, fill)
    return _at(price, capacity)


def analyze(capacity=CAPACITY):
    if capacity <= 0.0 or capacity >= A:
        raise ValueError("capacidad supuesta valida")
    optimal = _optimal(capacity)
    fill = _at((A - capacity) / B, capacity)
    parts = _at(SUM_OF_PARTS, capacity)
    cannibalized = (optimal["sold"] * CANNIBAL_SHARE
                    * A_LA_CARTE_MARGIN)
    ladder = []
    for cap in LADDER_CAPACITY:
        row = _optimal(cap)
        ladder.append({"capacity": cap, "price": row["price"],
                       "sold": row["sold"],
                       "profit": row["profit"]})
    return {"capacity": capacity,
            "marginal_cost": MARGINAL_COST,
            "fixed_cost": FIXED_COST,
            "sum_of_parts": SUM_OF_PARTS,
            "optimal": optimal, "fill": fill, "parts": parts,
            "bundle_discount": 1.0 - optimal["price"]
            / SUM_OF_PARTS,
            "cannibalized": cannibalized,
            "incremental_profit": optimal["profit"]
            - cannibalized,
            "breakeven_packages": FIXED_COST
            / (optimal["price"] - MARGINAL_COST),
            "ladder": ladder}
