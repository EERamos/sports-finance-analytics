"""Derechos de datos del museo / museum data (ola 60).

ILUSTRATIVO ETIQUETADO: ningun museo supuesto, club,
liga, comprador ni contrato real, sin consejo legal.
Distinto de los datos supuestos de lealtad supuesta
(ola 59, miembro supuesto identificado supuesto): el
dato supuesto de museo supuesto (visita supuesta,
boleto supuesto del tour supuesto, tiempo supuesto
ante cada vitrina supuesta, compra supuesta de tienda
supuesta) lo compra supuesto quien decide supuesto
exposicion supuesta, precio supuesto de entrada
supuesta o patrocinio supuesto de sala supuesta, con
crecimiento supuesto atado supuesto al flujo supuesto
de visitantes supuestos. La eleccion supuesta sigue
siendo licencia supuesta unica hoy contra participacion
supuesta en un bruto supuesto creciente supuesto, y
aqui la participacion supuesta pierde supuesta, al
reves de la lealtad supuesta (ola 59).

Titular con supuestos por defecto (licencia supuesta
$0,40 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,48 M supuestos, crecimiento supuesto 7 %
supuesto/ano supuesto, participacion supuesta 18 %
supuesta, plazo supuesto 5 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,37 M supuestos, $0,03 M
supuestos bajo supuesta la licencia supuesta. La
participacion supuesta de equilibrio es 19,4 %
supuesta, sobre supuesta la supuesta pactada supuesta;
el bruto supuesto inicial de equilibrio, $0,52 M
supuestos. El 78,9 % supuesto del PV supuesto llega
despues del ano supuesto 1, y extender supuesto el
plazo supuesto de 5 a 7 anos supuestos suma $0,13 M
supuestos mas y voltea supuesto el signo supuesto.
Declarado: crecimiento supuesto constante, sin costos
supuestos de consentimiento supuesto, privacidad
supuesta de visitante supuesto ni conservacion
supuesta, sin impuestos supuestos y sin regulacion
supuesta de datos supuestos personales supuestos
modelada supuesta. Educacion, no consejo.
"""

UPFRONT = 0.40       # $M supuestos hoy
GROSS_YEAR1 = 0.48   # $M supuestos primer ano supuesto
GROWTH = 0.07        # crecimiento supuesto anual
SHARE = 0.18
DISCOUNT = 0.10
YEARS = 5
LADDER_YEARS = (1, 3, 5, 7, 10)


def share_pv(share=SHARE, years=YEARS,
             gross_year1=GROSS_YEAR1, growth=GROWTH,
             discount=DISCOUNT):
    if share <= 0 or years < 1 or int(years) != years \
            or gross_year1 <= 0 \
            or growth <= -1.0 or discount < 0:
        raise ValueError("supuestos positivos, anos enteros")
    return sum(gross_year1 * (1.0 + growth) ** (t - 1)
               * share / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS,
            gross_year1=GROSS_YEAR1):
    if upfront <= 0 or share <= 0 or years < 1 \
            or gross_year1 <= 0:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years, gross_year1)
    pv_gross = share_pv(1.0, years, gross_year1)
    pv_first1 = share_pv(share, 1, gross_year1)
    return {"upfront": upfront, "share": share,
            "years": years, "gross_year1": gross_year1,
            "pv_share": pv, "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_gross_year1":
                gross_year1 * upfront / pv,
            "tail_share_after_year1":
                (pv - pv_first1) / pv if pv else 0.0,
            "extension_5_to_7":
                share_pv(share, 7, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
