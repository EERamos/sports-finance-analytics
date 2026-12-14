"""Derechos de datos de voluntarios / volunteer data (ola 63).

ILUSTRATIVO ETIQUETADO: ningun voluntario supuesto,
club, liga, comprador ni contrato real, sin consejo
legal. Distinto de los datos supuestos comunitarios
supuestos (ola 62, comunidad supuesta amplia supuesta)
y de los datos supuestos juveniles supuestos (ola 61,
menores supuestos): el dato supuesto de voluntarios
supuestos (turnos supuestos, asistencia supuesta,
formacion supuesta, encuestas supuestas) es de un
colectivo supuesto identificado supuesto y cercano
supuesto al club supuesto, asi que la adhesion
supuesta declarada supuesta, opt-in supuesto
individual supuesto, revocable supuesto, es mayor
supuesta que la comunitaria supuesta y recorta supuesto
el bruto supuesto vendible supuesto antes de cualquier
participacion supuesta. La adhesion supuesta es un
supuesto declarado supuesto del modelo supuesto, no una
afirmacion supuesta legal supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,18 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,42 M supuestos, adhesion supuesta declarada
supuesta 66 % supuesto del bruto supuesto, crecimiento
supuesto 7 % supuesto/ano supuesto, participacion
supuesta 13 % supuesta, plazo supuesto 6 anos
supuestos, descuento supuesto 10 % supuesto): el PV
supuesto de la participacion supuesta es $0,18 M
supuestos, $0,00 M supuestos sobre supuesta la
licencia supuesta, justo supuesto. Sin el recorte
supuesto de adhesion supuesta seria $0,28 M
supuestos: la adhesion supuesta cuesta supuesto
$0,09 M supuestos de PV supuesto sin voltear
supuesto el titular supuesto. La participacion
supuesta de equilibrio es 12,7 % supuesta y la
adhesion supuesta de equilibrio 64,7 % supuesto,
bajo supuesto el supuesto declarado supuesto; el
82,2 % supuesto del PV supuesto llega despues del
ano supuesto 1, y extender supuesto el plazo supuesto
de 6 a 8 anos supuestos suma $0,05 M supuestos mas.
Declarado: crecimiento supuesto constante, adhesion
supuesta constante supuesta y sin revocaciones
supuestas, sin costos supuestos de gestion supuesta de
voluntarios supuestos, sin impuestos supuestos y sin
regulacion supuesta de datos supuestos modelada
supuesta. Educacion, no consejo.
"""

UPFRONT = 0.18       # $M supuestos hoy
GROSS_YEAR1 = 0.42   # $M supuestos primer ano supuesto
OPT_IN = 0.66        # adhesion supuesta declarada
GROWTH = 0.07        # crecimiento supuesto anual
SHARE = 0.13
DISCOUNT = 0.10
YEARS = 6
LADDER_YEARS = (1, 2, 4, 6, 8, 10)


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
            "extension_6_to_8":
                share_pv(share, 8, gross_year1,
                         opt_in=opt_in) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1,
                            opt_in=opt_in)}
                       for y in LADDER_YEARS]}
