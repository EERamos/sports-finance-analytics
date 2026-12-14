"""Derechos de datos de rendimiento (ola 50), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun feed supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
de los datos para scouting (ola 49, captacion supuesta,
bruto supuesto que crece supuesto 8 % supuesto) y de
los datos para apuestas (ola 48, latencia supuesta,
20 % supuesto): el dato supuesto de rendimiento
supuesto (carga supuesta, tracking supuesto, wearable
supuesto) lo compran supuestos equipos supuestos,
medios supuestos y plataformas supuestas de salud
supuesta, con bruto supuesto intermedio supuesto y
crecimiento supuesto intermedio supuesto. La eleccion
supuesta sigue siendo licencia supuesta unica hoy
contra participacion supuesta en un bruto supuesto
creciente supuesto.

Titular con supuestos por defecto (licencia supuesta
$1,20 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,90 M supuestos, crecimiento supuesto 12 %
supuesto/ano supuesto, participacion supuesta 35 %
supuesta, plazo supuesto 5 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $1,48 M supuestos, $0,28 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 28,3 % supuesta; el bruto
supuesto inicial de equilibrio, $0,73 M supuestos. El
80,7 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 5
a 10 anos supuestos suma $1,62 M supuestos mas, mas que
otro PV supuesto entero supuesto. Declarado:
crecimiento supuesto constante, sin costos supuestos de
captura supuesta ni de limpieza supuesta del dato
supuesto, sin impuestos supuestos ni consentimiento
supuesto del atleta supuesto modelado supuesto.
Educacion, no consejo.
"""

UPFRONT = 1.20       # $M supuestos hoy
GROSS_YEAR1 = 0.90   # $M supuestos primer ano supuesto
GROWTH = 0.12        # crecimiento supuesto anual
SHARE = 0.35
DISCOUNT = 0.10
YEARS = 5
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
            "extension_5_to_10":
                share_pv(share, 10, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
