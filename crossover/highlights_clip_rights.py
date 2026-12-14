"""Derechos de clips de highlights (ola 46), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun clip supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
del archivo audiovisual (ola 45, cola supuesta larga y
lenta): el highlight supuesto es perecedero supuesto, vale supuesto hoy supuesto y decae supuesto rapido
supuesto cuando el partido supuesto deja de ser noticia
supuesta. La eleccion supuesta es licencia supuesta
unica hoy contra participacion supuesta en un bruto
supuesto que se apaga supuesto en pocos anos supuestos.

Titular con supuestos por defecto (licencia supuesta
$0,50 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,90 M supuestos, decaimiento supuesto 40 %
supuesto/ano supuesto, participacion supuesta 50 %
supuesta, plazo supuesto 3 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,75 M supuestos, $0,25 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 33,2 % supuesta; el bruto
supuesto inicial de equilibrio, $0,60 M supuestos. El
45,7 % supuesto del PV supuesto llega despues del ano
supuesto 1, pero extender supuesto el plazo supuesto
de 3 a 10 anos supuestos solo suma $0,14 M supuestos:
la cola supuesta ya murio supuesta. Declarado:
decaimiento supuesto constante, sin costos supuestos
de produccion ni impuestos supuestos. Educacion, no
consejo.
"""

UPFRONT = 0.50        # $M supuestos hoy
GROSS_YEAR1 = 0.90    # $M supuestos primer ano supuesto
DECAY = 0.40          # decaimiento supuesto anual
SHARE = 0.50
DISCOUNT = 0.10
YEARS = 3
LADDER_YEARS = (1, 2, 3, 5, 10)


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
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
