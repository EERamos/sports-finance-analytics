"""Parlay del mismo partido y correlación (ola 14), simulador.

Ninguna cuota real (términos de la fuente, ola 2): dos patas
inventadas con probabilidades marginales p1, p2 supuestas conocidas
y correlación latente rho de una cópula gaussiana que pone el
lector. La probabilidad conjunta exacta (integral condicional de la
normal bivariada, Simpson determinista idéntico en Python y JS) se
compara contra el producto de marginales p1*p2, lo que pagaría una
casa ingenua que multiplicara cuotas simples, con margen m por pata
compuesto: cuota ofrecida = ((1-m)/p1)*((1-m)/p2), cf. el margen
por mercado de la ola 9 (el margen se compone) y el LMSR de la
ola 12 (cotizar el resultado conjunto directamente, sin margen).

Titular (p1=p2=55 %, rho=0,4, m=5 %/pata): conjunta 36,7 % contra
30,3 % independiente; cuota justa 2,72 contra 3,31 del producto; la
casa ingenua ofrecería 2,98 y el EV sería +9,5 %, por eso las casas
reales NO multiplican: cotizan el conjunto con su propia correlación
y margen, y el «precio justo» de arriba no está en ninguna ventanilla.
Con rho negativo pasa lo contrario: el producto sobrepaga la
probabilidad y el parlay es peor de lo que parece. Educación, no
consejo de apuesta: p se supone conocida, que nadie conoce (ola 1).
"""
import math


def _phi(x):
    return math.exp(-x * x / 2.0) / math.sqrt(2.0 * math.pi)


def _Phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def _normsinv(p):
    """Inversa normal (Acklam), idéntica en el JS del sitio."""
    a = [-3.969683028665376e+01, 2.209460984245205e+02,
         -2.759285984469534e+02, 1.383577518672690e+02,
         -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02,
         -1.556989798598866e+02, 6.680131188771972e+01,
         -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01,
         -2.400758277161838e+00, -2.549732539343734e+00,
         4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01,
         2.445134137142996e+00, 3.754408661907416e+00]
    plow, phigh = 0.02425, 1 - 0.02425
    if p < plow:
        q = math.sqrt(-2 * math.log(p))
        return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q
                 + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q
                 + d[2]) * q + d[3]) * q + 1)
    if p > phigh:
        q = math.sqrt(-2 * math.log(1 - p))
        return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q
                  + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q
                  + d[2]) * q + d[3]) * q + 1)
    q = p - 0.5
    r = q * q
    return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r
             + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r
             + b[2]) * r + b[3]) * r + b[4]) * r + 1)


def joint_prob(p1=0.55, p2=0.55, rho=0.4):
    """P(ambas) bajo cópula gaussiana; Simpson, 400 intervalos."""
    if not (0 < p1 < 1 and 0 < p2 < 1):
        raise ValueError("p en (0,1)")
    if not -1 < rho < 1:
        raise ValueError("rho en (-1,1)")
    if rho == 0:
        return p1 * p2
    A, B = _normsinv(p1), _normsinv(p2)
    s = math.sqrt(1 - rho * rho)
    lo, n = -8.0, 400
    h = (A - lo) / n

    def f(x):
        return _phi(x) * _Phi((B - rho * x) / s)
    total = f(lo) + f(A)
    for i in range(1, n):
        total += (4 if i % 2 else 2) * f(lo + i * h)
    return total * h / 3.0


def analyze(p1=0.55, p2=0.55, rho=0.4, margin=0.05):
    """Conjunta justa vs producto ingenuo con margen por pata."""
    if not 0 <= margin < 1:
        raise ValueError("margen en [0,1)")
    joint = joint_prob(p1, p2, rho)
    indep = p1 * p2
    offered = ((1 - margin) / p1) * ((1 - margin) / p2)
    return {"p1": p1, "p2": p2, "rho": rho, "margin": margin,
            "joint": joint, "independent": indep,
            "uplift_pct": 100.0 * (joint / indep - 1),
            "fair_odds": 1.0 / joint,
            "product_fair_odds": 1.0 / indep,
            "offered_naive": offered,
            "ev_naive": joint * offered - 1.0}
