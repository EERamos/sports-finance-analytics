"""Derechos de datos para scouting (ola 49), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun feed supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
de los datos para apuestas (ola 48, latencia supuesta e
integridad supuesta, bruto supuesto que crece supuesto
20 % supuesto) y del feed oficial general (ola 47, 15 %
supuesto): el dato supuesto para scouting supuesto lo
compran supuestos pocos departamentos supuestos de
captacion supuestos, asi que el bruto supuesto inicial
supuesto es menor supuesto y crece supuesto mas lento
supuesto, pero la participacion supuesta negociada
supuesta es mayor supuesta. La eleccion supuesta sigue
siendo licencia supuesta unica hoy contra participacion
supuesta en un bruto supuesto creciente supuesto.

Titular con supuestos por defecto (licencia supuesta
$0,80 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,60 M supuestos, crecimiento supuesto 8 %
supuesto/ano supuesto, participacion supuesta 40 %
supuesta, plazo supuesto 4 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,85 M supuestos, $0,05 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 37,7 % supuesta; el bruto
supuesto inicial de equilibrio, $0,57 M supuestos. El
74,3 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 4
a 8 anos supuestos suma $0,79 M supuestos mas, casi otro
PV supuesto entero supuesto pese al crecimiento supuesto
lento supuesto. Declarado: crecimiento supuesto
constante, sin costos supuestos de captura supuesta ni
de limpieza supuesta del dato supuesto, sin impuestos
supuestos. Educacion, no consejo.
"""

UPFRONT = 0.80       # $M supuestos hoy
GROSS_YEAR1 = 0.60   # $M supuestos primer ano supuesto
GROWTH = 0.08        # crecimiento supuesto anual
SHARE = 0.40
DISCOUNT = 0.10
YEARS = 4
LADDER_YEARS = (1, 2, 4, 6, 8)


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
            "extension_4_to_8":
                share_pv(share, 8, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
