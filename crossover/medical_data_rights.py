"""Derechos de datos medicos / medical data (ola 65).

ILUSTRATIVO ETIQUETADO: ningun paciente supuesto,
jugador supuesto, club, liga, comprador ni contrato
real, sin consejo legal ni medico. Distinto de los
datos supuestos del personal supuesto (ola 64, relacion
supuesta laboral supuesta) y de los datos supuestos de
voluntarios supuestos (ola 63): el dato supuesto medico
supuesto (lesiones supuestas, recuperacion supuesta,
carga supuesta y estudios supuestos) es supuesto el mas
sensible supuesto de la serie supuesta, asi que el
consentimiento supuesto declarado supuesto, opt-in
supuesto individual supuesto, revocable supuesto, con
finalidad supuesta declarada supuesta y sin consecuencia
supuesta deportiva supuesta, recorta supuesto el bruto
supuesto vendible supuesto antes de cualquier
participacion supuesta. El consentimiento supuesto es
un supuesto declarado supuesto del modelo supuesto, no
una afirmacion supuesta legal supuesta ni medica
supuesta; nada aqui dice supuesto que vender supuesto
este dato supuesto sea supuesto licito supuesto ni
deseable supuesto.

Titular con supuestos por defecto (licencia supuesta
$0,42 M supuestos hoy, bruto supuesto del primer ano
supuesto $1,10 M supuestos, consentimiento supuesto
declarado supuesto 45 % supuesto del bruto supuesto,
crecimiento supuesto 6 % supuesto/ano supuesto,
participacion supuesta 14 % supuesta, plazo supuesto 6
anos supuestos, descuento supuesto 10 % supuesto): el
PV supuesto de la participacion supuesta es $0,35 M
supuestos, bajo supuesta la licencia supuesta. Sin el
recorte supuesto de consentimiento supuesto seria
$0,77 M supuestos: el consentimiento supuesto cuesta
supuesto $0,42 M supuestos de PV supuesto y voltea
supuesto el titular supuesto. La participacion supuesta
de equilibrio es 17,0 % supuesta y el consentimiento
supuesto de equilibrio 54,7 % supuesto, sobre supuesto
el supuesto declarado supuesto; extender supuesto el
plazo supuesto de 6 a 8 anos supuestos suma $0,10 M
supuestos mas. Declarado: crecimiento supuesto
constante, consentimiento supuesto constante supuesto y
sin revocaciones supuestas, sin costos supuestos de
gestion supuesta del consentimiento supuesto, sin
impuestos supuestos y sin regulacion supuesta sanitaria
supuesta ni de datos supuestos modelada supuesta.
Educacion, no consejo.
"""
UPFRONT = 0.42       # $M supuestos hoy
GROSS_YEAR1 = 1.10   # $M supuestos primer ano supuesto
CONSENT = 0.45       # consentimiento supuesto declarado
GROWTH = 0.06        # crecimiento supuesto anual
SHARE = 0.14
DISCOUNT = 0.10
YEARS = 6
LADDER_YEARS = (1, 2, 4, 6, 8, 10)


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
    pv = share_pv(share, years, gross_year1, consent=consent)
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
