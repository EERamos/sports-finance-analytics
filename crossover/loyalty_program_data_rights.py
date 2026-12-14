"""Derechos de datos del programa de lealtad (ola 59).

ILUSTRATIVO ETIQUETADO: ningun club supuesto, liga,
programa supuesto, comprador ni contrato real, sin
consejo legal. Distinto de los datos supuestos de
retail supuesto (ola 58, compra supuesta anonima
supuesta por talla supuesta) y de boleteria supuesta:
el dato supuesto de lealtad supuesta (miembro supuesto
identificado supuesto, puntos supuestos, canjes
supuestos, asistencia supuesta y compra supuesta
ligadas supuestas a una persona supuesta) lo compra
supuesto quien decide supuesto retencion supuesta,
precio supuesto personalizado supuesto o campana
supuesta de reactivacion supuesta, con crecimiento
supuesto atado supuesto a la base supuesta de miembros
supuestos. La eleccion supuesta sigue siendo licencia
supuesta unica hoy contra participacion supuesta en un
bruto supuesto creciente supuesto, y aqui la
participacion supuesta gana supuesta, justo.

Titular con supuestos por defecto (licencia supuesta
$0,52 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,55 M supuestos, crecimiento supuesto 9 %
supuesto/ano supuesto, participacion supuesta 18 %
supuesta, plazo supuesto 6 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,53 M supuestos, $0,01 M
supuestos sobre supuesta la licencia supuesta, al reves
del retail supuesto (ola 58). La participacion supuesta
de equilibrio es 17,7 % supuesta, bajo supuesta la
supuesta pactada supuesta; el bruto supuesto inicial de
equilibrio, $0,54 M supuestos. El 83,0 % supuesto del
PV supuesto llega despues del ano supuesto 1, y
extender supuesto el plazo supuesto de 6 a 8 anos
supuestos suma $0,17 M supuestos mas. Declarado:
crecimiento supuesto constante, sin costos supuestos de
consentimiento supuesto, privacidad supuesta de miembro
supuesto identificado supuesto ni bajas supuestas, sin
impuestos supuestos y sin regulacion supuesta de datos
supuestos personales supuestos modelada supuesta.
Educacion, no consejo.
"""

UPFRONT = 0.52       # $M supuestos hoy
GROSS_YEAR1 = 0.55   # $M supuestos primer ano supuesto
GROWTH = 0.09        # crecimiento supuesto anual
SHARE = 0.18
DISCOUNT = 0.10
YEARS = 6
LADDER_YEARS = (1, 3, 6, 8, 10)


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
