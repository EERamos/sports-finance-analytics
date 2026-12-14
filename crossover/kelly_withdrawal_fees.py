"""Kelly con comisiones de retiro (ola 44), simulador.

SIMULADOR ETIQUETADO: ninguna casa, comision, bankroll
ni necesidad de retiro real. Distinto de retiros fijos
(ola 23, el monto supuesto retirado rompe la invarianza
de escala) y de tramos con comisiones (ola 40, comision
supuesta sobre la ganancia supuesta): aqui retirar
cuesta una comision supuesta fija mas un porcentaje
supuesto, y la pregunta supuesta es cada cuanto agrupar
los retiros supuestos. Agrupar ahorra comisiones
supuestas fijas pero retrasa el cobro supuesto, que se
descuenta a una tasa personal supuesta: hay un optimo
supuesto interior, no "lo mas raro posible".

Titular con supuestos por defecto (necesidad supuesta
$6.000 supuestos/ano supuesto, comision supuesta fija
$15 supuestos mas 0,5 % supuesto por retiro supuesto,
descuento personal supuesto 0,8 % supuesto/mes
supuesto): el optimo supuesto es trimestral supuesto
(4 retiros supuestos), PV supuesto neto $5.569
supuestos, contra $5.500 supuestos mensual supuesto y
$5.412 supuestos en un solo retiro supuesto anual
supuesto. La comision supuesta fija de equilibrio
entre mensual supuesto y trimestral supuesto es $5,91
supuestos: bajo eso manda la frecuencia supuesta,
sobre eso manda agrupar. El porcentaje supuesto no
decide la frecuencia supuesta: suma lo mismo en total.
Declarado: necesidad supuesta fija, sin impuestos
supuestos ni limites supuestos de retiro supuesto.
Educacion, no consejo.
"""

TOTAL = 6000.0        # $ supuestos por ano supuesto
FIXED_FEE = 15.0      # $ supuestos por retiro supuesto
PCT_FEE = 0.005       # fraccion supuesta por retiro
DISCOUNT_MONTHLY = 0.008
LADDER_K = (1, 2, 4, 6, 12, 24, 52)


def pv_net(k, fixed_fee=FIXED_FEE, total=TOTAL,
           pct_fee=PCT_FEE, discount=DISCOUNT_MONTHLY):
    """PV supuesto de k retiros supuestos iguales."""
    if k < 1 or int(k) != k or fixed_fee < 0 \
            or total <= 0 or not 0.0 <= pct_fee < 1.0 \
            or discount < 0:
        raise ValueError("supuestos fuera de rango")
    net_each = total / k - fixed_fee \
        - pct_fee * total / k
    return sum(net_each / (1.0 + discount) ** (12.0 * i / k)
               for i in range(1, int(k) + 1))


def breakeven_fixed_fee(k_a, k_b, total=TOTAL,
                        pct_fee=PCT_FEE,
                        discount=DISCOUNT_MONTHLY):
    """Comision supuesta fija donde k_a y k_b empatan."""
    # PV(k) = A_k - fee * B_k, lineal en la comision fija.
    a0, a1 = pv_net(k_a, 0.0, total, pct_fee, discount), \
        pv_net(k_a, 1.0, total, pct_fee, discount)
    b0, b1 = pv_net(k_b, 0.0, total, pct_fee, discount), \
        pv_net(k_b, 1.0, total, pct_fee, discount)
    slope_a, slope_b = a0 - a1, b0 - b1
    if abs(slope_a - slope_b) < 1e-12:
        raise ValueError("frecuencias supuestas iguales")
    return (a0 - b0) / (slope_a - slope_b)


def analyze(fixed_fee=FIXED_FEE, total=TOTAL):
    if fixed_fee < 0 or total <= 0:
        raise ValueError("supuestos positivos")
    ladder = [{"k": k, "pv_net": pv_net(k, fixed_fee, total),
               "fees_total": k * fixed_fee
               + PCT_FEE * total}
              for k in LADDER_K]
    best = max(ladder, key=lambda r: r["pv_net"])
    return {"fixed_fee": fixed_fee, "total": total,
            "ladder": ladder, "best": best,
            "pv_monthly": pv_net(12, fixed_fee, total),
            "pv_quarterly": pv_net(4, fixed_fee, total),
            "pv_annual": pv_net(1, fixed_fee, total),
            "breakeven_monthly_quarterly":
                breakeven_fixed_fee(12, 4, total)}
