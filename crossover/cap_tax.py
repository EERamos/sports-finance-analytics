"""Mecánica de salary cap e impuesto de lujo (ola 5). ILUSTRATIVO.

No reproduce el convenio colectivo de ninguna liga: ningún umbral, tasa ni
nómina de equipo real aparece aquí (las nóminas reales siguen bloqueadas
por licencia, ver ola 2). Es la mecánica genérica que comparten los topes
blandos: por encima de un umbral, cada dólar extra de nómina paga además
un impuesto con tasas marginales crecientes por tramo, así que el costo
marginal de un jugador supera su salario, un costo convexo, como el
precio sombra de una restricción de portafolio. Todos los números los pone
el lector; los valores iniciales son redondos y declarados ilustrativos.
"""


def luxury_tax(payroll, threshold, base_rate, bracket_width, rate_step,
               repeater_multiplier=1.0):
    """Impuesto por tramos: tramo k (ancho bracket_width) paga
    (base_rate + k*rate_step) * repeater_multiplier por dólar en el tramo."""
    excess = max(0.0, payroll - threshold)
    tax, k = 0.0, 0
    while excess > 0:
        chunk = min(excess, bracket_width)
        tax += chunk * (base_rate + k * rate_step) * repeater_multiplier
        excess -= chunk
        k += 1
    return tax


def analyze(payroll, cap, threshold, base_rate, bracket_width, rate_step,
            repeater_multiplier=1.0, next_salary=10.0):
    """Todo en $M. cap es referencia (tope blando: se puede superar pagando
    impuesto; un tope duro lo prohibiría). next_salary = próximo fichaje."""
    tax = luxury_tax(payroll, threshold, base_rate, bracket_width,
                     rate_step, repeater_multiplier)
    tax_after = luxury_tax(payroll + next_salary, threshold, base_rate,
                           bracket_width, rate_step, repeater_multiplier)
    return {
        "over_cap": payroll - cap,
        "over_threshold": max(0.0, payroll - threshold),
        "tax": tax,
        "total_cost": payroll + tax,
        "effective_rate_on_excess": (tax / (payroll - threshold)
                                     if payroll > threshold else 0.0),
        "next_tax_delta": tax_after - tax,
        "next_total_cost": next_salary + (tax_after - tax),
        "next_marginal_multiplier": ((next_salary + tax_after - tax)
                                     / next_salary if next_salary else 0.0),
    }


def sweep(payrolls, threshold, base_rate, bracket_width, rate_step,
          repeater_multiplier=1.0):
    return [{"payroll": p,
             "tax": luxury_tax(p, threshold, base_rate, bracket_width,
                               rate_step, repeater_multiplier),
             "total_cost": p + luxury_tax(p, threshold, base_rate,
                                          bracket_width, rate_step,
                                          repeater_multiplier)}
            for p in payrolls]
