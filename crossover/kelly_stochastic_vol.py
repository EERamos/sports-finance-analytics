"""Kelly con volatilidad estocástica (ola 31), simulación.

SIMULACIÓN ETIQUETADA: ningún activo real. Kelly continuo
(Merton) con supuestos declarados: exceso supuesto
mu=8 %/periodo y volatilidad que no es un número sino una
lotería: sigma = sigma0 * exp(xi*Z - xi^2/2), sigma0
supuesta 20 %, Z normal estándar supuesta, xi (vol-of-vol)
supuesto. La construcción conserva E[sigma]=sigma0, pero
E[sigma^2] = sigma0^2 * exp(xi^2): el crecimiento log
esperado g(f) = f*mu - 0,5*f^2*E[sigma^2] castiga la
varianza media, no la volatilidad media.

Titular con xi supuesto 0,50: f* cae de 2,00x a 1,56x
(=2*exp(-0,25)) y el crecimiento óptimo supuesto es
6,23 %/periodo contra 5,73 % del tamaño ingenuo que ignora
la vol-of-vol; P(sigma > 30 % supuesta) = 14,4 %. Con xi
supuesto 1,00 el ingenuo destruye: g(2) = -5,75 % supuesto
mientras f*=0,74x aún crece 2,94 %. Límites declarados: mu
fijo (sin prima por riesgo de volatilidad ni correlación
retorno-volatilidad tipo leverage effect), sigma se sortea
una vez por periodo, sin saltos. La deuda es la ola 30.
Educación, no consejo de inversión.
"""
import math

MU, SIGMA0 = 0.08, 0.20
LADDER_XI = (0.0, 0.25, 0.5, 0.75, 1.0)


def mean_variance(xi, sigma0=SIGMA0):
    """E[sigma^2] con E[sigma]=sigma0 y vol-of-vol xi."""
    if xi < 0 or sigma0 <= 0:
        raise ValueError("supuestos fuera de rango")
    return sigma0 * sigma0 * math.exp(xi * xi)


def growth(f, xi, mu=MU, sigma0=SIGMA0):
    if f < 0:
        raise ValueError("supuestos fuera de rango")
    return f * mu - 0.5 * f * f * mean_variance(xi, sigma0)


def optimal_f(xi, mu=MU, sigma0=SIGMA0):
    return mu / mean_variance(xi, sigma0)


def prob_sigma_above(multiple, xi):
    """P(sigma > multiple*sigma0) bajo el supuesto lognormal."""
    if multiple <= 0 or xi < 0:
        raise ValueError("supuestos fuera de rango")
    if xi == 0:
        return 1.0 if multiple < 1.0 else 0.0
    z = (math.log(multiple) + 0.5 * xi * xi) / xi
    return 0.5 * (1.0 - math.erf(z / math.sqrt(2.0)))


def analyze(xi=0.5):
    f_star, f_naive = optimal_f(xi), optimal_f(0.0)
    return {
        "xi": xi, "mu": MU, "sigma0": SIGMA0,
        "f_star": f_star, "f_naive": f_naive,
        "growth_star": growth(f_star, xi),
        "growth_naive": growth(f_naive, xi),
        "rms_sigma": math.sqrt(mean_variance(xi)),
        "prob_sigma_15x": prob_sigma_above(1.5, xi),
        "ladder": [{"xi": x, "f_star": optimal_f(x),
                    "growth_star": growth(optimal_f(x), x),
                    "growth_naive": growth(f_naive, x)}
                   for x in LADDER_XI],
    }
