"""Valoración de franquicias, método y sensibilidad (sin cifras inventadas).

Educación únicamente; no es consejo de inversión.

POR QUÉ NO HAY UNA TABLA DE VALUACIONES (verificado 2026-12-13)
--------------------------------------------------------------
Las valuaciones anuales que circulan (Forbes, Sportico) son estimaciones
privadas: metodología resumida, ingresos por equipo no auditados ni
publicados, y sin licencia verificada para republicarlas aquí. Lo único
observable son transacciones cerradas, y aun ahí el titular mezcla precio,
compromisos de inversión y deuda asumida. Dos ejemplos citados en el sitio
con fuente y fecha (precios reportados, no auditados):
  - Chelsea (2022): £4 250 M de compromiso total = £2 500 M de precio +
    £1 750 M de inversión comprometida (SportBusiness, 2022-05-25).
  - Washington Commanders (2023): $6 050 M reportados; aprobación unánime
    de los dueños NFL el 2023-07-20 (AP vía TVNewsCheck, 2023-07-20).
Sin ingresos verificados de esos equipos no calculamos múltiplos de esas
operaciones: hacerlo exigiría inventar el denominador.

Este módulo implementa solo la aritmética del método, múltiplo de
ingresos y valor presente con crecimiento, sobre supuestos del lector.
Todos los números que produce son ILUSTRATIVOS.
"""

from __future__ import annotations

import argparse


def value_from_multiple(revenue, multiple):
    """Valor = ingresos × múltiplo. Unidades del lector (p. ej. $M)."""
    if revenue < 0 or multiple < 0:
        raise ValueError("ingresos y múltiplo no negativos")
    return revenue * multiple


def implied_multiple(value, revenue):
    if revenue <= 0:
        raise ValueError("ingresos positivos")
    return value / revenue


def present_value(revenue, growth, exit_multiple, discount_rate, years):
    """PV de vender en `years` a exit_multiple × ingresos de ese año.

    Ingresos_t = revenue·(1+g)^t; valor de salida = ingresos_t·múltiplo;
    PV = salida/(1+r)^t. Sin flujos intermedios (simplificación declarada:
    una franquicia también genera flujo anual, que aquí se omite a propósito
    para aislar el efecto del múltiplo de salida).
    """
    if years < 0 or discount_rate <= -1 or growth <= -1:
        raise ValueError("supuestos fuera de rango")
    rev_t = revenue * (1 + growth) ** years
    exit_value = rev_t * exit_multiple
    return {"revenue_t": rev_t, "exit_value": exit_value,
            "pv": exit_value / (1 + discount_rate) ** years}


def sensitivity(revenue, multiples, growths, discount_rate, years):
    """Tabla PV[múltiplo de salida][crecimiento], supuestos del lector."""
    return {m: {g: present_value(revenue, g, m, discount_rate, years)["pv"]
                for g in growths} for m in multiples}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--revenue", type=float, default=500.0,
                    help="ingresos ilustrativos ($M), defecto 500")
    args = ap.parse_args(argv)
    print("Sensibilidad ILUSTRATIVA (supuestos del lector, no datos de ningún equipo)")
    print(f"Ingresos base ${args.revenue:,.0f} M; salida en 10 años; descuento 8 %")
    table = sensitivity(args.revenue, [4, 6, 8, 10], [0.0, 0.03, 0.06, 0.09], 0.08, 10)
    print("múltiplo\\g   " + "  ".join(f"{g:>7.0%}" for g in (0.0, 0.03, 0.06, 0.09)))
    for m, row in table.items():
        print(f"  {m:>4}×     " + "  ".join(f"${v:>6,.0f}M" for v in row.values()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
