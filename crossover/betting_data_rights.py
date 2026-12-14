"""Derechos de datos para apuestas (ola 48), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun feed supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
del feed oficial general (ola 47, bruto supuesto que
crece supuesto 15 % supuesto): el feed supuesto para
apuestas supuesto vende supuesta latencia supuesta e
integridad supuesta a casas supuestas, asi que el bruto
supuesto crece supuesto mas rapido supuesto pero la
participacion supuesta negociada supuesta es menor
supuesta y el plazo supuesto mas largo supuesto. La
eleccion supuesta sigue siendo licencia supuesta unica
hoy contra participacion supuesta en un bruto supuesto
creciente supuesto.

Titular con supuestos por defecto (licencia supuesta
$2,00 M supuestos hoy, bruto supuesto del primer ano
supuesto $1,50 M supuestos, crecimiento supuesto 20 %
supuesto/ano supuesto, participacion supuesta 35 %
supuesta, plazo supuesto 5 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $2,86 M supuestos, $0,86 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 24,5 % supuesta; el bruto
supuesto inicial de equilibrio, $1,05 M supuestos. El
83,3 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 5
a 10 anos supuestos suma $4,42 M supuestos mas: la cola
supuesta crece supuesto porque el crecimiento supuesto
supera al descuento supuesto. Declarado: crecimiento
supuesto constante, sin niveles supuestos de latencia
supuesta, sin costos supuestos de integridad supuesta,
sin costos supuestos ni impuestos supuestos.
Educacion, no consejo.
"""

UPFRONT = 2.00       # $M supuestos hoy
GROSS_YEAR1 = 1.50   # $M supuestos primer ano supuesto
GROWTH = 0.20        # crecimiento supuesto anual
SHARE = 0.35
DISCOUNT = 0.10
YEARS = 5
LADDER_YEARS = (1, 2, 5, 8, 10)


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
