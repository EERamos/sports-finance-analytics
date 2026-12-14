"""Capital humano del atleta (ola 8): VPN ILUSTRATIVO, etiquetado.

Un atleta es, en finanzas, un activo que paga un flujo corto, creciente y
con riesgo de corte: salario que sube con la carrera, probabilidad anual
h de que la carrera termine (lesión, pérdida de nivel), y una segunda
carrera larga y pequeña después. Este modelo valora ese flujo esperado:

  VPN = suma_t  S0*(1+g)^t * (1-h)^t / (1+r)^t        t = 0..T-1
      + valor presente de la etapa posterior (flujo plano, sin riesgo,
        desde el año T; simplificación declarada: en realidad arranca
        cuando la carrera termina, no en una fecha fija).

Ningún atleta, salario ni liga real: supuestos redondos del lector. Sin
impuestos, comisiones de agente, inflación separada ni patrocinios, por
eso es una calculadora de estructura, no una valoración. La lección
portable: con h y r componiendo contra ti, el dinero temprano vale
muchísimo más que el tardío (duración corta), y asegurar/ahorrar temprano
sale de la aritmética, no del conservadurismo. Educación, no consejo financiero.
"""


def analyze(first_salary=2.0, growth=0.08, years=12, hazard=0.03,
            discount=0.08, post_annual=0.2, post_years=20):
    """Montos en $M ilustrativos. Pago al inicio de cada año (t=0..T-1)."""
    pv_career = nominal_expected = 0.0
    pv_no_hazard = 0.0
    weighted_t = 0.0
    pv_first5 = 0.0
    for t in range(years):
        salary = first_salary * (1 + growth) ** t
        survival = (1 - hazard) ** t
        pv = salary * survival / (1 + discount) ** t
        pv_career += pv
        nominal_expected += salary * survival
        pv_no_hazard += salary / (1 + discount) ** t
        weighted_t += t * pv
        if t < 5:
            pv_first5 += pv
    # Etapa posterior: anualidad plana desde t=T (pago al inicio de año).
    pv_post = sum(post_annual / (1 + discount) ** t
                  for t in range(years, years + post_years))
    return {
        "pv_career": pv_career, "pv_post": pv_post,
        "pv_total": pv_career + pv_post,
        "nominal_expected": nominal_expected,
        "pv_no_hazard": pv_no_hazard,
        "hazard_cost": pv_no_hazard - pv_career,
        "p_survive_career": (1 - hazard) ** years,
        "share_first5": pv_first5 / pv_career if pv_career else 0.0,
        "duration": weighted_t / pv_career if pv_career else 0.0,
        "last_salary": first_salary * (1 + growth) ** (years - 1),
        "share_post": pv_post / (pv_career + pv_post)
        if pv_career + pv_post else 0.0,
    }
