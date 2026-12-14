"""Derechos de archivo audiovisual (ola 45), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun archivo, liga, comprador
ni contrato real, sin consejo legal. Distinto de radio
(ola 44, inventario supuesto perecedero que erosiona),
podcast (ola 43, crece) y documental (ola 42, decae
tras el estreno supuesto): el archivo supuesto es una
cola supuesta larga y lenta, clips supuestos que se
revenden supuesto a supuesto ano supuesto durante un
plazo supuesto largo. La eleccion supuesta es licencia
supuesta unica hoy contra participacion supuesta en esa
cola supuesta, y gran parte del valor supuesto vive
lejos, donde el descuento supuesto muerde.

Titular con supuestos por defecto (licencia supuesta
$1,0 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,60 M supuestos, decaimiento supuesto 5 %
supuesto/ano supuesto, participacion supuesta 50 %
supuesta, plazo supuesto 10 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $1,54 M supuestos, $0,54 M
supuestos sobre la licencia supuesta, cargando el
riesgo supuesto de la cola supuesta. La participacion
supuesta de equilibrio es 32,5 % supuesta; el bruto
supuesto inicial de equilibrio, $0,39 M supuestos. Casi
un tercio supuesto (32,5 % supuesto) del PV supuesto llega despues del
ano supuesto 5. Declarado: decaimiento supuesto
constante, sin costos supuestos de digitalizacion ni
impuestos supuestos. Educacion, no consejo.
"""

UPFRONT = 1.0         # $M supuestos hoy
GROSS_YEAR1 = 0.60    # $M supuestos primer ano supuesto
DECAY = 0.05          # decaimiento supuesto anual
SHARE = 0.50
DISCOUNT = 0.10
YEARS = 10
LADDER_YEARS = (3, 5, 10, 15, 20)


def share_pv(share=SHARE, years=YEARS,
             gross_year1=GROSS_YEAR1, decay=DECAY,
             discount=DISCOUNT):
    if share <= 0 or years < 1 or int(years) != years \
            or gross_year1 <= 0 \
            or not 0.0 <= decay < 1.0 or discount < 0:
        raise ValueError("supuestos positivos, anos enteros")
    return sum(gross_year1 * (1.0 - decay) ** (t - 1)
               * share / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS,
            gross_year1=GROSS_YEAR1):
    if upfront <= 0 or share <= 0 or years < 1 \
            or gross_year1 <= 0:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years, gross_year1)
    pv_gross = share_pv(1.0, years, gross_year1)
    pv_first5 = share_pv(share, min(5, years),
                         gross_year1)
    return {"upfront": upfront, "share": share,
            "years": years, "gross_year1": gross_year1,
            "pv_share": pv, "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_gross_year1":
                gross_year1 * upfront / pv,
            "tail_share_after_year5":
                (pv - pv_first5) / pv if pv else 0.0,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
