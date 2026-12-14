"""Derechos de medios (ola 7): METODOLOGÍA + calculadora ilustrativa.

Actualización de la pieza planeada desde la ola 2 («la anualidad de la
liga»): el método queda publicado y la calculadora corre sobre supuestos
del lector. NO hay ninguna cifra de contrato real: los derechos se negocian
en privado, las cifras de prensa rara vez separan efectivo, producción,
equity y años, y sin fuente verificable con licencia no republicamos
montos de ninguna liga (mismo criterio que franquicias, ola 3).

El modelo: un ciclo de derechos paga A el primer año, crece g anual durante
T años y se descuenta a r. Valor presente = anualidad creciente. Las
preguntas útiles no son «¿cuánto vale?» sino: cuánto del valor depende de
que el próximo ciclo renueve al alza (valor terminal del ciclo), qué
crecimiento implícito justifica un precio, y cómo cambia todo si la
audiencia migra y g se vuelve negativo. Supuestos del lector; educación,
no valoración de ningún activo real.
"""


def present_value(first_year, growth, discount, years):
    """VP de pagos A*(1+g)^t en t=0..T-1 descontados a r (pago al inicio
    de cada año del ciclo, convención declarada)."""
    return sum(first_year * (1 + growth) ** t / (1 + discount) ** t
               for t in range(years))


def analyze(first_year=100.0, growth=0.05, discount=0.08, years=6,
            renewal_multiple=1.3):
    """renewal_multiple: el ciclo siguiente arranca en ese múltiplo del
    último año de este ciclo (supuesto del lector, puede ser <1)."""
    pv_cycle = present_value(first_year, growth, discount, years)
    last_year = first_year * (1 + growth) ** (years - 1)
    next_first = last_year * renewal_multiple
    pv_next_at_start = present_value(next_first, growth, discount, years)
    pv_next = pv_next_at_start / (1 + discount) ** years
    nominal = sum(first_year * (1 + growth) ** t for t in range(years))
    return {
        "pv_cycle": pv_cycle, "nominal_total": nominal,
        "last_year": last_year, "next_cycle_first_year": next_first,
        "pv_next_cycle": pv_next,
        "pv_two_cycles": pv_cycle + pv_next,
        "share_from_renewal": pv_next / (pv_cycle + pv_next)
        if pv_cycle + pv_next else 0.0,
        # Crecimiento que haría PV = nominal sin descontar no; en su lugar:
        # anualidad plana equivalente (mismo PV, pagos iguales).
        "flat_equivalent": pv_cycle / present_value(1.0, 0.0, discount, years),
    }


def implied_growth(price, first_year, discount, years, lo=-0.5, hi=1.0):
    """g que iguala PV(precio) por bisección; None si fuera de rango.
    La pregunta inversa: ¿qué crecimiento ya pagaste?"""
    if not (present_value(first_year, lo, discount, years) <= price
            <= present_value(first_year, hi, discount, years)):
        return None
    for _ in range(80):
        mid = (lo + hi) / 2
        if present_value(first_year, mid, discount, years) < price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
