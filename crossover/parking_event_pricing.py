"""Precio del estacionamiento de evento (ola 36), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún estadio, lote, precio ni
demanda real. Distinto del precio dinámico de boletos
(ola 11, llenar el estadio) y de concesiones (olas 28/35):
el estacionamiento tiene una externalidad supuesta, cada
auto que entra congestiona las calles supuestas y cada
auto rechazado da vueltas buscando lugar supuesto, asi
que llenar el lote supuesto, maximizar beneficio supuesto
y el precio social supuesto son tres precios distintos.
Demanda lineal supuesta Q = 3.200 - 60p autos supuestos,
capacidad supuesta 1.800 lugares, costo marginal supuesto
$2/auto y externalidad supuesta $8/auto que entra.

Titular con supuestos por defecto: llenar justo el lote
supuesto cuesta $23,33 supuesto (1.800 autos supuestos,
beneficio supuesto $38.400); el precio de beneficio
supuesto es $27,67 supuesto (1.540 autos, ocupación
supuesta 85,6 %, beneficio supuesto $39.527); internalizar
la externalidad supuesta sube a $31,67 supuesto (1.300
autos, ocupación supuesta 72,2 %): el lote medio vacio
puede ser el precio correcto si la calle supuesta importa.
Cobrar $15 supuesto llena igual pero rechaza 500 autos
supuestos que dan vueltas y regala $15.000 supuestos de
ingreso contra el precio de llenado supuesto. Declarado
fuera: transporte publico sustituto, precios por zona/
distancia, abonos, trafico real medido, equidad.
Educación, no consejo de precios.
"""

A = 3200.0        # intercepto supuesto de demanda (autos)
B = 60.0          # pendiente supuesta (autos por $)
CAPACITY = 1800.0
COST = 2.0
EXTERNALITY = 8.0
LADDER_EXTERNALITY = (0.0, 4.0, 8.0, 16.0)


def demand(price):
    if price < 0.0:
        raise ValueError("precio supuesto >= 0")
    return max(0.0, A - B * price)


def _at(price, capacity=CAPACITY, cost=COST,
        externality=EXTERNALITY):
    q_demand = demand(price)
    sold = min(capacity, q_demand)
    return {"price": price, "demand": q_demand, "sold": sold,
            "occupancy": sold / capacity,
            "revenue": price * sold,
            "profit": (price - cost) * sold,
            "turned_away": max(0.0, q_demand - capacity),
            "externality_cost": externality * sold,
            "social_surplus": (price - cost - externality) * sold}


def fill_price(capacity=CAPACITY):
    """Precio supuesto que justo llena la capacidad supuesta."""
    if capacity <= 0.0 or capacity >= A:
        raise ValueError("capacidad supuesta en (0, demanda a $0)")
    return (A - capacity) / B


def monopoly_price(marginal=COST):
    """Precio supuesto con costo marginal (lineal: mitad)."""
    if marginal < 0.0:
        raise ValueError("costo supuesto >= 0")
    return (A / B + marginal) / 2.0


def analyze(externality=EXTERNALITY, capacity=CAPACITY):
    if externality < 0.0 or capacity <= 0.0 or capacity >= A:
        raise ValueError("externalidad supuesta >= 0, capacidad valida")
    fill = _at(fill_price(capacity), capacity,
               externality=externality)
    profit = _at(monopoly_price(COST), capacity,
                 externality=externality)
    social = _at(monopoly_price(COST + externality), capacity,
                 externality=externality)
    cheap = _at(15.0, capacity, externality=externality)
    ladder = []
    for ext in LADDER_EXTERNALITY:
        row = _at(monopoly_price(COST + ext), capacity,
                  externality=ext)
        ladder.append({"externality": ext, "price": row["price"],
                       "sold": row["sold"],
                       "occupancy": row["occupancy"]})
    return {"capacity": capacity, "cost": COST,
            "externality": externality,
            "fill": fill, "profit_max": profit, "social": social,
            "cheap": cheap,
            "revenue_forgone_cheap": fill["revenue"]
            - cheap["revenue"],
            "ladder": ladder}
