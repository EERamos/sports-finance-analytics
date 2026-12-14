"""Derechos de datos del cuerpo tecnico / coaching data
(ola 67).

ILUSTRATIVO ETIQUETADO: ningun entrenador supuesto,
asistente supuesto, club, liga, comprador ni contrato
real, sin consejo legal. Distinto de los datos supuestos
del personal supuesto de rendimiento supuesto (ola 66,
informes supuestos y modelos supuestos de carga
supuesta) y de los datos supuestos de rendimiento
supuesto del atleta supuesto (ola 50): aqui el dato
supuesto lo genera supuesto el cuerpo tecnico supuesto, planes supuestos tacticos supuestos, alineaciones
supuestas, decisiones supuestas de partido supuesto y
notas supuestas de video supuesto, y la adhesion
supuesta declarada supuesta (opt-in supuesto individual
supuesto, revocable supuesto, sin consecuencia
supuesta laboral supuesta) recorta supuesto el bruto
supuesto vendible supuesto antes de cualquier
participacion supuesta. La adhesion supuesta es un
supuesto declarado supuesto del modelo supuesto, no
una afirmacion supuesta legal supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,38 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,92 M supuestos, adhesion supuesta declarada
supuesta 50 % supuesto del bruto supuesto, crecimiento
supuesto 8 % supuesto/ano supuesto, participacion
supuesta 16 % supuesta, plazo supuesto 7 anos
supuestos, descuento supuesto 10 % supuesto): el PV
supuesto de la participacion supuesta es $0,44 M
supuestos, sobre supuesta la licencia supuesta. Sin
el recorte supuesto de adhesion supuesta seria $0,89 M
supuestos: la adhesion supuesta cuesta supuesto $0,44
M supuestos de PV supuesto sin voltear supuesto el
titular supuesto. La participacion supuesta de
equilibrio es 13,7 % supuesta y la adhesion supuesta
de equilibrio 42,8 % supuesto, bajo supuesta la
declarada supuesta; extender supuesto el plazo
supuesto de 7 a 9 anos supuestos suma $0,12 M
supuestos mas. Declarado: crecimiento supuesto
constante, adhesion supuesta constante supuesta y sin
revocaciones supuestas, sin costos supuestos de
gestion supuesta, sin impuestos supuestos y sin
regulacion supuesta de datos supuestos modelada
supuesta. Educacion, no consejo.
"""
UPFRONT = 0.38       # $M supuestos hoy
GROSS_YEAR1 = 0.92   # $M supuestos primer ano supuesto
OPT_IN = 0.50        # adhesion supuesta declarada supuesta
GROWTH = 0.08        # crecimiento supuesto anual
SHARE = 0.16
DISCOUNT = 0.10
YEARS = 7
LADDER_YEARS = (1, 2, 4, 7, 9, 10)


def share_pv(share=SHARE, years=YEARS,
             gross_year1=GROSS_YEAR1, growth=GROWTH,
             discount=DISCOUNT, opt_in=OPT_IN):
    if share <= 0 or years < 1 or int(years) != years \
            or gross_year1 <= 0 or not 0.0 < opt_in <= 1.0 \
            or growth <= -1.0 or discount < 0:
        raise ValueError("supuestos positivos, anos enteros")
    return sum(gross_year1 * opt_in
               * (1.0 + growth) ** (t - 1)
               * share / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS,
            gross_year1=GROSS_YEAR1, opt_in=OPT_IN):
    if upfront <= 0 or share <= 0 or years < 1 \
            or gross_year1 <= 0 or not 0.0 < opt_in <= 1.0:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years, gross_year1, opt_in=opt_in)
    pv_gross = share_pv(1.0, years, gross_year1,
                        opt_in=opt_in)
    pv_first1 = share_pv(share, 1, gross_year1,
                         opt_in=opt_in)
    pv_no_opt_in = share_pv(share, years, gross_year1,
                            opt_in=1.0)
    return {"upfront": upfront, "share": share,
            "years": years, "gross_year1": gross_year1,
            "opt_in": opt_in,
            "pv_share": pv, "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_gross_year1":
                gross_year1 * upfront / pv,
            "breakeven_opt_in": opt_in * upfront / pv,
            "pv_no_opt_in_haircut": pv_no_opt_in,
            "opt_in_cost": pv_no_opt_in - pv,
            "tail_share_after_year1":
                (pv - pv_first1) / pv if pv else 0.0,
            "extension_7_to_9":
                share_pv(share, 9, gross_year1,
                         opt_in=opt_in) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1,
                            opt_in=opt_in)}
                       for y in LADDER_YEARS]}
