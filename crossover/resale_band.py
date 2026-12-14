"""Banda de reventa: piso dinámico y tope anti-scalping (ola 32).

ILUSTRATIVO ETIQUETADO: ningún evento, plataforma ni
precio real; ninguna cifra real se afirma. Supuestos
declarados: facial supuesto $100, dos estados de demanda
supuestos con probabilidad supuesta 50 % cada uno (valor
del comprador supuesto $160 en demanda alta y $70 en
demanda baja), vendedor que no puede asistir (salvage
supuesto $0 si no vende: el boleto es perecedero), tope
anti-scalping supuesto facial+20 % = $120 y piso dinámico
supuesto que decae linealmente de $100 a 30 días del
evento a $40 el día del evento. Precio de transacción
supuesto = valor del comprador recortado a la banda
[piso, tope], y no hay venta si el valor queda bajo el
piso. Distinto de la ola 20 (piso fijo al facial) y de la
ola 25 (creador de mercado): aquí la banda se mueve.

Titular el día del evento (piso supuesto $40): vende en
ambos estados supuestos, ingreso esperado supuesto del
vendedor $95 contra $60 con piso fijo supuesto al facial
(que en demanda baja supuesta no vende nada); el tope
supuesto transfiere $40 supuestos del vendedor al
comprador en demanda alta supuesta ($120 contra $160 sin
tope) y el excedente esperado supuesto del comprador es
$20. El piso dinámico supuesto recién deja vender en
demanda baja supuesta a 15 días o menos (piso <= $70).
Límites declarados: dos estados supuestos, sin costos de
plataforma, sin asignación por lotería cuando el tope
supuesto deja demanda insatisfecha, sin mercado fuera de
la banda. Educación, no consejo.
"""

FACE = 100.0
CAP_PCT = 0.20
STATES = ((0.5, 160.0), (0.5, 70.0))  # (prob. supuesta, valor supuesto)
LADDER_DAYS = (30, 15, 7, 0)


def dynamic_floor(days, face=FACE):
    """Piso supuesto: facial a 30 días, 40 % del facial a 0."""
    if not 0 <= days <= 30 or face <= 0:
        raise ValueError("supuestos fuera de rango")
    return face * (0.4 + 0.6 * days / 30.0)


def cap_price(cap_pct=CAP_PCT, face=FACE):
    if cap_pct < 0 or face <= 0:
        raise ValueError("supuestos fuera de rango")
    return face * (1.0 + cap_pct)


def band_outcome(floor, cap):
    """Ingreso/excedente esperados supuestos bajo la banda."""
    if floor < 0 or cap < floor:
        raise ValueError("supuestos fuera de rango")
    seller = buyer = trades = 0.0
    for prob, value in STATES:
        if value >= floor:
            price = min(value, cap)
            seller += prob * price
            buyer += prob * (value - price)
            trades += prob
    return {"seller_ev": seller, "buyer_ev": buyer,
            "trade_prob": trades}


def analyze(days=0):
    floor = dynamic_floor(days)
    cap = cap_price()
    dyn = band_outcome(floor, cap)
    static = band_outcome(FACE, cap)
    uncapped = band_outcome(floor, float("inf"))
    return {
        "days": days, "face": FACE, "floor": floor, "cap": cap,
        "seller_ev": dyn["seller_ev"],
        "buyer_ev": dyn["buyer_ev"],
        "trade_prob": dyn["trade_prob"],
        "static_seller_ev": static["seller_ev"],
        "static_trade_prob": static["trade_prob"],
        "uncapped_seller_ev": uncapped["seller_ev"],
        "cap_transfer_high": STATES[0][1] - cap,
        "ladder": [{"days": d, "floor": dynamic_floor(d),
                    **band_outcome(dynamic_floor(d), cap)}
                   for d in LADDER_DAYS],
    }
