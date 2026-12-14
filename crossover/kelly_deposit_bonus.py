"""Kelly con bono de deposito y rollover (ola 45), simulador.

SIMULADOR ETIQUETADO: ninguna casa, bono, deposito ni
ventaja real. Distinto de comisiones de retiro (ola 44)
y de limites de casa (ola 22): aqui el bono supuesto no
es bankroll supuesto libre, es bankroll supuesto
bloqueado hasta cumplir un requisito supuesto de
apuesta (wagering/rollover supuesto). Cumplirlo cuesta
el margen supuesto de la casa sobre cada dolar supuesto
apostado: el valor supuesto del bono es el bono menos
ese costo supuesto esperado, y puede ser negativo.

Titular con supuestos por defecto (deposito supuesto
$500 supuestos, bono supuesto 100 % supuesto = $500
supuestos, requisito supuesto 10x supuesto sobre el
bono supuesto, margen supuesto de la casa 5 % supuesto
por dolar supuesto apostado): hay que apostar $5.000
supuestos, el costo supuesto esperado es $250 supuestos
y el bono supuesto vale $250 supuestos netos, la mitad
del titular supuesto. El multiplo supuesto de
equilibrio es 20x supuesto (1/margen supuesto); a 30x
supuesto el bono supuesto vale -$250 supuestos. Si el
requisito supuesto fuera sobre deposito mas bono
supuestos, el equilibrio supuesto cae a 10x supuesto.
Declarado: costo supuesto esperado lineal, sin
varianza supuesta ni riesgo supuesto de ruina antes de
liberar, sin limites supuestos de cuota. Educacion, no
consejo.
"""

DEPOSIT = 500.0       # $ supuestos depositados
BONUS_PCT = 1.0       # bono supuesto 100 % supuesto
WAGER_MULTIPLE = 10.0  # requisito supuesto sobre el bono
HOUSE_EDGE = 0.05     # margen supuesto por $ supuesto
LADDER_MULTIPLES = (1.0, 5.0, 10.0, 15.0, 20.0, 30.0)


def bonus_value(multiple=WAGER_MULTIPLE, deposit=DEPOSIT,
                bonus_pct=BONUS_PCT, edge=HOUSE_EDGE,
                on_deposit_plus_bonus=False):
    """Valor supuesto neto del bono supuesto."""
    if multiple < 0 or deposit <= 0 or bonus_pct <= 0 \
            or not 0.0 < edge < 1.0:
        raise ValueError("supuestos fuera de rango")
    bonus = deposit * bonus_pct
    base = deposit + bonus if on_deposit_plus_bonus \
        else bonus
    required = multiple * base
    cost = required * edge
    return {"multiple": multiple, "bonus": bonus,
            "required_turnover": required,
            "expected_cost": cost,
            "net_value": bonus - cost,
            "value_per_bonus_dollar":
                (bonus - cost) / bonus}


def analyze(multiple=WAGER_MULTIPLE, deposit=DEPOSIT,
            bonus_pct=BONUS_PCT, edge=HOUSE_EDGE):
    if multiple < 0 or deposit <= 0 or edge <= 0:
        raise ValueError("supuestos positivos")
    chosen = bonus_value(multiple, deposit, bonus_pct,
                         edge)
    bonus = deposit * bonus_pct
    return {"chosen": chosen,
            "deposit": deposit, "edge": edge,
            "breakeven_multiple": 1.0 / edge,
            "breakeven_multiple_deposit_plus_bonus":
                bonus / ((deposit + bonus) * edge),
            "breakeven_edge":
                1.0 / multiple if multiple else None,
            "ladder": [bonus_value(m, deposit, bonus_pct,
                                   edge)
                       for m in LADDER_MULTIPLES]}
