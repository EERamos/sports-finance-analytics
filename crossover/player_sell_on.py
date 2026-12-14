"""Cláusula de venta futura (sell-on) del jugador (ola 34).

ILUSTRATIVO ETIQUETADO: ningún club, jugador, traspaso ni
porcentaje real; ninguna cifra real se afirma. La cesión
con opción fue la ola 31 y la opción del jugador la 21;
aquí el contrato es la cláusula sell-on: el vendedor se
queda un porcentaje supuesto de la PRÓXIMA venta. La
letra chica que manda es la base: porcentaje supuesto
sobre el precio bruto futuro o solo sobre la plusvalía
(futuro menos lo pagado hoy).

Modelo declarado: venta inicial supuesta $10 M, sell-on
supuesto 20 %, venta futura supuesta $30 M, alternativa
supuesta $13 M hoy sin cláusula, descuento supuesto
8 % y espera supuesta 3 años para el PV. Titular: sobre
bruto la cláusula paga $6,0 M supuestos (total $16,0 M
supuestos); sobre plusvalía paga $4,0 M supuestos
(total $14,0 M supuestos); la diferencia supuesta de
$2,0 M es exactamente 20 % supuesto de la venta
inicial. Si la venta futura supuesta cae a $8 M, el
bruto aún paga $1,6 M supuestos y la plusvalía $0. Para
empatar la alternativa supuesta de $13 M hoy, la venta
futura supuesta debe llegar a $15 M con base bruta pero
a $25 M con base plusvalía. PV supuesto de la cláusula
a 3 años: $4,76 M bruto contra $3,17 M plusvalía,
supuestos. Límites: sin probabilidad de que haya venta
futura, sin impuestos ni comisiones, porcentaje y
plazos supuestos. Educación, no consejo.
"""

INITIAL_FEE = 10.0
SELL_ON_PCT = 0.20
ALTERNATIVE = 13.0
DISCOUNT = 0.08
YEARS = 3
LADDER_FEES = (0.0, 8.0, 10.0, 20.0, 30.0, 50.0)


def clause_gross(future_fee, pct=SELL_ON_PCT):
    if future_fee < 0 or not 0.0 <= pct <= 1.0:
        raise ValueError("venta futura supuesta >= 0, % en [0,1]")
    return pct * future_fee


def clause_profit(future_fee, pct=SELL_ON_PCT,
                  initial=INITIAL_FEE):
    if future_fee < 0 or not 0.0 <= pct <= 1.0:
        raise ValueError("venta futura supuesta >= 0, % en [0,1]")
    return pct * max(0.0, future_fee - initial)


def breakeven_future(pct=SELL_ON_PCT, initial=INITIAL_FEE,
                     alternative=ALTERNATIVE):
    """Venta futura supuesta que empata la alternativa."""
    if pct <= 0:
        raise ValueError("porcentaje supuesto > 0")
    return {"gross": (alternative - initial) / pct,
            "profit": initial
            + (alternative - initial) / pct}


def analyze(future_fee=30.0):
    if future_fee < 0:
        raise ValueError("venta futura supuesta >= 0")
    gross = clause_gross(future_fee)
    profit = clause_profit(future_fee)
    disc = (1.0 + DISCOUNT) ** YEARS
    be = breakeven_future()
    return {
        "future_fee": future_fee,
        "initial_fee": INITIAL_FEE, "pct": SELL_ON_PCT,
        "alternative": ALTERNATIVE,
        "discount": DISCOUNT, "years": YEARS,
        "clause_gross": gross, "clause_profit": profit,
        "total_gross": INITIAL_FEE + gross,
        "total_profit": INITIAL_FEE + profit,
        "difference": gross - profit,
        "pv_gross": gross / disc, "pv_profit": profit / disc,
        "breakeven_gross": be["gross"],
        "breakeven_profit": be["profit"],
        "ladder": [{"future_fee": x,
                    "total_gross": INITIAL_FEE
                    + clause_gross(x),
                    "total_profit": INITIAL_FEE
                    + clause_profit(x)}
                   for x in LADDER_FEES],
    }
