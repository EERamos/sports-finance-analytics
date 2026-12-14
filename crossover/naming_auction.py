"""Subasta de naming rights: reserva (ola 30), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún estadio, patrocinador ni
monto real. Distinto de la ola 21 (la anualidad y su PV) y
de la ola 7 (sombrear la puja en draft): aquí el vendedor
fija un precio de reserva R antes de subastar el nombre.
Supuestos declarados: n postores con valor presente
uniforme U[0, Vmax], Vmax supuesto $200 M, valor del
vendedor si no vende = 0, segundo precio con reserva
(equivalencia de ingresos con primer precio bajo estos
supuestos). Ingreso esperado analítico por integración de
la densidad del segundo mayor valor.

Titular con n supuesto 3: la reserva óptima es Vmax/2 =
$100 M supuestos sea cual sea n (valor uniforme, vendedor
0), sube el ingreso esperado de $100,0 M a $106,3 M
supuestos, pero con P(no vender) = (R/Vmax)^n = 12,5 %.
Con n supuesto 5 la reserva apenas aporta ($133,3 M ->
$134,4 M, P(no vender) 3,1 %): la competencia ya hace el
trabajo. Maldición del ganador: si el valor es común
(audiencia futura) y cada quien estima con ruido, ganar
señala optimismo; la reserva no corrige eso, solo pone
piso, sombrear sigue siendo tarea del postor (ola 7).
Límites: valores uniformes e independientes supuestos,
sin colusión, sin opción de re-subastar tras no vender.
Educación, no valoración de ningún activo real.
"""
VMAX = 200.0
LADDER_N = (2, 3, 5, 8)


def expected_revenue(n_bidders, reserve, vmax=VMAX):
    """E[ingreso] segundo precio con reserva, U[0, vmax]."""
    if n_bidders < 1 or vmax <= 0 or reserve < 0:
        raise ValueError("supuestos fuera de rango")
    if reserve >= vmax:
        return 0.0
    x = reserve / vmax
    if n_bidders == 1:
        return reserve * (1.0 - x)
    # Integral de y * pdf(segundo mayor) de R a Vmax (Simpson)
    # + R * P(exactamente un postor sobre R).
    steps = 2000
    total = 0.0
    for i in range(steps + 1):
        y = reserve + (vmax - reserve) * i / steps
        cdf = y / vmax
        pdf = (n_bidders * (n_bidders - 1)
               * cdf ** (n_bidders - 2) * (1.0 - cdf) / vmax)
        weight = 1 if i in (0, steps) else (4 if i % 2 else 2)
        total += weight * y * pdf
    total *= (vmax - reserve) / steps / 3.0
    p_exactly_one = n_bidders * x ** (n_bidders - 1) * (1.0 - x)
    return total + reserve * p_exactly_one


def no_sale_prob(n_bidders, reserve, vmax=VMAX):
    if n_bidders < 1 or vmax <= 0 or reserve < 0:
        raise ValueError("supuestos fuera de rango")
    return min(reserve / vmax, 1.0) ** n_bidders


def analyze(n_bidders=3, reserve_share=0.5):
    if not 0.0 <= reserve_share <= 1.0:
        raise ValueError("reserva fuera de [0, Vmax]")
    reserve = reserve_share * VMAX
    return {
        "n_bidders": n_bidders, "vmax": VMAX,
        "reserve": reserve,
        "expected_revenue": expected_revenue(n_bidders, reserve),
        "revenue_no_reserve": expected_revenue(n_bidders, 0.0),
        "optimal_reserve": VMAX / 2.0,
        "revenue_optimal": expected_revenue(n_bidders, VMAX / 2.0),
        "no_sale_prob": no_sale_prob(n_bidders, reserve),
        "ladder": [{"n_bidders": n,
                    "revenue_no_reserve":
                        expected_revenue(n, 0.0),
                    "revenue_optimal":
                        expected_revenue(n, VMAX / 2.0),
                    "no_sale_optimal":
                        no_sale_prob(n, VMAX / 2.0)}
                   for n in LADDER_N],
    }
