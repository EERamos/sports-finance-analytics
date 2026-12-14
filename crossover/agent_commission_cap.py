"""Tope a la comision del agente (ola 40), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun atleta, agente, liga ni
regulacion real, y ninguna afirmacion sobre topes
vigentes en ninguna jurisdiccion: el tope es un supuesto
del lector. Distinto de la ola 11 (la BASE de la
comision: nominal/garantizado/PV): aqui la pregunta es
el TOPE, en dos sabores supuestos: tope de tasa supuesta
y tope absoluto supuesto en dinero. Supuestos: tasa
supuesta sin tope 6 %, tope absoluto supuesto $1,5 M,
tope de tasa supuesta 3 %.

Titular con supuestos por defecto: el tope absoluto
supuesto empieza a morder en un contrato supuesto de
$25 M supuestos ($1,5 M / 6 % supuestos). Bajo ese umbral
supuesto la tasa efectiva supuesta es 6 % supuesta;
sobre el, cae: contrato supuesto $40 M, comision
supuesta $1,5 M supuestos, tasa efectiva supuesta
3,75 %; $100 M supuestos, 1,50 % supuesta. El incentivo
supuesto se tuerce en el umbral: la comision marginal
supuesta pasa de 6 % supuesta a cero, asi que negociar
supuesto de $25 M a $40 M supuestos no paga nada
supuesto al agente supuesto, el tope absoluto supuesto
protege al atleta supuesto en contratos grandes
supuestos y a la vez apaga el incentivo supuesto a
maximizarlos. El tope de tasa supuesta 3 % en cambio
mantiene comision marginal supuesta positiva siempre:
en $40 M supuestos paga $1,2 M supuestos (menos que el
tope absoluto supuesto) y en $100 M supuestos $3,0 M
supuestos (mas). Declarado fuera: pagos laterales
supuestos, impuestos, quien paga. Educacion, no consejo
legal ni de negociacion.
"""
RATE = 0.06
CAP_ABS = 1.5
CAP_RATE = 0.03
LADDER_VALUES = (5.0, 10.0, 20.0, 25.0, 40.0, 60.0, 100.0)


def fee(value, rate=RATE, cap_abs=CAP_ABS):
    if value <= 0 or not 0.0 <= rate < 1.0 or cap_abs <= 0:
        raise ValueError("valor supuesto positivo")
    return min(rate * value, cap_abs)


def analyze(value=40.0):
    if value <= 0:
        raise ValueError("valor supuesto positivo")
    ladder = []
    for v in LADDER_VALUES:
        f_abs = fee(v)
        f_rate = CAP_RATE * v
        ladder.append({"value": v, "fee_abs_cap": f_abs,
                       "effective_rate": f_abs / v,
                       "fee_rate_cap": f_rate,
                       "fee_uncapped": RATE * v})
    chosen_fee = fee(value)
    return {"value": value, "fee": chosen_fee,
            "effective_rate": chosen_fee / value,
            "fee_rate_cap": CAP_RATE * value,
            "fee_uncapped": RATE * value,
            "threshold": CAP_ABS / RATE,
            "ladder": ladder}
