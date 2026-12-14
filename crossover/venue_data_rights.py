"""Derechos de datos del estadio / venue (ola 53).

ILUSTRATIVO ETIQUETADO: ningun estadio supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
de los datos de arbitraje/VAR (ola 52, decisiones
supuestas) y de los biometricos (ola 51, cuerpo supuesto
del atleta supuesto): el dato supuesto del venue supuesto
(conteos supuestos de acceso supuesto, flujos supuestos
de multitud supuesta, sensores supuestos de ambiente
supuesto, consumo supuesto por zona supuesta) lo compra
supuesto quien opera supuesto recintos supuestos, vende
supuesta publicidad supuesta local supuesta o planifica
supuesto transporte supuesto, con crecimiento supuesto
menor supuesto y plazo supuesto mas largo supuesto. La
eleccion supuesta sigue siendo licencia supuesta unica
hoy contra participacion supuesta en un bruto supuesto
creciente supuesto.

Titular con supuestos por defecto (licencia supuesta
$1,10 M supuestos hoy, bruto supuesto del primer ano
supuesto $1,00 M supuestos, crecimiento supuesto 8 %
supuesto/ano supuesto, participacion supuesta 20 %
supuesta, plazo supuesto 8 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $1,37 M supuestos, $0,27 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 16,1 % supuesta; el bruto
supuesto inicial de equilibrio, $0,81 M supuestos. El
86,7 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 8
a 10 anos supuestos suma $0,31 M supuestos mas.
Declarado: crecimiento supuesto constante, sin costos
supuestos de sensores supuestos ni de privacidad
supuesta, sin impuestos supuestos y sin regulacion
supuesta de datos supuestos personales supuestos
modelada supuesta. Educacion, no consejo.
"""

UPFRONT = 1.10       # $M supuestos hoy
GROSS_YEAR1 = 1.00   # $M supuestos primer ano supuesto
GROWTH = 0.08        # crecimiento supuesto anual
SHARE = 0.20
DISCOUNT = 0.10
YEARS = 8
LADDER_YEARS = (1, 3, 5, 8, 10)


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
            "extension_8_to_10":
                share_pv(share, 10, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
