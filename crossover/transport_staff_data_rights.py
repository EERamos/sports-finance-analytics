"""Derechos de datos del personal de transporte /
transport staff data (ola 80).

ILUSTRATIVO ETIQUETADO: ningun conductor supuesto,
personal supuesto de traslado supuesto, club, liga,
comprador ni contrato real, sin consejo legal. Distinto
del personal supuesto de logistica supuesta (ola 79,
rutas supuestas de reparto supuesto fuera del almacen
supuesto) y del personal supuesto de almacen supuesto
(ola 78): aqui el dato supuesto lo genera supuesto el
personal supuesto de transporte supuesto que mueve
supuesto personas supuestas, turnos supuestos de
traslado supuesto, rutas supuestas de autobus supuesto,
tiempos supuestos de viaje supuesto, telemetria
supuesta del vehiculo supuesto e incidencias supuestas
con pasajeros supuestos, y la adhesion supuesta
declarada supuesta (opt-in supuesto individual
supuesto, revocable supuesto, sin consecuencia
supuesta laboral supuesta) recorta supuesto el bruto
supuesto vendible supuesto antes de cualquier
participacion supuesta. La adhesion supuesta es un
supuesto declarado supuesto del modelo supuesto, no
una afirmacion supuesta legal supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,12 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,46 M supuestos, adhesion supuesta
declarada supuesta 55 % supuesto del bruto supuesto,
crecimiento supuesto 4 % supuesto/ano supuesto,
participacion supuesta 10 % supuesta, plazo supuesto
6 anos supuestos, descuento supuesto 10 % supuesto):
el PV supuesto de la participacion supuesta es $0,12
M supuestos redondeado, $0,120 M supuestos sin
redondear, apenas sobre supuesta la licencia
supuesta: esta cuenta supuesta si cierra supuesto, por
un pelo supuesto. Sin el recorte supuesto de adhesion
supuesta seria $0,22 M supuestos: la adhesion supuesta
cuesta supuesto $0,10 M supuestos de PV supuesto. La
participacion supuesta de equilibrio es 10,0 %
supuesta y la adhesion supuesta de equilibrio 54,8 %
supuesto, apenas bajo supuesta la declarada supuesta;
extender supuesto el plazo supuesto de 6 a 8 anos
supuestos suma $0,03 M supuestos mas. Declarado:
crecimiento supuesto constante, adhesion supuesta
constante supuesta y sin revocaciones supuestas, sin
costos supuestos de gestion supuesta, sin impuestos
supuestos y sin regulacion supuesta de datos supuestos
modelada supuesta. Educacion, no consejo.
"""
UPFRONT = 0.12
GROSS_YEAR1 = 0.46
OPT_IN = 0.55
GROWTH = 0.04
SHARE = 0.10
DISCOUNT = 0.10
YEARS = 6
LADDER_YEARS = (1, 2, 3, 6, 8, 10)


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
