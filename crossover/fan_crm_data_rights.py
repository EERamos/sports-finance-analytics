"""Derechos de datos de aficionados / CRM (ola 54).

ILUSTRATIVO ETIQUETADO: ningun club supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
de los datos del estadio (ola 53, flujos supuestos del
recinto supuesto) y de los biometricos (ola 51): el dato
supuesto de aficionado supuesto (identidad supuesta de
primera parte supuesta, boletos supuestos, merch
supuesto, app supuesta, consentimiento supuesto) lo
compra supuesto quien vende supuesto patrocinio
supuesto segmentado supuesto o activa supuesto
audiencias supuestas, con crecimiento supuesto de
registro supuesto y plazo supuesto medio supuesto. La
eleccion supuesta sigue siendo licencia supuesta unica
hoy contra participacion supuesta en un bruto supuesto
creciente supuesto, y aqui la cuenta supuesta sale
supuesta justa supuesta, no holgada supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,85 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,65 M supuestos, crecimiento supuesto 12 %
supuesto/ano supuesto, participacion supuesta 20 %
supuesta, plazo supuesto 7 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,87 M supuestos, solo
$0,02 M supuestos sobre la licencia supuesta. La
participacion supuesta de equilibrio es 19,5 %
supuesta, casi la supuesta pactada supuesta; el bruto
supuesto inicial de equilibrio, $0,63 M supuestos. El
86,5 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 7
a 9 anos supuestos suma $0,27 M supuestos mas.
Declarado: crecimiento supuesto constante, sin costos
supuestos de consentimiento supuesto, privacidad
supuesta ni baja supuesta de registros supuestos, sin
impuestos supuestos y sin regulacion supuesta de datos
supuestos personales supuestos modelada supuesta.
Educacion, no consejo.
"""

UPFRONT = 0.85       # $M supuestos hoy
GROSS_YEAR1 = 0.65   # $M supuestos primer ano supuesto
GROWTH = 0.12        # crecimiento supuesto anual
SHARE = 0.20
DISCOUNT = 0.10
YEARS = 7
LADDER_YEARS = (1, 3, 5, 7, 9)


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
            "extension_7_to_9":
                share_pv(share, 9, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
