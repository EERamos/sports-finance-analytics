"""Derechos de documental all-access (ola 42), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun club, plataforma ni
contrato real, sin consejo legal. Distinto de los
derechos de medios en paquete (ola 31) y del buyout de
imagen (ola 41, regalia supuesta que crece): el
documental supuesto cobra una cola supuesta que decae, el estreno supuesto concentra el ingreso supuesto y el
catalogo supuesto gotea. La eleccion supuesta: pago
unico supuesto hoy contra participacion supuesta en
ingresos brutos supuestos que caen cada ano supuesto.

Titular con supuestos por defecto (pago unico supuesto
$2,5 M supuestos hoy, ingreso bruto supuesto $8 M
supuestos el primer ano supuesto decayendo 25 %
supuesto anual supuesto, participacion supuesta 15 %
supuesta, plazo supuesto 5 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $2,92 M supuestos, $0,42 M
supuestos mas que el pago unico supuesto, a cambio de
cargar el riesgo supuesto de audiencia supuesta. La
participacion supuesta de equilibrio es 12,83 %
supuesta; el ingreso bruto supuesto de equilibrio del
primer ano supuesto es $6,84 M supuestos. La cola
supuesta pesa poco: extender el plazo supuesto de 5 a
10 anos supuestos solo suma $0,43 M supuestos de PV
supuesto. Declarado: decaimiento supuesto constante,
sin costos supuestos de produccion ni impuestos
supuestos. Educacion, no consejo.
"""

UPFRONT = 2.5      # $M supuestos hoy
GROSS_YEAR1 = 8.0  # $M supuestos primer ano supuesto
DECAY = 0.25
SHARE = 0.15
DISCOUNT = 0.10
YEARS = 5
LADDER_YEARS = (1, 3, 5, 8, 10)


def share_pv(share=SHARE, years=YEARS,
             gross_year1=GROSS_YEAR1, decay=DECAY,
             discount=DISCOUNT):
    if share <= 0 or gross_year1 <= 0 or years < 1 \
            or int(years) != years \
            or not 0.0 <= decay < 1.0:
        raise ValueError("supuestos positivos, anos enteros")
    return sum(gross_year1 * (1.0 - decay) ** (t - 1)
               * share / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS):
    if upfront <= 0 or share <= 0 or years < 1:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years)
    pv_gross = share_pv(1.0, years)
    return {"upfront": upfront, "share": share,
            "years": years, "pv_share": pv,
            "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_gross_year1":
                GROSS_YEAR1 * upfront / pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(share, y)}
                       for y in LADDER_YEARS]}
