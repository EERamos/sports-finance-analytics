"""Reparto de ingresos e impuesto de equilibrio (ola 12).

SIMULADOR ILUSTRATIVO etiquetado: ninguna liga, equipo ni cifra de
ingresos real (las cifras reales de franquicias/derechos siguen sin
fuente verificable, olas 3 y 7; el método es lo que se enseña).
Liga hipotética de 8 equipos con ingresos redondos y decrecientes.
Dos palancas de diseño, combinables:
  - Pool: una fracción s de TODOS los ingresos entra a un fondo
    común que se reparte en partes iguales.
  - Impuesto de equilibrio: quien supera la mediana paga t % del
    exceso al mismo fondo (versión ingreso del impuesto de lujo de
    la ola 5, que gravaba nómina).
El reparto es suma cero: el total no cambia, cambia la dispersión
(Gini y razón máximo/mínimo antes/después). Conexión con la paridad
real de la ola 10: comprimir recursos no garantiza comprimir
victorias, el Noll-Scully de la NFL (1,31-1,77) mide el resultado
deportivo, no el contable, y entre ambos están la gestión, el draft
y el azar de 17 partidos. El incentivo también importa: con s=100 %
cada dólar extra que un equipo genera le deja 1/8, y el esfuerzo
comercial se diluye (problema del polizón clásico).
"""


def _gini(values):
    xs = sorted(values)
    n = len(xs)
    total = sum(xs)
    if total <= 0:
        raise ValueError("ingresos positivos")
    return (sum((2 * (i + 1) - n - 1) * x for i, x in enumerate(xs))
            / (n * total))


# Ingresos hipotéticos ($M, redondos, decrecientes): ningún equipo.
REVENUES = [400.0, 320.0, 260.0, 210.0, 170.0, 140.0, 115.0, 95.0]


def analyze(pool_share=0.40, tax_rate=0.20, revenues=None):
    """Reparto ilustrativo: pool s + impuesto t sobre el exceso.

    La mediana de 8 valores es el promedio del 4.º y 5.º. El fondo
    (pool + impuestos) se reparte en partes iguales; el total se
    conserva exactamente.
    """
    rev = list(REVENUES if revenues is None else revenues)
    if not 0 <= pool_share <= 1 or not 0 <= tax_rate <= 1:
        raise ValueError("fracciones en [0,1]")
    if len(rev) < 2 or any(r <= 0 for r in rev):
        raise ValueError("al menos 2 ingresos positivos")
    ordered = sorted(rev)
    mid = len(ordered) // 2
    median = (ordered[mid] if len(ordered) % 2
              else 0.5 * (ordered[mid - 1] + ordered[mid]))
    taxes = [tax_rate * max(0.0, r - median) for r in rev]
    pool = pool_share * sum(rev) + sum(taxes)
    share_each = pool / len(rev)
    post = [r * (1 - pool_share) - tax + share_each
            for r, tax in zip(rev, taxes)]
    return {"revenues": rev, "post": post, "median": median,
            "pool": pool, "share_each": share_each, "taxes": taxes,
            "total": sum(rev), "total_post": sum(post),
            "gini_before": _gini(rev), "gini_after": _gini(post),
            "ratio_before": max(rev) / min(rev),
            "ratio_after": max(post) / min(post),
            "marginal_keep": (1 - pool_share)
            + pool_share / len(rev)}
