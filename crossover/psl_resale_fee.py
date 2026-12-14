"""Reventa de una licencia de asiento y cuota de transferencia (ola 33).

ILUSTRATIVO ETIQUETADO: ningún equipo, estadio, licencia
ni precio real; ninguna cifra real se afirma. La ola 26
amortizó la PSL supuesta de $25.000; aquí se revende: el
precio de reventa supuesto no es lo que cobra el vendedor,
porque la transferencia paga una cuota supuesta (porcentaje
del precio más un fijo supuesto, a cargo del vendedor en
este modelo declarado).

Titular: PSL supuesta comprada en $25.000 y revendida a
$30.000 supuestos (+20 % supuesto) con cuota supuesta de
10 % + $500 fijos supuestos deja $26.500 supuestos netos:
+6,0 % supuesto, no +20 %. El precio de equilibrio
supuesto para recuperar los $25.000 es $28.333 supuestos
(+13,3 % supuesto de apreciación solo para empatar), y si
la tenencia supuesta fue de 10 años el retorno neto
supuesto es 0,58 %/año contra 1,84 %/año del precio
bruto supuesto. Límites declarados: sin impuestos, sin
valor del uso durante la tenencia (abonos, partidos: ola
26), sin riesgo de que la licencia no sea transferible o
el equipo se mude, y la cuota real -si existe- depende
del contrato, que no verificamos. Educación, no consejo.
"""

ORIGINAL = 25000.0
FIXED_FEE = 500.0
HOLD_YEARS = 10
LADDER_FEE = (0.0, 0.05, 0.10, 0.15, 0.20)


def seller_net(price, fee_rate, fixed=FIXED_FEE):
    if price < 0 or not 0.0 <= fee_rate < 1.0 or fixed < 0:
        raise ValueError("supuestos fuera de rango")
    return price * (1.0 - fee_rate) - fixed


def breakeven_price(original, fee_rate, fixed=FIXED_FEE):
    """Precio supuesto que deja neto = original supuesto."""
    if original < 0 or not 0.0 <= fee_rate < 1.0 or fixed < 0:
        raise ValueError("supuestos fuera de rango")
    return (original + fixed) / (1.0 - fee_rate)


def analyze(fee_rate=0.10, price=30000.0):
    net = seller_net(price, fee_rate)
    be = breakeven_price(ORIGINAL, fee_rate)
    return {
        "fee_rate": fee_rate, "price": price,
        "original": ORIGINAL, "fixed_fee": FIXED_FEE,
        "hold_years": HOLD_YEARS,
        "fee_total": price - net, "seller_net": net,
        "net_gain": net - ORIGINAL,
        "net_gain_pct": net / ORIGINAL - 1.0,
        "price_gain_pct": price / ORIGINAL - 1.0,
        "breakeven_price": be,
        "breakeven_gain_pct": be / ORIGINAL - 1.0,
        "net_cagr": (net / ORIGINAL) ** (1.0 / HOLD_YEARS) - 1.0
        if net > 0 else float("-inf"),
        "price_cagr": (price / ORIGINAL) ** (1.0 / HOLD_YEARS)
        - 1.0,
        "ladder": [{"fee_rate": x,
                    "seller_net": seller_net(price, x),
                    "breakeven_price": breakeven_price(
                        ORIGINAL, x)}
                   for x in LADDER_FEE],
    }
