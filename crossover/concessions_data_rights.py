"""Derechos de datos de concesiones / comida y bebida
(ola 56).

ILUSTRATIVO ETIQUETADO: ningun club supuesto, liga,
operador supuesto de concesiones supuestas, comprador ni
contrato real, sin consejo legal. Distinto de los datos
supuestos de boleteria supuesta (ola 55, compra supuesta
de boletos supuestos) y de los de aficionados supuestos
(ola 54): el dato supuesto de concesiones supuestas (que
supuesto se compro supuesto, en que minuto supuesto, en
que puesto supuesto, con que espera supuesta) lo compra
supuesto quien pone supuesto precio supuesto dinamico
supuesto de comida supuesta, surte supuestos puestos
supuestos o vende supuesta publicidad supuesta en el
descanso supuesto, con crecimiento supuesto atado
supuesto al gasto supuesto por aficionado supuesto y
plazo supuesto corto supuesto porque el operador
supuesto rota supuesto. La eleccion supuesta sigue
siendo licencia supuesta unica hoy contra participacion
supuesta en un bruto supuesto creciente supuesto, y
aqui la participacion supuesta pierde supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,52 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,48 M supuestos, crecimiento supuesto 11 %
supuesto/ano supuesto, participacion supuesta 20 %
supuesta, plazo supuesto 5 anos supuestos, descuento
supuesto 10 % supuesto): el PV supuesto de la
participacion supuesta es $0,44 M supuestos, $0,08 M
supuestos bajo supuesto la licencia supuesta. La
participacion supuesta de equilibrio es 23,4 % supuesta,
sobre la supuesta pactada supuesta; el bruto supuesto
inicial de equilibrio, $0,56 M supuestos. El 80,4 %
supuesto del PV supuesto llega despues del ano supuesto
1, y extender supuesto el plazo supuesto de 5 a 7 anos
supuestos suma $0,18 M supuestos mas y voltea supuesta la
cuenta supuesta. Declarado: crecimiento supuesto
constante, sin costos supuestos de consentimiento
supuesto, privacidad supuesta ni punto supuesto de venta
supuesto, sin impuestos supuestos y sin regulacion
supuesta de datos supuestos de pago supuestos modelada
supuesta. Educacion, no consejo.
"""

UPFRONT = 0.52       # $M supuestos hoy
GROSS_YEAR1 = 0.48   # $M supuestos primer ano supuesto
GROWTH = 0.11        # crecimiento supuesto anual
SHARE = 0.20
DISCOUNT = 0.10
YEARS = 5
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
            "extension_5_to_7":
                share_pv(share, 7, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
