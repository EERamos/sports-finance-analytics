"""Concesiones dinámicas por ventana (ola 35).

ILUSTRATIVO ETIQUETADO: ningún estadio, producto,
precio, costo, demanda ni inventario real. Distinto de
la ola 28 (un solo precio, elasticidad única, capacidad
de cocina): aquí hay TRES ventanas supuestas -antes,
medio tiempo y cierre- con escala de demanda supuesta
(0,6/1,6/0,4 supuestas sobre Q0 supuesta 10.000 a
precio de referencia supuesto $10), elasticidades
supuestas distintas (-2,2/-1,2/-1,5: el medio tiempo
supuesto es cautivo, antes supuesto es sensible) y un
inventario perecedero supuesto compartido de 30.000
unidades supuestas que no se puede reponer. Costo
marginal supuesto $3. El precio dinámico óptimo es
p_i = (c+lambda) * eps_i/(eps_i+1), donde lambda
supuesto es el precio sombra del inventario: la unidad
que se vende antes no se vende en el pico.

Titular con supuestos por defecto: precios dinámicos
supuestos $5,97 antes / $19,53 medio tiempo / $9,76
cierre, beneficio supuesto $201.936/partido contra
$182.442 supuestos del mejor precio único supuesto
($9,08 supuesto, que llena el inventario supuesto
vendiendo 17.961 unidades supuestas en el pico): el
dinámico gana 10,7 % supuesto sin vender una unidad
más, reasigna el inventario supuesto hacia quien
menos se va. Sin restricción de inventario los precios
supuestos serían $5,50/$18,00/$9,00 y venderían
34.942 unidades supuestas: el inventario supuesto
apenas muerde (lambda supuesto $0,25). Declarado
fuera: filas/espera, sustitución fuera, combos,
reputación, elasticidades supuestas no estimadas.
Educación, no consejo de precios.
"""

P0 = 10.0
Q0 = 10000.0
COST = 3.0
INVENTORY = 30000.0
WINDOWS = (("antes", 0.6, -2.2),
           ("medio tiempo", 1.6, -1.2),
           ("cierre", 0.4, -1.5))
LADDER_INVENTORY = (20000.0, 30000.0, 45000.0, 60000.0)


def quantity(scale, elasticity, price, p0=P0, q0=Q0):
    if price <= 0.0 or elasticity >= 0.0 or scale < 0.0:
        raise ValueError("precio positivo, elasticidad negativa")
    return scale * q0 * (price / p0) ** elasticity


def _prices(lam, cost=COST):
    return [(cost + lam) * eps / (eps + 1.0)
            for _name, _s, eps in WINDOWS]


def _total(lam, cost=COST):
    return sum(quantity(s, eps, p)
               for (_n, s, eps), p in zip(WINDOWS, _prices(lam, cost)))


def shadow_price(inventory=INVENTORY, cost=COST):
    """Lambda supuesto que agota justo el inventario supuesto."""
    if inventory <= 0.0 or cost <= 0.0:
        raise ValueError("inventario/costo supuestos > 0")
    if _total(0.0, cost) <= inventory:
        return 0.0
    lo, hi = 0.0, 1.0
    while _total(hi, cost) > inventory:
        hi *= 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if _total(mid, cost) > inventory:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def static_price(inventory=INVENTORY, cost=COST):
    """Mejor precio único supuesto (llena el inventario supuesto)."""
    if inventory <= 0.0 or cost <= 0.0:
        raise ValueError("inventario/costo supuestos > 0")
    def total(p):
        return sum(quantity(s, eps, p) for _n, s, eps in WINDOWS)
    if total(cost) <= inventory:
        return cost
    lo, hi = cost, cost + 1.0
    while total(hi) > inventory:
        hi *= 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if total(mid) > inventory:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _profit(rows, cost=COST):
    return sum((r["price"] - cost) * r["quantity"] for r in rows)


def analyze(inventory=INVENTORY):
    if inventory <= 0.0:
        raise ValueError("inventario supuesto > 0")
    lam = shadow_price(inventory)
    rows = [{"window": name, "scale": s, "elasticity": eps,
             "price": p, "quantity": quantity(s, eps, p)}
            for (name, s, eps), p in zip(WINDOWS, _prices(lam))]
    p_static = static_price(inventory)
    static_rows = [{"window": name, "scale": s, "elasticity": eps,
                    "price": p_static,
                    "quantity": quantity(s, eps, p_static)}
                   for name, s, eps in WINDOWS]
    unc_rows = [{"window": name, "scale": s, "elasticity": eps,
                 "price": COST * eps / (eps + 1.0),
                 "quantity": quantity(s, eps, COST * eps / (eps + 1.0))}
                for name, s, eps in WINDOWS]
    profit_dyn, profit_static = _profit(rows), _profit(static_rows)
    ladder = []
    for inv in LADDER_INVENTORY:
        a_lam = shadow_price(inv)
        a_rows = [{"price": p, "quantity": quantity(s, eps, p)}
                  for (_n, s, eps), p in zip(WINDOWS, _prices(a_lam))]
        ladder.append({"inventory": inv, "lambda": a_lam,
                       "prices": _prices(a_lam),
                       "profit": _profit(a_rows)})
    return {"inventory": inventory, "cost": COST, "lambda": lam,
            "rows": rows, "total_quantity": sum(r["quantity"] for r in rows),
            "profit_dynamic": profit_dyn,
            "static_price": p_static, "static_rows": static_rows,
            "profit_static": profit_static,
            "gain_pct": profit_dyn / profit_static - 1.0,
            "unconstrained_rows": unc_rows,
            "unconstrained_quantity": sum(r["quantity"] for r in unc_rows),
            "unconstrained_profit": _profit(unc_rows),
            "ladder": ladder}
