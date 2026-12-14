"""Cláusula de recompra / buyback (ola 37), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún club, jugador, traspaso ni
cláusula real. Distinto de la cesión con opción de compra
(ola 31), el sell-on (ola 34), las cuotas/add-ons (ola 35)
y la compensación de academia (ola 36): aquí el vendedor
supuesto traspasa hoy y se queda una OPCIÓN de recompra
supuesta a precio fijo (strike supuesto) dentro de 2 años
supuestos. Supuestos: traspaso sin cláusula supuesto
$20 M, strike supuesto $30 M, valor futuro supuesto del
jugador: $8 M supuesto con prob. supuesta 40 % (fracaso),
$25 M supuesto con 40 % (sólido), $60 M supuesto con
20 % (estrella); descuento supuesto 8 %; el comprador
supuesto recorta el traspaso inicial en $3 M supuestos
por aceptar la cláusula.

Titular con supuestos por defecto: la opción supuesta
solo se ejerce en el mundo estrella supuesto (20 %
supuesto), donde gana $30 M supuestos; su valor esperado
supuesto es $6 M supuestos, $5,14 M supuestos en valor
presente. Si el comprador supuesto solo recorta $3 M
supuestos del traspaso, el vendedor supuesto cobra
$17 M supuestos hoy más una opción que vale $5,14 M
supuestos: $22,14 M supuestos contra $20 M supuestos sin
cláusula, la cláusula supuesta está infravalorada en
$2,14 M supuestos porque su pago es convexo (solo paga
en la cola buena) y se negocia como si fuera lineal.
Equilibrio supuesto: basta una prob. estrella supuesta
de 11,7 % para que el recorte supuesto de $3 M se pague.
Subir el strike supuesto a $40 M recorta el valor
presente supuesto a $3,43 M supuestos. Declarado fuera:
salario al recomprar, voluntad del jugador, impuestos,
cláusulas espejo. Educación, no consejo legal ni de
negociación.
"""
FEE_NO_CLAUSE = 20.0
STRIKE = 30.0
YEARS = 2
DISCOUNT = 0.08
FEE_CUT = 3.0
SCENARIOS = (("fracaso", 8.0, 0.40), ("sólido", 25.0, 0.40),
             ("estrella", 60.0, 0.20))
LADDER_STRIKE = (25.0, 30.0, 35.0, 40.0)


def option_value(strike=STRIKE, rate=DISCOUNT):
    if strike <= 0.0 or rate < 0.0:
        raise ValueError("strike/descuento supuestos validos")
    expected = sum(prob * max(value - strike, 0.0)
                   for _name, value, prob in SCENARIOS)
    return {"expected_intrinsic": expected,
            "present_value": expected / (1.0 + rate) ** YEARS,
            "exercise_prob": sum(
                prob for _n, value, prob in SCENARIOS
                if value > strike)}


def analyze(strike=STRIKE, fee_cut=FEE_CUT, rate=DISCOUNT):
    if fee_cut < 0.0:
        raise ValueError("recorte supuesto >= 0")
    opt = option_value(strike, rate)
    fee_with = FEE_NO_CLAUSE - fee_cut
    total_with = fee_with + opt["present_value"]
    star_value = SCENARIOS[-1][1]
    breakeven_star = (fee_cut * (1.0 + rate) ** YEARS
                      / max(star_value - strike, 1e-9)) \
        if strike < star_value else float("inf")
    ladder = []
    for s in LADDER_STRIKE:
        row = option_value(s, rate)
        ladder.append({"strike": s,
                       "present_value": row["present_value"],
                       "exercise_prob": row["exercise_prob"]})
    rows = [{"name": name, "value": value, "prob": prob,
             "payoff": max(value - strike, 0.0),
             "exercised": value > strike}
            for name, value, prob in SCENARIOS]
    return {"fee_no_clause": FEE_NO_CLAUSE, "strike": strike,
            "years": YEARS, "rate": rate, "fee_cut": fee_cut,
            "fee_with_clause": fee_with,
            "option": opt, "total_with_clause": total_with,
            "gain_vs_no_clause": total_with - FEE_NO_CLAUSE,
            "fair_fee_cut": opt["present_value"],
            "breakeven_star_prob": breakeven_star,
            "scenarios": rows, "ladder": ladder}
