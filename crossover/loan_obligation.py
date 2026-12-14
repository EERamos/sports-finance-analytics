"""Cesion con obligacion de compra (ola 38), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun jugador, club, cesion ni
monto real. Distinto de la cesion con OPCION de compra
(ola 31, derecho sin obligacion) y del buyback (ola 37):
aqui el club supuesto se obliga a comprar en 1 ano
supuesto a precio fijo supuesto, salga bien o mal.
Supuestos: compra hoy supuesta $20 M, cuota de cesion
supuesta $2 M hoy, precio obligatorio supuesto $18 M en
1 ano supuesto, valor futuro supuesto $8 M con prob.
supuesta 40 % (fracaso), $25 M con 40 % (solido), $40 M
con 20 % (estrella); descuento supuesto 5 %.

Titular con supuestos por defecto: el costo PV supuesto
de cesion+obligacion es $19,14 M supuestos contra $20 M
supuestos de comprar hoy, y la cuota justa supuesta que
iguala comprar hoy es $2,86 M supuestos (la supuesta de
$2 M deja ganancia supuesta de $0,86 M supuestos). El
precio de la obligacion se ve en el mundo fracaso
supuesto: pagar $18 M supuestos por algo que vale $8 M
supuestos, sobrepago supuesto de $10 M con prob.
supuesta 40 %; su PV esperado supuesto es $3,81 M
supuestos. Exactamente eso separa obligacion de opcion:
con los mismos terminos supuestos como opcion (ola 31),
el neto PV supuesto seria $4,86 M supuestos contra
$1,05 M supuestos de la obligacion, la diferencia
supuesta es el sobrepago esperado supuesto. Equilibrio
supuesto: basta prob. estrella supuesta de 15,3 % (resto
repartido supuesto entre fracaso y solido) para que el
neto supuesto sea cero. Declarado fuera: salario,
voluntad del jugador, contabilidad, impuestos.
Educacion, no valoracion ni consejo legal.
"""
VALUE_TODAY = 20.0
FEE = 2.0
OBLIGATION = 18.0
DISCOUNT = 0.05
SCENARIOS = (("fracaso", 8.0, 0.40),
             ("sólido", 25.0, 0.40),
             ("estrella", 40.0, 0.20))
LADDER_OBLIGATION = (15.0, 18.0, 21.0)


def _pv(x):
    return x / (1.0 + DISCOUNT)


def analyze(obligation=OBLIGATION, fee=FEE):
    if obligation <= 0.0 or fee < 0.0:
        raise ValueError("obligacion/cuota supuestas validas")
    expected_value = sum(p * v for _n, v, p in SCENARIOS)
    pv_cost = fee + _pv(obligation)
    pv_value = _pv(expected_value)
    overpay = _pv(sum(p * max(obligation - v, 0.0)
                      for _n, v, p in SCENARIOS))
    # Opcion gemela (ola 31): ejercer solo si vale mas.
    option_value_pv = _pv(sum(p * v for _n, v, p in SCENARIOS
                              if v > obligation))
    option_cost_pv = fee + _pv(sum(
        p * obligation for _n, v, p in SCENARIOS
        if v > obligation))
    # Equilibrio estrella: resto repartido fracaso/solido.
    low_mean = (SCENARIOS[0][1] + SCENARIOS[1][1]) / 2.0
    star = SCENARIOS[-1][1]
    breakeven_star = ((fee * (1.0 + DISCOUNT) + obligation)
                      - low_mean) / (star - low_mean)
    ladder = []
    for k in LADDER_OBLIGATION:
        ladder.append({
            "obligation": k,
            "pv_cost": fee + _pv(k),
            "fair_fee": VALUE_TODAY - _pv(k),
            "expected_overpay_pv": _pv(sum(
                p * max(k - v, 0.0)
                for _n, v, p in SCENARIOS))})
    rows = [{"name": name, "value": value, "prob": prob,
             "overpay": max(obligation - value, 0.0)}
            for name, value, prob in SCENARIOS]
    return {"value_today": VALUE_TODAY, "fee": fee,
            "obligation": obligation, "discount": DISCOUNT,
            "expected_value": expected_value,
            "pv_cost": pv_cost, "pv_value": pv_value,
            "net_pv": pv_value - pv_cost,
            "gain_vs_today": VALUE_TODAY - pv_cost,
            "fair_fee": VALUE_TODAY - _pv(obligation),
            "expected_overpay_pv": overpay,
            "option_net_pv": option_value_pv
            - option_cost_pv,
            "breakeven_star_prob": breakeven_star,
            "scenarios": rows, "ladder": ladder}
