"""Kelly con shocks de bankroll correlacionados (ola 28).

SIMULACIÓN ETIQUETADA: ninguna casa, cuota, probabilidad ni
shock real (bloqueo de cuotas sin cambios; la correlación
entre apuestas es la ola 13). Aquí el bankroll no vive solo
de apostar: cada periodo puede sufrir un shock externo
(ingreso, portafolio, gasto) que recorta una fracción del
bankroll, y ese shock puede llegar justo cuando las
apuestas pierden. rho = correlación supuesta entre PERDER
la apuesta y sufrir el shock: rho>0 es malo-malo, rho<0 es
cobertura natural. La conjunta Bernoulli se construye
exacta desde las marginales y rho, y se valida que las
cuatro probabilidades estén en [0,1] (rho factible aquí:
aprox. [-0,30, +0,37]).

Titular con supuestos por defecto (p supuesta 55 %, cuota
supuesta 2,00 -> Kelly ingenuo f=10 %; shock supuesto de
-20 % del bankroll con probabilidad supuesta 10 % por
periodo): con rho=0 el óptimo ya baja a 9,70 % (el shock
independiente también encoge el tamaño); con rho=+0,30
baja a 7,55 % y apostar el 10 % ingenuo pierde crecimiento
(-1,961 %/periodo contra -1,928 % del óptimo, en log);
con rho=-0,30 sube a 11,91 %: si el shock llega cuando
ganas, la apuesta es cobertura y Kelly manda MÁS que el
ingenuo. El tamaño correcto depende de qué más se mueve
con tu bankroll, no solo de la ventaja. Educación.
"""
import math

P = 0.55
ODDS = 2.00
SHOCK_PROB = 0.10
SHOCK_SIZE = 0.20
LADDER_RHO = (-0.30, -0.15, 0.0, 0.15, 0.30)


def joint_probs(rho, p=P, shock_prob=SHOCK_PROB):
    """Conjunta (ganar/perder x shock/no) exacta desde rho.

    rho = corr(perder, shock). Devuelve lista de
    (prob, retorno_apuesta, shock) con retorno +1/-1 a
    cuota 2,00 supuesta.
    """
    if not 0.0 < p < 1.0 or not 0.0 < shock_prob < 1.0:
        raise ValueError("probabilidades en (0,1)")
    pl = 1.0 - p
    p_lose_shock = pl * shock_prob + rho * math.sqrt(
        pl * p * shock_prob * (1.0 - shock_prob))
    p_win_shock = shock_prob - p_lose_shock
    rows = [(p - p_win_shock, 1.0, 0.0),
            (p_win_shock, 1.0, 1.0),
            (pl - p_lose_shock, -1.0, 0.0),
            (p_lose_shock, -1.0, 1.0)]
    if any(prob < -1e-12 or prob > 1.0 + 1e-12
           for prob, _, _ in rows):
        raise ValueError("rho no factible con estas marginales")
    return rows


def growth(f, rho, p=P, shock_prob=SHOCK_PROB,
           shock_size=SHOCK_SIZE):
    """Crecimiento log esperado por periodo a fracción f."""
    if f < 0.0 or not 0.0 <= shock_size < 1.0:
        raise ValueError("f >= 0 y shock en [0,1)")
    total = 0.0
    for prob, ret, shock in joint_probs(rho, p, shock_prob):
        wealth = 1.0 + f * ret - shock_size * shock
        if wealth <= 0.0:
            return -math.inf
        total += prob * math.log(wealth)
    return total


def optimal_f(rho, p=P, shock_prob=SHOCK_PROB,
              shock_size=SHOCK_SIZE):
    """Óptimo por búsqueda dorada (g es cóncava en f)."""
    lo, hi = 0.0, 0.60
    invphi = (math.sqrt(5.0) - 1.0) / 2.0
    c = hi - invphi * (hi - lo)
    d = lo + invphi * (hi - lo)
    for _ in range(200):
        if growth(c, rho, p, shock_prob, shock_size) \
                < growth(d, rho, p, shock_prob, shock_size):
            lo = c
        else:
            hi = d
        c = hi - invphi * (hi - lo)
        d = lo + invphi * (hi - lo)
    return (lo + hi) / 2.0


def analyze(rho=0.30, p=P, shock_prob=SHOCK_PROB,
            shock_size=SHOCK_SIZE):
    naive = (p * (ODDS - 1.0) - (1.0 - p)) / (ODDS - 1.0)
    f_star = optimal_f(rho, p, shock_prob, shock_size)
    ladder = []
    for r in LADDER_RHO:
        f_r = optimal_f(r, p, shock_prob, shock_size)
        ladder.append({"rho": r, "f_star": f_r,
                       "growth_star": growth(
                           f_r, r, p, shock_prob, shock_size),
                       "growth_naive": growth(
                           naive, r, p, shock_prob, shock_size)})
    return {"rho": rho, "p": p, "odds": ODDS,
            "shock_prob": shock_prob, "shock_size": shock_size,
            "naive_f": naive, "f_star": f_star,
            "growth_star": growth(f_star, rho, p, shock_prob,
                                  shock_size),
            "growth_naive": growth(naive, rho, p, shock_prob,
                                   shock_size),
            "growth_no_bet": growth(0.0, rho, p, shock_prob,
                                    shock_size),
            "joint": joint_probs(rho, p, shock_prob),
            "ladder": ladder}
