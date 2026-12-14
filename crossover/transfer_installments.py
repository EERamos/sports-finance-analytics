"""Traspaso en cuotas y add-ons (ola 35).

ILUSTRATIVO ETIQUETADO: ningún club, jugador, traspaso,
cuota, bonus ni probabilidad real. Distinto de la ola
34 (sell-on sobre una venta futura): aquí la estructura
es el CALENDARIO y la contingencia de esta misma venta.
Titular nominal supuesto $30 M en tres cuotas supuestas
de $10 M (hoy, año 1 y año 2 supuestos) más add-ons
supuestos: $2 M supuestos si cumple partidos supuestos
(probabilidad supuesta 60 %, año 1 supuesto) y $3 M
supuestos si hay título supuesto (probabilidad
supuesta 25 %, año 2 supuesto). Alternativa supuesta:
$26 M supuestos hoy, sin cuotas ni add-ons. Descuento
supuesto 8 %.

Titular con supuestos por defecto: el PV supuesto de
las cuotas es $27,83 M supuestos, el titular $30 M
supuesto ya perdió $2,17 M supuestos contra cobrar hoy, y aun así supera los $26 M supuestos en efectivo.
Los add-ons supuestos valen $1,75 M supuestos en
esperanza descontada (titular nominal supuesto
$35 M), total supuesto $29,59 M: ni con add-ons se
llega a $30 M supuestos hoy, haría falta escalar sus
probabilidades supuestas x1,24 (imposible si alguna
supera 100 %). El descuento de equilibrio supuesto
contra $26 M hoy es 16,3 % supuesto: arriba de eso,
el efectivo gana. Declarado: probabilidades
supuestas no estimadas, sin riesgo de impago, taxes ni
comisiones de agente supuestas, add-ons supuestos
independientes en esperanza. Educación.
"""

INSTALLMENTS = ((0, 10.0), (1, 10.0), (2, 10.0))
ADDONS = (("partidos", 2.0, 0.60, 1), ("titulo", 3.0, 0.25, 2))
CASH_TODAY = 26.0
DISCOUNT = 0.08
LADDER_RATES = (0.0, 0.05, 0.08, 0.12, 0.20)


def pv_installments(rate=DISCOUNT):
    if rate <= -1.0:
        raise ValueError("descuento supuesto > -100 %")
    return sum(amount / (1.0 + rate) ** year
               for year, amount in INSTALLMENTS)


def pv_addons(rate=DISCOUNT, scale=1.0):
    if rate <= -1.0 or scale < 0.0:
        raise ValueError("descuento/escala supuestos válidos")
    return sum(amount * min(1.0, prob * scale)
               / (1.0 + rate) ** year
               for _name, amount, prob, year in ADDONS)


def breakeven_rate(cash=CASH_TODAY):
    """Descuento supuesto donde cuotas = efectivo supuesto."""
    if cash <= 0.0:
        raise ValueError("efectivo supuesto > 0")
    lo, hi = 0.0, 1.0
    if pv_installments(lo) <= cash:
        return 0.0
    while pv_installments(hi) > cash:
        hi *= 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if pv_installments(mid) > cash:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def analyze(rate=DISCOUNT):
    if rate < 0.0:
        raise ValueError("descuento supuesto >= 0")
    pv_inst = pv_installments(rate)
    pv_add = pv_addons(rate)
    headline = sum(a for _y, a in INSTALLMENTS)
    headline_addons = sum(a for _n, a, _p, _y in ADDONS)
    return {
        "rate": rate, "cash_today": CASH_TODAY,
        "headline": headline, "headline_with_addons":
        headline + headline_addons,
        "pv_installments": pv_inst, "pv_addons": pv_add,
        "pv_total": pv_inst + pv_add,
        "vs_cash": pv_inst - CASH_TODAY,
        "vs_cash_total": pv_inst + pv_add - CASH_TODAY,
        "time_cost": headline - pv_inst,
        "breakeven_rate": breakeven_rate(),
        "addon_scale_to_headline": (
            (headline - pv_inst) / pv_add if pv_add > 0 else None),
        "addons": [{"name": n, "amount": a, "prob": p, "year": y,
                    "pv": a * p / (1.0 + rate) ** y}
                   for n, a, p, y in ADDONS],
        "ladder": [{"rate": r, "pv_installments": pv_installments(r),
                    "pv_total": pv_installments(r) + pv_addons(r)}
                   for r in LADDER_RATES],
    }
