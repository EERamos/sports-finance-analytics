"""Amortización de una licencia de asiento, PSL (ola 26).

ILUSTRATIVO ETIQUETADO: ningún equipo, estadio, licencia
ni precio real. Una personal seat license es pagar hoy
por el derecho (no la obligación, y no la propiedad) de
comprar el abono de un asiento durante años: un activo
sin flujo propio cuyo costo hay que amortizar para
compararlo con el boleto suelto. Modelo declarado: PSL
supuesta $25.000 por adelantado, plazo supuesto 30 años,
abono supuesto $2.000 el primer año creciendo 3 % anual
supuesto, descuento supuesto 5 %, 10 partidos en casa
supuestos por año.

Titular: repartir $25.000 entre 30 años da $833/año en
línea recta, pero el costo anual equivalente con
descuento del 5 % es $1.626/año, casi el doble, porque
el dinero de hoy vale más que el derecho de dentro de
30 años. Sumando el abono, el valor presente total es
$68.839 y el primer año cuesta unos $363 por partido
supuesto entre amortización y abono. Si a los 10 años
revendes la licencia, para recuperar en valor presente
lo pagado tendrías que venderla a $40.722 nominales;
revenderla a los mismos $25.000 nominales deja un costo
anual equivalente de $1.250/año durante la década:
«recuperé lo que pagué» es falso en valor presente.
Financiarla a 8 % supuesto a 10 años cuesta $3.726/año
y $12.257 de interés total. Límites: la licencia puede
no ser transferible ni reembolsable, el equipo puede
mudarse, y no es capital de la franquicia (ola 3): es
un derecho de compra con riesgo de contraparte.
Educación, no consejo.
"""

LADDER_TERMS = (10, 20, 30, 40)


def annuity_factor(rate, years):
    """Cuota anual por $1 de hoy: r/(1-(1+r)^-n)."""
    if years < 1 or rate < 0:
        raise ValueError("años >= 1 y tasa >= 0")
    if rate == 0.0:
        return 1.0 / years
    return rate / (1.0 - (1.0 + rate) ** -years)


def _term_row(price, rate, years):
    return {"years": years, "straight_line": price / years,
            "equivalent_annual": price
            * annuity_factor(rate, years)}


def analyze(price=25000.0, years=30, rate=0.05,
            ticket=2000.0, ticket_growth=0.03, games=10,
            resale_year=10, resale_price=25000.0,
            loan_rate=0.08, loan_years=10):
    """Todo supuesto; price/ticket en $ supuestos."""
    if price < 0 or ticket < 0 or games < 1:
        raise ValueError("precio/abono >= 0, partidos >= 1")
    if resale_year < 1 or resale_price < 0:
        raise ValueError("reventa supuesta válida")
    main = _term_row(price, rate, years)
    pv_tickets = sum(
        ticket * (1.0 + ticket_growth) ** (t - 1)
        / (1.0 + rate) ** t
        for t in range(1, years + 1))
    net_pv_resale = price - resale_price \
        / (1.0 + rate) ** resale_year
    eac_holding = net_pv_resale \
        * annuity_factor(rate, resale_year)
    breakeven_resale = price * (1.0 + rate) ** resale_year
    loan_payment = price * annuity_factor(loan_rate, loan_years)
    return {
        "price": price, "years": years, "rate": rate,
        "ticket": ticket, "ticket_growth": ticket_growth,
        "games": games, "main": main,
        "pv_tickets": pv_tickets, "pv_total": price + pv_tickets,
        "cost_per_game_year1": (main["equivalent_annual"]
                                + ticket) / games,
        "resale_year": resale_year, "resale_price": resale_price,
        "net_pv_resale": net_pv_resale,
        "eac_holding": eac_holding,
        "breakeven_resale": breakeven_resale,
        "loan_rate": loan_rate, "loan_years": loan_years,
        "loan_payment": loan_payment,
        "loan_interest_total": loan_payment * loan_years - price,
        "ladder": [_term_row(price, rate, n)
                   for n in LADDER_TERMS],
    }
