"""El equipo como portafolio de contratos (ola 9): METODOLOGÍA + modelo
ILUSTRATIVO etiquetado.

Un plantel, en finanzas, es una cartera de contratos con distinto
salario, vencimiento y garantía. La metodología portable (para cuando
haya una fuente de contratos con licencia verificada, hoy bloqueada,
como nóminas en la ola 2):

  1. Compromiso total y garantizado: lo que debes pase lo que pase.
  2. Concentración (HHI de la nómina) y contratos efectivos 1/HHI:
     ¿dependes de 2 estrellas o de 15 piezas?
  3. Duración: años medios ponderados por salario hasta el vencimiento.
  4. Flexibilidad: 1 − garantizado×(1 − % que vence en 1 año) = opcionalidad
     para reconstruir (la opción real de la ola 3, a escala equipo).

El simulador usa tres cubos genéricos (estrellas / rotación / jóvenes)
con supuestos redondos del lector: ningún equipo, jugador ni contrato
real. Sin cap, impuestos, traspasos ni valor deportivo: es estructura
financiera, no valoración de plantilla. Educación.
"""


def analyze(stars=2, star_salary=40.0, rotation=6, rotation_salary=12.0,
            young=7, young_salary=3.0, guaranteed_share=0.80,
            star_years=4, rotation_years=3, young_years=2):
    """Salarios anuales en $M ilustrativos por jugador de cada cubo."""
    buckets = [(stars, star_salary, star_years),
               (rotation, rotation_salary, rotation_years),
               (young, young_salary, young_years)]
    payroll = sum(n * s for n, s, _ in buckets)
    if payroll <= 0:
        raise ValueError("nómina vacía")
    shares = [s / payroll for n, s, _ in buckets for _ in range(n)]
    hhi = sum(x * x for x in shares)
    duration = sum(n * s * y for n, s, y in buckets) / payroll
    expiring_1y = sum(n * s for n, s, y in buckets if y <= 1) / payroll
    return {
        "payroll": payroll, "n_contracts": sum(n for n, _, _ in buckets),
        "committed_total": sum(n * s * y for n, s, y in buckets),
        "guaranteed_annual": payroll * guaranteed_share,
        "guaranteed_total": sum(n * s * y for n, s, y in buckets)
        * guaranteed_share,
        "hhi": hhi, "effective_contracts": 1 / hhi,
        "top2_share": sum(sorted(shares, reverse=True)[:2]),
        "star_share": stars * star_salary / payroll,
        "duration_years": duration,
        # Unión aprox.: bloqueado = garantizado y no vence en 1 año.
        "flexibility_share": 1 - guaranteed_share * (1 - expiring_1y),
        "expiring_1y_share": expiring_1y,
    }
