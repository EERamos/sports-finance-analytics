"""Presupuesto de subasta por posición (ola 15), ilustrativo.

Curvas de valor marginal decrecientes e inventadas por posición
(QB/RB/WR/TE genéricos, ningún jugador ni liga real: sin nóminas con
licencia no hay precios que afirmar, bloqueo de las olas 2/5): el
valor de gastar x en la posición i es V_i(x) = A_i(1 - exp(-x/s_i)).
Con presupuesto B, el óptimo iguala el valor marginal entre
posiciones (water-filling: V_i'(x_i) = lambda para toda posición con
gasto positivo), resuelto por bisección idéntica en Python y JS. Es
la misma lógica de la tabla de canje del draft (ola 14: valor
marginal decreciente por pick) llevada a repartir un presupuesto, y
el paso siguiente a la subasta de la ola 7 (cuánto pujar por uno).

Titular (B=200, curvas por defecto): óptimo QB 61,4 / RB 51,8 /
WR 54,9 / TE 31,8, valor total 188,7 contra 186,2 del reparto igual
(+1,4 %): optimizar el reparto gana poco cuando las curvas se
parecen; gana más si una posición escasea (A_QB x1,5: +2,1 % y el
óptimo mueve ~7 unidades al QB). El lambda óptimo (0,21 valor por
unidad) es el precio sombra: cuánto vale un dólar más de presupuesto.
Educación; las curvas son el supuesto, no un mercado.
"""
import math

# (posición, A = valor asintótico, s = escala de gasto), inventadas.
POSITIONS = (("QB", 60.0, 25.0), ("RB", 55.0, 20.0),
             ("WR", 55.0, 22.0), ("TE", 35.0, 12.0))


def _curves(qb_scarcity, steepness):
    return tuple(
        (name, a * (qb_scarcity if name == "QB" else 1.0),
         s / steepness)
        for name, a, s in POSITIONS)


def _spend(curves, lam):
    return sum(s * math.log((a / s) / lam) if lam < a / s else 0.0
               for _, a, s in curves)


def analyze(budget=200.0, qb_scarcity=1.0, steepness=1.0):
    """Reparto óptimo (marginales iguales) vs reparto igual."""
    if budget <= 0:
        raise ValueError("presupuesto > 0")
    if qb_scarcity <= 0 or steepness <= 0:
        raise ValueError("escasez y pendiente > 0")
    curves = _curves(qb_scarcity, steepness)
    lo, hi = 1e-9, max(a / s for _, a, s in curves)
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if _spend(curves, mid) > budget:
            lo = mid
        else:
            hi = mid
    lam = (lo + hi) / 2.0
    rows = []
    for name, a, s in curves:
        x = s * math.log((a / s) / lam) if lam < a / s else 0.0
        rows.append({"position": name, "spend": x,
                     "value": a * (1.0 - math.exp(-x / s)),
                     "marginal": (a / s) * math.exp(-x / s)})
    total = sum(r["value"] for r in rows)
    equal_each = budget / len(curves)
    equal_total = sum(a * (1.0 - math.exp(-equal_each / s))
                      for _, a, s in curves)
    return {"budget": budget, "qb_scarcity": qb_scarcity,
            "steepness": steepness, "lambda": lam, "rows": rows,
            "spent": sum(r["spend"] for r in rows),
            "total_value": total, "equal_value": equal_total,
            "gain": total - equal_total,
            "gain_pct": 100.0 * (total / equal_total - 1.0)}
