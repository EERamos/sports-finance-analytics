"""Calendario parachute de derechos de medios (ola 33), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, club ni contrato
real; ninguna cifra real se afirma y los porcentajes son
supuestos del lector, no los de ninguna liga. La ola 20
valoró el estado de primera con un parachute de un año en
un DP; aquí se mira el CALENDARIO: qué pasa año a año si
el parachute supuesto decrece en tres años en vez de
cortar de golpe, y qué ventaja le da contra un club de
segunda sin parachute.

Modelo declarado: reparto de medios supuesto de primera
$100 M/año, segunda $10 M/año supuestos, parachute
supuesto 55/45/20 % del reparto de primera en los años
1-3 tras descender, descuento supuesto 8 %, nómina
supuesta $70 M con cláusula de descenso supuesta -40 %
(queda $42 M supuestos). Titular: el ingreso de medios
supuesto va $65/$55/$30 M y al cuarto año cae a $10 M
supuestos, el acantilado no desaparece, se reparte. El
PV supuesto del parachute es $105,4 M; la ventaja contra
el club de segunda supuesto es 6,5x/5,5x/3,0x, y la
cobertura de la nómina supuesta cae de 155 % a 71 % al
tercer año y 24 % al cuarto. Sin parachute el ingreso
caería de $100 M a $10 M supuestos (-90 % supuesto) en un
año. Límites: sin ascenso en el camino, sin deuda, sin
otros ingresos, porcentajes supuestos. Educación.
"""

TOP_SHARE = 100.0
SECOND_SHARE = 10.0
SCHEDULE = (0.55, 0.45, 0.20)
DISCOUNT = 0.08
WAGE = 70.0
WAGE_CUT = 0.40


def analyze(scale=1.0):
    """scale multiplica el calendario supuesto (1 = titular)."""
    if scale < 0:
        raise ValueError("escala supuesta >= 0")
    wage_after = WAGE * (1.0 - WAGE_CUT)
    years = []
    for i, pct in enumerate(SCHEDULE):
        parachute = TOP_SHARE * pct * scale
        income = SECOND_SHARE + parachute
        years.append({
            "year": i + 1, "pct": pct * scale,
            "parachute": parachute, "income": income,
            "advantage": income / SECOND_SHARE,
            "wage_coverage": income / wage_after,
            "pv": parachute / (1.0 + DISCOUNT) ** (i + 1)})
    pv = sum(y["pv"] for y in years)
    return {
        "scale": scale, "top_share": TOP_SHARE,
        "second_share": SECOND_SHARE, "discount": DISCOUNT,
        "wage": WAGE, "wage_cut": WAGE_CUT,
        "wage_after": wage_after, "years": years,
        "pv_parachute": pv,
        "year4_income": SECOND_SHARE,
        "year4_coverage": SECOND_SHARE / wage_after,
        "cliff_no_parachute_pct": SECOND_SHARE / TOP_SHARE - 1.0,
        "cliff_year4_pct": SECOND_SHARE / years[-1]["income"]
        - 1.0 if years[-1]["income"] else 0.0,
        "ladder": [{"scale": x,
                    "pv_parachute": sum(
                        TOP_SHARE * p * x
                        / (1.0 + DISCOUNT) ** (i + 1)
                        for i, p in enumerate(SCHEDULE))}
                   for x in (0.0, 0.5, 1.0, 1.5)],
    }
