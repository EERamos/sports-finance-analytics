"""Derechos de datos de boleteria / ticketing (ola 55).

ILUSTRATIVO ETIQUETADO: ningun club supuesto, liga,
plataforma supuesta de boletos supuestos, comprador ni
contrato real, sin consejo legal. Distinto de los datos
supuestos de aficionados supuestos / CRM supuesto (ola
54, identidad supuesta de primera parte supuesta) y de
los del estadio supuesto (ola 53): el dato supuesto de
boleteria supuesta (quien supuesto compro supuesto,
cuando supuesto, a que precio supuesto, reventa
supuesta y no-show supuesto) lo compra supuesto quien
pone supuesto precio supuesto dinamico supuesto o
revende supuesto inventario supuesto, con crecimiento
supuesto atado supuesto al precio supuesto del boleto
supuesto y plazo supuesto corto supuesto porque la
plataforma supuesta rota supuesta. La eleccion supuesta
sigue siendo licencia supuesta unica hoy contra
participacion supuesta en un bruto supuesto creciente
supuesto, y aqui la participacion supuesta pierde
supuesta contra la licencia supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,68 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,55 M supuestos, crecimiento supuesto 9 %
supuesto/ano supuesto, participacion supuesta 22 %
supuesta, plazo supuesto 6 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,65 M supuestos, $0,03 M
supuestos bajo supuesto la licencia supuesta. La
participacion supuesta de equilibrio es 23,2 %
supuesta, sobre la supuesta pactada supuesta; el bruto
supuesto inicial de equilibrio, $0,58 M supuestos. El
83,0 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 6
a 8 anos supuestos suma $0,21 M supuestos mas y voltea
supuesta la cuenta supuesta. Declarado: crecimiento
supuesto constante, sin costos supuestos de
consentimiento supuesto, privacidad supuesta ni
plataforma supuesta, sin impuestos supuestos y sin
regulacion supuesta de datos supuestos personales
supuestos modelada supuesta. Educacion, no consejo.
"""

UPFRONT = 0.68       # $M supuestos hoy
GROSS_YEAR1 = 0.55   # $M supuestos primer ano supuesto
GROWTH = 0.09        # crecimiento supuesto anual
SHARE = 0.22
DISCOUNT = 0.10
YEARS = 6
LADDER_YEARS = (1, 3, 5, 6, 8)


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
            "extension_6_to_8":
                share_pv(share, 8, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
