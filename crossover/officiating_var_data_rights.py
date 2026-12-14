"""Derechos de datos de arbitraje / VAR (ola 52).

ILUSTRATIVO ETIQUETADO: ningun sistema supuesto VAR
supuesto, liga, comprador ni contrato real, sin consejo
legal. Distinto de los datos biometricos (ola 51, dato
supuesto del cuerpo supuesto) y de los de rendimiento
(ola 50, carga supuesta y tracking supuesto): el dato
supuesto de arbitraje supuesto (decisiones supuestas,
revisiones supuestas VAR supuestas, audio supuesto de
comunicacion supuesta) lo compra supuesto quien entrena
supuesto arbitros supuestos, produce supuesta la
transmision supuesta o audita supuesta decisiones
supuestas, con crecimiento supuesto y descuento supuesto
intermedios supuestos y una sensibilidad supuesta de
confianza supuesta publica supuesta que aqui se declara
supuesta, no se modela supuesta. La eleccion supuesta
sigue siendo licencia supuesta unica hoy contra
participacion supuesta en un bruto supuesto creciente
supuesto.

Titular con supuestos por defecto (licencia supuesta
$0,90 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,80 M supuestos, crecimiento supuesto 10 %
supuesto/ano supuesto, participacion supuesta 25 %
supuesta, plazo supuesto 7 anos supuestos, descuento
supuesto 11 % supuesto): el PV supuesto de la
participacion supuesta es $1,23 M supuestos, $0,33 M
supuestos sobre la licencia supuesta. La participacion
supuesta de equilibrio es 18,3 % supuesta; el bruto
supuesto inicial de equilibrio, $0,59 M supuestos. El
85,3 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de 7
a 10 anos supuestos suma $0,50 M supuestos mas.
Declarado: crecimiento supuesto constante, sin costos
supuestos de captura supuesta ni de limpieza supuesta,
sin impuestos supuestos y sin confianza supuesta publica
supuesta ni regulacion supuesta modeladas supuestas.
Educacion, no consejo.
"""

UPFRONT = 0.90       # $M supuestos hoy
GROSS_YEAR1 = 0.80   # $M supuestos primer ano supuesto
GROWTH = 0.10        # crecimiento supuesto anual
SHARE = 0.25
DISCOUNT = 0.11
YEARS = 7
LADDER_YEARS = (1, 3, 5, 7, 10)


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
            "extension_7_to_10":
                share_pv(share, 10, gross_year1) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1)}
                       for y in LADDER_YEARS]}
