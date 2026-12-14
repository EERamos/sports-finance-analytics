"""Derechos de podcast (ola 43), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun podcast, red, anunciante
ni contrato real, sin consejo legal. Distinto del
documental (ola 42, ingreso bruto supuesto que decae):
el podcast supuesto cobra publicidad supuesta sobre
descargas supuestas que crecen, el ingreso bruto
supuesto es descargas supuestas x espacios supuestos x
CPM supuesto x llenado supuesto (fill supuesto), y la
eleccion supuesta es licencia supuesta unica hoy contra
participacion supuesta en ese bruto supuesto creciente.

Titular con supuestos por defecto (licencia supuesta
$1,2 M supuestos hoy, descargas supuestas 1,5 M
supuestas/mes supuesto, 2 espacios supuestos, CPM
supuesto $30 supuesto, llenado supuesto 80 % supuesto,
crecimiento supuesto 15 % supuesto/ano supuesto,
participacion supuesta 60 % supuesta, plazo supuesto
3 anos supuestos, descuento supuesto 10 % supuesto): el
bruto supuesto del primer ano supuesto es $0,864 M
supuestos y el PV supuesto de la participacion supuesta
es $1,48 M supuestos, $0,28 M supuestos sobre la
licencia supuesta, cargando el riesgo supuesto de
audiencia supuesta. La participacion supuesta de
equilibrio es 48,7 % supuesta; las descargas supuestas
de equilibrio, 1,22 M supuestas/mes supuesto. Declarado:
crecimiento supuesto constante, sin costos supuestos de
produccion ni impuestos supuestos. Educacion, no consejo.
"""

UPFRONT = 1.2          # $M supuestos hoy
DOWNLOADS = 1.5        # M supuestas por mes supuesto
SLOTS = 2              # espacios supuestos
CPM = 30.0             # CPM supuesto
FILL = 0.80            # llenado supuesto
GROWTH = 0.15
SHARE = 0.60
DISCOUNT = 0.10
YEARS = 3
LADDER_YEARS = (1, 2, 3, 4, 5)


def gross_year1(downloads=DOWNLOADS, slots=SLOTS,
                cpm=CPM, fill=FILL):
    if downloads <= 0 or slots < 1 or cpm <= 0 \
            or not 0.0 < fill <= 1.0:
        raise ValueError("supuestos positivos")
    return downloads * 12.0 * slots * cpm * fill / 1000.0


def share_pv(share=SHARE, years=YEARS,
             downloads=DOWNLOADS, growth=GROWTH,
             discount=DISCOUNT):
    if share <= 0 or years < 1 or int(years) != years \
            or growth <= -1.0:
        raise ValueError("supuestos positivos, anos enteros")
    gross = gross_year1(downloads)
    return sum(gross * (1.0 + growth) ** (t - 1) * share
               / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS,
            downloads=DOWNLOADS):
    if upfront <= 0 or share <= 0 or years < 1 \
            or downloads <= 0:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years, downloads)
    pv_gross = share_pv(1.0, years, downloads)
    return {"upfront": upfront, "share": share,
            "years": years, "downloads": downloads,
            "gross_year1": gross_year1(downloads),
            "pv_share": pv, "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_downloads":
                downloads * upfront / pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, downloads)}
                       for y in LADDER_YEARS]}
