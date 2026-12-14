"""Kelly con riesgo de salto (ola 32), simulación.

SIMULACIÓN ETIQUETADA: ningún activo real. Kelly continuo
(Merton) con supuestos declarados: exceso supuesto
mu=8 %/periodo, volatilidad difusiva supuesta sigma=20 % y
saltos de Poisson con intensidad lambda supuesta por
periodo y tamaño supuesto fijo J=-30 % (retorno simple del
activo en el salto). Crecimiento log esperado supuesto
g(f) = f*mu - 0,5*f^2*sigma^2 + lambda*ln(1+f*J), válido
solo con f < 1/|J| = 3,33x: más allá, un salto arruina.

Titular con lambda supuesta 0,10: f* cae de 2,00x (el
ingenuo que ignora saltos, olas 30-31) a 0,95x y el
crecimiento óptimo supuesto es 2,44 %/periodo contra
-1,16 % del ingenuo: ignorar un salto supuesto de -30 %
una vez cada diez periodos destruye el crecimiento aunque
mu y sigma sean los supuestos. Con lambda supuesta 0,20,
f*=0,33x exacto; con lambda supuesta >= 0,2667 la derivada
en f=0 ya es <=0 y f*=0: no apostar también es Kelly.
Límites declarados: tamaño de salto fijo supuesto (sin
distribución de tamaños ni saltos positivos), mu sin prima
por riesgo de salto, sin correlación salto-volatilidad.
Educación, no consejo de inversión.
"""
import math

MU, SIGMA, JUMP = 0.08, 0.20, -0.30
LADDER_LAMBDA = (0.0, 0.05, 0.10, 0.20, 0.30)


def growth(f, lam, mu=MU, sigma=SIGMA, jump=JUMP):
    if f < 0 or lam < 0 or sigma <= 0 or jump >= 0:
        raise ValueError("supuestos fuera de rango")
    if 1.0 + f * jump <= 0:
        return float("-inf")
    return (f * mu - 0.5 * f * f * sigma * sigma
            + lam * math.log(1.0 + f * jump))


def derivative(f, lam, mu=MU, sigma=SIGMA, jump=JUMP):
    if f < 0 or lam < 0 or 1.0 + f * jump <= 0:
        raise ValueError("supuestos fuera de rango")
    return (mu - f * sigma * sigma
            + lam * jump / (1.0 + f * jump))


def optimal_f(lam, mu=MU, sigma=SIGMA, jump=JUMP):
    """Raíz de g'(f)=0 por bisección; 0 si g'(0) <= 0."""
    if lam < 0 or sigma <= 0 or jump >= 0:
        raise ValueError("supuestos fuera de rango")
    if mu + lam * jump <= 0:
        return 0.0
    lo, hi = 0.0, min(mu / (sigma * sigma),
                      0.999 / abs(jump))
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if derivative(mid, lam, mu, sigma, jump) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def analyze(lam=0.10):
    f_star, f_naive = optimal_f(lam), optimal_f(0.0)
    return {
        "lam": lam, "mu": MU, "sigma": SIGMA, "jump": JUMP,
        "f_star": f_star, "f_naive": f_naive,
        "growth_star": growth(f_star, lam),
        "growth_naive": growth(f_naive, lam),
        "wealth_after_jump_star": 1.0 + f_star * JUMP,
        "wealth_after_jump_naive": 1.0 + f_naive * JUMP,
        "ruin_f": 1.0 / abs(JUMP),
        "lambda_no_bet": MU / abs(JUMP),
        "ladder": [{"lam": x, "f_star": optimal_f(x),
                    "growth_star": growth(optimal_f(x), x),
                    "growth_naive": growth(f_naive, x)}
                   for x in LADDER_LAMBDA],
    }
