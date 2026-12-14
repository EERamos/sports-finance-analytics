"""Elasticidad y precio de concesiones (ola 28).

ILUSTRATIVO ETIQUETADO: ningún estadio, producto, precio,
costo ni demanda real (los boletos dinámicos son la ola
11). Demanda de elasticidad constante supuesta
Q = Q0*(P/P0)^eps con eps<0: dentro del estadio el público
es cautivo, pero no infinitamente. Con costo marginal c,
el precio que maximiza beneficio es el mark-up
P* = c*eps/(eps+1) si eps<-1; si -1<=eps<0 el modelo dice
«sube sin límite», que es el modelo rompiéndose, no una
recomendación: la elasticidad misma cambia con el precio.

Titular con supuestos por defecto (P0 supuesto $10, Q0
supuesta 20.000 unidades/partido, costo supuesto $3,
capacidad supuesta de cocina 25.000, eps supuesto -1,8):
P* sin restricción es $6,75 y vendería 40.577 unidades,
más que la cocina; el precio que llena justo la capacidad
es $8,83 y el beneficio $145.852 supuestos/partido contra
$140.000 a $10. Bajar el precio gana solo si la cocina
aguanta el volumen: con eps=-1,2 el óptimo es subir a
$18,00 (9.879 unidades, $148.182). La elasticidad decide
el signo del consejo, y nadie la conoce sin experimentar.
Declarado fuera: filas/tiempo de espera, sustitución
fuera del estadio, combos, reputación. Educación.
"""

P0 = 10.0
Q0 = 20000.0
COST = 3.0
CAPACITY = 25000.0
LADDER_EPS = (-0.8, -1.2, -1.5, -1.8, -2.2)


def quantity(price, elasticity, p0=P0, q0=Q0):
    if price <= 0.0 or elasticity >= 0.0:
        raise ValueError("precio positivo, elasticidad negativa")
    return q0 * (price / p0) ** elasticity


def profit(price, elasticity, p0=P0, q0=Q0, cost=COST):
    return (price - cost) * quantity(price, elasticity, p0, q0)


def optimal_price(elasticity, cost=COST):
    """Mark-up de elasticidad constante; None si eps>=-1."""
    if elasticity >= 0.0 or cost <= 0.0:
        raise ValueError("elasticidad negativa, costo positivo")
    if elasticity >= -1.0:
        return None
    return cost * elasticity / (elasticity + 1.0)


def capacity_price(elasticity, p0=P0, q0=Q0,
                   capacity=CAPACITY):
    """Precio que vende exactamente la capacidad supuesta."""
    if elasticity >= 0.0 or capacity <= 0.0:
        raise ValueError("elasticidad negativa, capacidad > 0")
    return p0 * (capacity / q0) ** (1.0 / elasticity)


def analyze(elasticity=-1.8, p0=P0, q0=Q0, cost=COST,
            capacity=CAPACITY):
    p_star = optimal_price(elasticity, cost)
    p_cap = capacity_price(elasticity, p0, q0, capacity)
    # Con capacidad: si el óptimo vende más que la cocina,
    # el mejor precio factible llena justo la capacidad.
    if p_star is None:
        p_feasible = None
    elif quantity(p_star, elasticity, p0, q0) > capacity:
        p_feasible = p_cap
    else:
        p_feasible = p_star
    ladder = []
    for eps in LADDER_EPS:
        ps = optimal_price(eps, cost)
        ladder.append({
            "elasticity": eps, "p_star": ps,
            "q_star": None if ps is None else quantity(
                ps, eps, p0, q0),
            "profit_star": None if ps is None else profit(
                ps, eps, p0, q0, cost),
            "profit_current": profit(p0, eps, p0, q0, cost)})
    return {"elasticity": elasticity, "p0": p0, "q0": q0,
            "cost": cost, "capacity": capacity,
            "profit_current": profit(p0, elasticity, p0, q0,
                                     cost),
            "revenue_current": p0 * q0,
            "p_star": p_star,
            "q_star": None if p_star is None else quantity(
                p_star, elasticity, p0, q0),
            "profit_star": None if p_star is None else profit(
                p_star, elasticity, p0, q0, cost),
            "p_capacity": p_cap,
            "p_feasible": p_feasible,
            "q_feasible": None if p_feasible is None else
            quantity(p_feasible, elasticity, p0, q0),
            "profit_feasible": None if p_feasible is None else
            profit(p_feasible, elasticity, p0, q0, cost),
            "ladder": ladder}
