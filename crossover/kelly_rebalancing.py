"""Kelly con rebalanceo discreto y costos (ola 33), simulación.

SIMULACIÓN ETIQUETADA: ningún activo real. Kelly continuo
supuesto mu=8 %/periodo, sigma supuesta 20 % (olas
30-32): sin fricción f*=2,00x y g=8,00 % supuestos. Pero
mantener f exige rebalancear: entre rebalanceos separados
tau (fracción supuesta del periodo) el peso deriva, y cada
rebalanceo paga un costo proporcional supuesto kappa
sobre el nocional operado. Aproximación declarada de
segundo orden, válida para tau chico (<=0,25):

  g(f) = f*mu - 0,5*f^2*sigma^2
         - kappa*|f(1-f)|*sigma*sqrt(2/(pi*tau))   (costo)
         - 0,5*sigma^2*(f(1-f))^2*tau              (deriva)

El costo por periodo explota si tau -> 0 (rebalancear
continuo con costo proporcional es imposible) y la deriva
crece con tau: hay un tau interior óptimo. Titular con
kappa supuesta 0,50 % y tau supuesto 1/12 (mensual si el
periodo es un año supuesto): f* baja 2,00x -> 1,64x y el
crecimiento supuesto es 7,27 % contra 6,78 % del ingenuo
que mantiene 2,00x pagando los mismos costos supuestos.
Semanal supuesto (tau=1/52) rinde menos (7,10 % supuesto,
manda el costo) y trimestral supuesto (tau=0,25) también
(7,10 %, manda la deriva): la U del rebalanceo. Límites:
aproximación, no simulación de trayectorias; kappa
proporcional sin spread fijo ni impacto; mu/sigma
supuestos constantes. Educación, no consejo.
"""
import math

MU, SIGMA = 0.08, 0.20
LADDER_TAU = (1.0 / 52.0, 1.0 / 12.0, 0.25)
LADDER_LABELS = ("semanal supuesto", "mensual supuesto",
                 "trimestral supuesto")


def _check(f, kappa, tau, sigma):
    if f < 0 or kappa < 0 or tau <= 0 or tau > 0.25 \
            or sigma <= 0:
        raise ValueError("supuestos fuera de rango")


def cost_drag(f, kappa, tau, sigma=SIGMA):
    _check(f, kappa, tau, sigma)
    return (kappa * abs(f * (1.0 - f)) * sigma
            * math.sqrt(2.0 / (math.pi * tau)))


def drift_penalty(f, tau, sigma=SIGMA):
    _check(f, 0.0, tau, sigma)
    return 0.5 * sigma * sigma * (f * (1.0 - f)) ** 2 * tau


def growth(f, kappa, tau, mu=MU, sigma=SIGMA):
    _check(f, kappa, tau, sigma)
    return (f * mu - 0.5 * f * f * sigma * sigma
            - cost_drag(f, kappa, tau, sigma)
            - drift_penalty(f, tau, sigma))


def optimal_f(kappa, tau, mu=MU, sigma=SIGMA):
    """Rejilla declarada f=0..3 paso 0,001 (idéntica en JS)."""
    _check(0.0, kappa, tau, sigma)
    return max((i / 1000.0 for i in range(3001)),
               key=lambda f: growth(f, kappa, tau, mu, sigma))


def optimal_tau(f, kappa, sigma=SIGMA):
    """tau que minimiza costo+deriva a f fijo: (A/2B)^(2/3)."""
    if f < 0 or kappa < 0 or sigma <= 0:
        raise ValueError("supuestos fuera de rango")
    turn = abs(f * (1.0 - f))
    if kappa == 0.0 or turn == 0.0:
        return 0.0
    a = kappa * turn * sigma * math.sqrt(2.0 / math.pi)
    b = 0.5 * sigma * sigma * turn * turn
    return (a / (2.0 * b)) ** (2.0 / 3.0)


def analyze(kappa=0.005, tau=1.0 / 12.0):
    f_star = optimal_f(kappa, tau)
    f_naive = MU / (SIGMA * SIGMA)
    return {
        "kappa": kappa, "tau": tau, "mu": MU, "sigma": SIGMA,
        "f_star": f_star, "f_naive": f_naive,
        "growth_star": growth(f_star, kappa, tau),
        "growth_naive": growth(f_naive, kappa, tau),
        "growth_frictionless": growth(f_naive, 0.0, tau)
        + drift_penalty(f_naive, tau),
        "cost_star": cost_drag(f_star, kappa, tau),
        "drift_star": drift_penalty(f_star, tau),
        "tau_star": optimal_tau(f_star, kappa),
        "ladder": [{"tau": t, "label": label,
                    "f_star": optimal_f(kappa, t),
                    "growth_star": growth(
                        optimal_f(kappa, t), kappa, t)}
                   for t, label in zip(LADDER_TAU,
                                       LADDER_LABELS)],
    }
