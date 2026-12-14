"""Derechos de radio (ola 44), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna emisora, equipo,
audiencia ni contrato real, sin consejo legal. Distinto
de podcast (ola 43, descargas supuestas que crecen) y
de documental (ola 42, bruto supuesto que decae tras el
estreno supuesto): la radio supuesta vende inventario
supuesto perecedero, espacios supuestos por partido
supuesto sobre una audiencia supuesta media por cuarto
de hora supuesto (AQH supuesto), y esa audiencia
supuesta erosiona supuesto a supuesto ano supuesto. La
eleccion supuesta es licencia supuesta unica hoy contra
participacion supuesta en un bruto supuesto que se
achica.

Titular con supuestos por defecto (licencia supuesta
$0,8 M supuestos hoy, AQH supuesto 40 mil supuestos,
12 espacios supuestos por partido supuesto, 82 partidos
supuestos, CPM supuesto $18 supuesto, llenado supuesto
70 % supuesto, erosion supuesta 5 % supuesto/ano
supuesto, participacion supuesta 60 % supuesta, plazo
supuesto 4 anos supuestos, descuento supuesto 10 %
supuesto): el bruto supuesto del primer ano supuesto
es $0,496 M supuestos y el PV supuesto de la
participacion supuesta es $0,88 M supuestos, $0,08 M
supuestos sobre la licencia supuesta, cargando el
riesgo supuesto de audiencia supuesta. La participacion
supuesta de equilibrio es 54,5 % supuesta; el AQH
supuesto de equilibrio, 36,4 mil supuestos. Declarado:
erosion supuesta constante, sin costos supuestos de
produccion ni impuestos supuestos. Educacion, no
consejo.
"""

UPFRONT = 0.8         # $M supuestos hoy
AQH_THOUSANDS = 40.0  # miles supuestos por cuarto de hora
SPOTS = 12            # espacios supuestos por partido
GAMES = 82            # partidos supuestos
CPM = 18.0            # CPM supuesto
FILL = 0.70           # llenado supuesto
EROSION = 0.05        # erosion supuesta de audiencia
SHARE = 0.60
DISCOUNT = 0.10
YEARS = 4
LADDER_YEARS = (1, 2, 3, 4, 5)


def gross_year1(aqh_thousands=AQH_THOUSANDS, spots=SPOTS,
                games=GAMES, cpm=CPM, fill=FILL):
    if aqh_thousands <= 0 or spots < 1 or games < 1 \
            or cpm <= 0 or not 0.0 < fill <= 1.0:
        raise ValueError("supuestos positivos")
    impressions_millions = aqh_thousands / 1000.0 \
        * spots * games
    return impressions_millions * cpm * fill / 1000.0


def share_pv(share=SHARE, years=YEARS,
             aqh_thousands=AQH_THOUSANDS,
             erosion=EROSION, discount=DISCOUNT):
    if share <= 0 or years < 1 or int(years) != years \
            or not 0.0 <= erosion < 1.0:
        raise ValueError("supuestos positivos, anos enteros")
    gross = gross_year1(aqh_thousands)
    return sum(gross * (1.0 - erosion) ** (t - 1) * share
               / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS,
            aqh_thousands=AQH_THOUSANDS):
    if upfront <= 0 or share <= 0 or years < 1 \
            or aqh_thousands <= 0:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years, aqh_thousands)
    pv_gross = share_pv(1.0, years, aqh_thousands)
    return {"upfront": upfront, "share": share,
            "years": years,
            "aqh_thousands": aqh_thousands,
            "gross_year1": gross_year1(aqh_thousands),
            "pv_share": pv, "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_aqh":
                aqh_thousands * upfront / pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, aqh_thousands)}
                       for y in LADDER_YEARS]}
