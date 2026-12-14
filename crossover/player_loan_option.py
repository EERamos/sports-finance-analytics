"""Cesión con opción de compra (ola 31), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún jugador, club, cesión ni
monto real; ninguna cifra real se afirma. Supuestos
declarados: valor hoy supuesto $20 M (venta inmediata
supuesta a ese precio), cesión de un año con cuota supuesta
$2 M y opción de compra con strike supuesto $18 M; al año,
con probabilidad supuesta p el jugador vale $32 M
supuestos (se ejerce) y con 1-p vale $8 M supuestos
(vuelve); descuento supuesto 5 %. Salarios y valor
deportivo del año se suponen netos cero y quedan fuera,
declarado.

Titular con p supuesta 50 %: la opción vale en esperanza
$6,67 M supuestos en PV (0,5*(32-18)/1,05) y se vende por
una cuota supuesta de $2 M; el club dueño recibe en PV
$14,38 M supuestos contra $20 M supuestos de vender hoy, y
la cuota justa supuesta que iguala vender hoy es $7,62 M
supuestos. La cesión no es «dinero gratis por un año»: es
vender una call sobre el jugador, y la cuota es su prima.
Con p supuesta 70 % la cuota justa baja a $5,71 M supuestos
(el strike se cobra casi seguro); con p supuesta 30 % sube
a $9,52 M. Límites: dos estados supuestos, sin obligación
de compra, sin cláusula de recompra, sin riesgo de lesión
separado de p. La opción del jugador es la ola 19.
Educación, no valoración.
"""
VALUE_TODAY, FEE, STRIKE = 20.0, 2.0, 18.0
VALUE_UP, VALUE_DOWN, DISCOUNT = 32.0, 8.0, 0.05
LADDER_P = (0.3, 0.5, 0.7)


def _check(p):
    if not 0.0 <= p <= 1.0:
        raise ValueError("supuestos fuera de rango")


def option_value(p):
    """PV esperado de ejercer: p*máx(V_up-K,0)/(1+r)."""
    _check(p)
    return p * max(VALUE_UP - STRIKE, 0.0) / (1.0 + DISCOUNT)


def lender_pv(p, fee=FEE):
    """Cuota + PV(strike si ejerce, valor si vuelve)."""
    _check(p)
    receipts = p * STRIKE + (1.0 - p) * VALUE_DOWN
    return fee + receipts / (1.0 + DISCOUNT)


def fair_fee(p):
    """Cuota que iguala ceder contra vender hoy supuesto."""
    _check(p)
    return VALUE_TODAY - lender_pv(p, fee=0.0)


def borrower_ev(p, fee=FEE):
    """Valor de la opción menos la cuota supuesta."""
    return option_value(p) - fee


def analyze(p=0.5):
    _check(p)
    return {
        "p": p, "value_today": VALUE_TODAY, "fee": FEE,
        "strike": STRIKE, "value_up": VALUE_UP,
        "value_down": VALUE_DOWN, "discount": DISCOUNT,
        "option_value": option_value(p),
        "lender_pv": lender_pv(p),
        "fair_fee": fair_fee(p),
        "borrower_ev": borrower_ev(p),
        "breakeven_p": FEE * (1.0 + DISCOUNT)
        / max(VALUE_UP - STRIKE, 1e-12),
        "ladder": [{"p": q, "option_value": option_value(q),
                    "lender_pv": lender_pv(q),
                    "fair_fee": fair_fee(q),
                    "borrower_ev": borrower_ev(q)}
                   for q in LADDER_P],
    }
