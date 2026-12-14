"""Buyout de derechos de imagen (ola 41), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun atleta, marca ni contrato
real, sin consejo legal. Distinto del endorsement como
opcion (ola 10, base supuesta + bono call supuesto +
renovacion supuesta): aqui la eleccion supuesta es seca, un pago unico supuesto hoy (buyout supuesto) contra una
regalia supuesta anual supuesta que crece y puede
cortarse. La pregunta supuesta es a que regalia supuesta
o a que plazo supuesto empatan.

Titular con supuestos por defecto (buyout supuesto
$5 M supuestos hoy, regalia supuesta $0,60 M
supuestos/ano supuesto creciendo 4 % supuesto, plazo
supuesto 15 anos supuestos, descuento supuesto 8 %
supuesto, hazard supuesto 2 % supuesto): el PV supuesto
de la regalia supuesta es $5,73 M supuestos, el buyout
supuesto paga $0,73 M supuestos menos que la regalia
supuesta en valor presente supuesto, a cambio de
certidumbre supuesta. La regalia supuesta de equilibrio
es $0,52 M supuestos/ano supuesto; con la regalia
supuesta dada el buyout supuesto solo gana si el plazo
supuesto es de 12 anos supuestos o menos (a 13 anos
supuestos la regalia supuesta ya vale $5,22 M
supuestos). Sin hazard supuesto la regalia supuesta
vale $6,48 M supuestos: el riesgo de corte supuesto
resta $0,75 M supuestos. Declarado: crecimiento
supuesto e hazard supuesto constantes, sin impuestos
supuestos. Educacion, no consejo.
"""

BUYOUT = 5.0       # $M supuestos hoy
ROYALTY = 0.60     # $M supuestos primer ano supuesto
GROWTH = 0.04
DISCOUNT = 0.08
YEARS = 15
HAZARD = 0.02
LADDER_YEARS = (5, 10, 15, 20, 30)


def royalty_pv(royalty=ROYALTY, years=YEARS,
               growth=GROWTH, discount=DISCOUNT,
               hazard=HAZARD):
    if royalty <= 0 or years < 1 or int(years) != years \
            or not 0.0 <= hazard < 1.0:
        raise ValueError("supuestos positivos, anos enteros")
    return sum(royalty * (1.0 + growth) ** (t - 1)
               * (1.0 - hazard) ** (t - 1)
               / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(buyout=BUYOUT, royalty=ROYALTY, years=YEARS):
    if buyout <= 0 or royalty <= 0 or years < 1:
        raise ValueError("supuestos positivos")
    pv = royalty_pv(royalty, years)
    unit = royalty_pv(1.0, years)
    breakeven_years = None
    for y in range(1, 61):
        if royalty_pv(royalty, y) >= buyout:
            breakeven_years = y
            break
    return {"buyout": buyout, "royalty": royalty,
            "years": years, "pv_royalty": pv,
            "pv_no_hazard": royalty_pv(royalty, years,
                                       hazard=0.0),
            "gap": pv - buyout,
            "breakeven_royalty": buyout / unit,
            "breakeven_years": breakeven_years,
            "ladder": [{"years": y,
                        "pv_royalty": royalty_pv(royalty, y)}
                       for y in LADDER_YEARS]}
