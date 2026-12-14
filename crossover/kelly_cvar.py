"""Kelly con restricción de drawdown / CVaR (ola 34).

SIMULACIÓN ETIQUETADA: ningún activo real. Las olas
anteriores recortaron Kelly por costos, saltos, deuda o
vol-of-vol; aquí el recorte es una REGLA DE RIESGO
declarada: el CVaR95 de la pérdida de un periodo no
puede pasar un límite supuesto. Modelo declarado de un
periodo: retorno del activo R ~ Normal(μ supuesto 8 %,
σ supuesta 20 %), tamaño f (apalancamiento), retorno de
cartera f·R. El CVaR95 (pérdida media en el peor 5 %
supuesto) es f·(σ·φ(z95)/0,05 − μ) con z95=1,6449 y
φ(z95)/0,05=2,0627: por unidad de f, la cola media
supuesta pierde 33,25 %. Crecimiento log supuesto
g(f)=f·μ−½f²σ² (Merton, como en olas anteriores).

Titular con supuestos por defecto (límite CVaR95
supuesto 30 %): f* baja del Kelly sin restricción
2,00× a 0,90× y g supuesto baja 8,00 % -> 5,59 %; el
VaR95 supuesto queda en 22,5 % y P(perder >30 % en el
periodo supuesto) en 2,0 %, contra CVaR95 supuesto de
66,5 %, VaR95 supuesto 49,8 % y P(perder >30 %)
supuesta 12,5 % en el Kelly pleno. La restricción
cuesta 2,41 pp supuestos de crecimiento: ese es el
precio de la regla, no un error. Límites declarados:
un periodo no es el drawdown máximo de una trayectoria
(el máximo entre periodos es peor), la normal subestima
colas reales, μ/σ/límite supuestos, sin costos ni
liquidez. Educación, no consejo.
"""
import math

MU = 0.08
SIGMA = 0.20
ALPHA = 0.95
Z95 = 1.6448536269514722
LADDER_LIMITS = (0.10, 0.20, 0.30, 0.40, 0.50)


def _phi(z):
    return math.exp(-z * z / 2.0) / math.sqrt(2.0 * math.pi)


def _norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def tail_loss_per_unit(mu=MU, sigma=SIGMA):
    """CVaR95 de pérdida por unidad de f (supuesto)."""
    return sigma * _phi(Z95) / (1.0 - ALPHA) - mu


def growth(f, mu=MU, sigma=SIGMA):
    return f * mu - 0.5 * f * f * sigma * sigma


def cvar95(f, mu=MU, sigma=SIGMA):
    return f * tail_loss_per_unit(mu, sigma)


def var95(f, mu=MU, sigma=SIGMA):
    return f * (Z95 * sigma - mu)


def prob_loss_over(f, threshold=0.30, mu=MU, sigma=SIGMA):
    if f <= 0:
        return 0.0
    return _norm_cdf((-threshold / f - mu) / sigma)


def optimal_f(limit=0.30, mu=MU, sigma=SIGMA):
    """Kelly recortado por el límite CVaR supuesto."""
    if limit < 0:
        raise ValueError("límite CVaR supuesto >= 0")
    f_kelly = mu / (sigma * sigma)
    tail = tail_loss_per_unit(mu, sigma)
    f_cap = limit / tail if tail > 0 else f_kelly
    return min(f_kelly, f_cap)


def analyze(limit=0.30):
    if limit < 0:
        raise ValueError("límite CVaR supuesto >= 0")
    f_kelly = MU / (SIGMA * SIGMA)
    f_star = optimal_f(limit)
    return {
        "limit": limit, "mu": MU, "sigma": SIGMA,
        "alpha": ALPHA, "z95": Z95,
        "tail_per_unit": tail_loss_per_unit(),
        "f_kelly": f_kelly, "f_star": f_star,
        "binding": f_star < f_kelly,
        "growth_star": growth(f_star),
        "growth_kelly": growth(f_kelly),
        "growth_cost": growth(f_kelly) - growth(f_star),
        "cvar_star": cvar95(f_star),
        "cvar_kelly": cvar95(f_kelly),
        "var_star": var95(f_star),
        "var_kelly": var95(f_kelly),
        "p_loss30_star": prob_loss_over(f_star),
        "p_loss30_kelly": prob_loss_over(f_kelly),
        "ladder": [{"limit": x, "f_star": optimal_f(x),
                    "growth_star": growth(optimal_f(x))}
                   for x in LADDER_LIMITS],
    }
