"""Precio dinámico de boletos (ola 11): simulador ILUSTRATIVO.

Ningún equipo, estadio ni precio real: la elasticidad es un supuesto
del lector, no una estimación (estimarla exige datos de ventas con
licencia y variación de precio exógena; sin eso no hay cifra).

Modelo declarado: demanda isoelástica D(p) = D0 * m * (p/p0)^(-eps),
eps>1, capacidad fija C e inventario perecedero (el asiento vacío al
pitazo vale cero, como el asiento de avión). Ventas = min(C, D(p)).
Con costo marginal c, el precio de monopolio sin capacidad es
c*eps/(eps-1); si a ese precio la demanda supera C, el óptimo es el
precio que justo llena el estadio (clearing):
    p_clear = p0 * (D0*m/C)^(1/eps).
Cobrar menos que p_clear con demanda de sobra regala ingreso sin
vender un asiento más; cobrar más deja asientos vacíos que ya no se
pueden vender. El precio dinámico es la misma fórmula con lo que
queda: p = p0 * (demanda_restante_a_p0 / asientos_restantes)^(1/eps), sube cuando el inventario escasea, baja cuando el reloj aprieta.
Límites: una sola categoría de asiento, sin reventa, sin valor de
ambiente/ambiente televisivo, sin equidad ni regulación; eps<=1
rompe el modelo (ingreso creciente en p sin límite) y se rechaza.
Educación, no consejo de precios.
"""


def analyze(capacity=20000.0, base_demand=26000.0, ref_price=50.0,
            elasticity=1.4, price=50.0, multiplier=1.0,
            marginal_cost=5.0):
    if capacity <= 0 or base_demand <= 0 or ref_price <= 0 or price <= 0:
        raise ValueError("capacidad, demanda y precios positivos")
    if elasticity <= 1:
        raise ValueError("elasticidad > 1 (si no, el modelo no acota)")
    if multiplier <= 0 or marginal_cost < 0:
        raise ValueError("multiplicador positivo, costo >= 0")
    demand = base_demand * multiplier * (price / ref_price) ** (-elasticity)
    sales = min(capacity, demand)
    clearing = ref_price * (base_demand * multiplier
                            / capacity) ** (1.0 / elasticity)
    monopoly = marginal_cost * elasticity / (elasticity - 1.0)
    # Óptimo: clearing si la capacidad ata al precio de monopolio.
    demand_at_monopoly = (base_demand * multiplier
                          * (monopoly / ref_price) ** (-elasticity)
                          if monopoly > 0 else float("inf"))
    optimal = clearing if demand_at_monopoly >= capacity else monopoly
    opt_sales = min(capacity, base_demand * multiplier
                    * (optimal / ref_price) ** (-elasticity))
    return {
        "demand_at_price": demand,
        "sales": sales,
        "turned_away": max(demand - capacity, 0.0),
        "unsold": capacity - sales,
        "occupancy": sales / capacity,
        "revenue": price * sales,
        "profit": (price - marginal_cost) * sales,
        "clearing_price": clearing,
        "clearing_revenue": clearing * capacity,
        "optimal_price": optimal,
        "optimal_revenue": optimal * opt_sales,
        "capacity_binds": demand_at_monopoly >= capacity,
    }


def dynamic_price(remaining_demand_at_ref, remaining_seats,
                  ref_price=50.0, elasticity=1.4):
    """Precio que justo vacía el inventario restante (misma fórmula)."""
    if remaining_seats <= 0 or remaining_demand_at_ref <= 0:
        raise ValueError("inventario y demanda restantes positivos")
    if elasticity <= 1:
        raise ValueError("elasticidad > 1")
    return ref_price * (remaining_demand_at_ref
                        / remaining_seats) ** (1.0 / elasticity)
