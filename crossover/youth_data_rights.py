"""Derechos de datos juveniles / youth data (ola 61).

ILUSTRATIVO ETIQUETADO: ninguna academia supuesta,
club, liga, comprador ni contrato real, sin consejo
legal. Distinto de los datos supuestos de museo
supuesto (ola 60, visitante supuesto adulto supuesto) y
de los datos supuestos biometricos supuestos (ola 51):
el dato supuesto juvenil supuesto (asistencia supuesta,
rendimiento supuesto de cantera supuesta, video
supuesto de entrenamiento supuesto) es de menores
supuestos, asi que el consentimiento supuesto
declarado supuesto, de tutores supuestos, revocable
supuesto, recorta supuesto el bruto supuesto vendible
supuesto antes de cualquier participacion supuesta. El
consentimiento supuesto es un supuesto declarado
supuesto del modelo supuesto, no una afirmacion
supuesta legal supuesta.

Titular con supuestos por defecto (licencia supuesta
$0,20 M supuestos hoy, bruto supuesto del primer ano
supuesto $0,35 M supuestos, consentimiento supuesto
declarado supuesto 72 % supuesto del bruto supuesto,
crecimiento supuesto 10 % supuesto/ano supuesto,
participacion supuesta 16 % supuesta, plazo supuesto
6 anos supuestos, descuento supuesto 10 % supuesto):
el PV supuesto de la participacion supuesta es
$0,22 M supuestos, $0,02 M supuestos sobre supuesta la
licencia supuesta. Sin el recorte supuesto de
consentimiento supuesto seria $0,31 M supuestos: el
consentimiento supuesto cuesta supuesto $0,09 M
supuestos de PV supuesto y aun asi la participacion
supuesta gana supuesta, justo. La participacion
supuesta de equilibrio es 14,6 % supuesta y el
consentimiento supuesto de equilibrio 65,5 % supuesto,
bajo supuesto el supuesto declarado supuesto; el
83,3 % supuesto del PV supuesto llega despues del ano
supuesto 1, y extender supuesto el plazo supuesto de
6 a 8 anos supuestos suma $0,07 M supuestos mas.
Declarado: crecimiento supuesto constante,
consentimiento supuesto constante supuesto y sin
revocaciones supuestas, sin costos supuestos de
proteccion supuesta de menores supuestos, tutores
supuestos ni salvaguarda supuesta, sin impuestos
supuestos y sin regulacion supuesta de datos
supuestos de menores supuestos modelada supuesta.
Educacion, no consejo.
"""

UPFRONT = 0.20       # $M supuestos hoy
GROSS_YEAR1 = 0.35   # $M supuestos primer ano supuesto
CONSENT = 0.72       # consentimiento supuesto declarado
GROWTH = 0.10        # crecimiento supuesto anual
SHARE = 0.16
DISCOUNT = 0.10
YEARS = 6
LADDER_YEARS = (1, 3, 6, 8, 10)


def share_pv(share=SHARE, years=YEARS,
             gross_year1=GROSS_YEAR1, growth=GROWTH,
             discount=DISCOUNT, consent=CONSENT):
    if share <= 0 or years < 1 or int(years) != years \
            or gross_year1 <= 0 or not 0.0 < consent <= 1.0 \
            or growth <= -1.0 or discount < 0:
        raise ValueError("supuestos positivos, anos enteros")
    return sum(gross_year1 * consent
               * (1.0 + growth) ** (t - 1)
               * share / (1.0 + discount) ** t
               for t in range(1, int(years) + 1))


def analyze(upfront=UPFRONT, share=SHARE, years=YEARS,
            gross_year1=GROSS_YEAR1, consent=CONSENT):
    if upfront <= 0 or share <= 0 or years < 1 \
            or gross_year1 <= 0 or not 0.0 < consent <= 1.0:
        raise ValueError("supuestos positivos")
    pv = share_pv(share, years, gross_year1,
                  consent=consent)
    pv_gross = share_pv(1.0, years, gross_year1,
                        consent=consent)
    pv_first1 = share_pv(share, 1, gross_year1,
                         consent=consent)
    pv_no_consent = share_pv(share, years, gross_year1,
                             consent=1.0)
    return {"upfront": upfront, "share": share,
            "years": years, "gross_year1": gross_year1,
            "consent": consent,
            "pv_share": pv, "pv_gross": pv_gross,
            "gap": pv - upfront,
            "breakeven_share": upfront / pv_gross,
            "breakeven_gross_year1":
                gross_year1 * upfront / pv,
            "breakeven_consent": consent * upfront / pv,
            "pv_no_consent_haircut": pv_no_consent,
            "consent_cost": pv_no_consent - pv,
            "tail_share_after_year1":
                (pv - pv_first1) / pv if pv else 0.0,
            "extension_6_to_8":
                share_pv(share, 8, gross_year1,
                         consent=consent) - pv,
            "ladder": [{"years": y,
                        "pv_share": share_pv(
                            share, y, gross_year1,
                            consent=consent)}
                       for y in LADDER_YEARS]}
