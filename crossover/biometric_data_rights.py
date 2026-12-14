"""Derechos de datos biometricos / wearable (ola 51), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun sensor supuesto, liga,
comprador ni contrato real, sin consejo legal. Distinto
de los datos de rendimiento (ola 50, carga supuesta y
tracking supuesto, bruto supuesto que crece supuesto
12 % supuesto): el dato supuesto biometrico supuesto
(frecuencia supuesta cardiaca supuesta, variabilidad
supuesta, sueno supuesto) es dato supuesto del cuerpo
supuesto del atleta supuesto, con compradores supuestos
de salud supuesta y seguros supuestos, crecimiento
supuesto mayor supuesto y descuento supuesto mayor
supuesto por el riesgo supuesto de consentimiento
supuesto y regulacion supuesta, ninguno modelado
supuesto aqui, solo declarado. La eleccion supuesta sigue
siendo licencia supuesta unica hoy contra participacion
supuesta en un bruto supuesto creciente supuesto.

Titular con supuestos por defecto (licencia supuesta
$0,70 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,50 M supuestos, crecimiento supuesto 15 %
supuesto/ano supuesto, participacion supuesta 30 %
supuesta, plazo supuesto 6 anos supuestos, descuento
supuesto 12 % supuesto): el PV supuesto de la
participacion supuesta es $0,86 M supuestos, $0,16 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 24,4 % supuesta; el bruto
supuesto inicial de equilibrio, $0,41 M supuestos. El
84,4 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 6
a 10 anos supuestos suma $0,65 M supuestos mas.
Declarado: crecimiento supuesto constante, sin costos
supuestos de captura supuesta ni de limpieza supuesta,
sin impuestos supuestos y sin consentimiento supuesto
del atleta supuesto ni regulacion supuesta modelados
supuestos. Educacion, no consejo.
"""

UPFRONT = 0.70       # $M supuestos hoy
GROSS_YEAR1 = 0.50   # $M supuestos primer ano supuesto
GROWTH = 0.15        # crecimiento supuesto anual
SHARE = 0.30
DISCOUNT = 0.12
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
            "extension_6_to_10":
                share_pv(share, 10, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
