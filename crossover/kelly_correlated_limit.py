"""Kelly correlacionado con limite agregado (ola 39).

SIMULADOR ETIQUETADO: ninguna casa, cuota, limite ni
correlacion real. Distinto del tope por casa/apuesta de
la ola 22 y de las apuestas simetricas de la ola 13:
aqui hay dos apuestas ASIMETRICAS supuestas (p supuesta
55 % y 54 %, cuota supuesta 2,00 en ambas, correlacion
supuesta rho entre victorias) y un limite AGREGADO
supuesto sobre la exposicion total f1+f2 (limite de
riesgo supuesto 8 % del bankroll supuesto), no un tope
por apuesta. La pregunta ya no es cuanto en total, sino
como repartir un presupuesto de riesgo escaso entre dos
ventajas que se mueven juntas. Optimo por rejilla
determinista de 0,1 pp supuestos, identica en JS.

Titular con supuestos por defecto (rho supuesto 0,5,
limite supuesto 8 %): sin limite el optimo supuesto es
8 % + 4 % (total supuesto 12 %, g supuesto 0,560 % por
ronda supuesta); con limite el reparto optimo supuesto
es 6 % + 2 % (g supuesto 0,500 %), no el reparto
proporcional al Kelly independiente supuesto
(4,44 % + 3,56 %, g supuesto 0,488 %) ni todo a la
mejor (8 % + 0 %, g supuesto 0,481 %). Al subir rho
supuesto el reparto se inclina a la apuesta fuerte:
con rho supuesto 0,8 la debil supuesta (+EV sola) sale
del portafolio supuesto (8 % + 0 %). Con rho supuesto
negativo el limite muerde mas: el optimo libre supuesto
supera 25 % total supuesto. Declarado: p supuestas
conocidas, que es justo lo que nadie conoce. Educacion,
no consejo de apuesta.
"""
import math

P1 = 0.55
P2 = 0.54
RHO = 0.5
LIMIT = 0.08
STEP = 0.001
LADDER_RHO = (-0.3, 0.0, 0.3, 0.5, 0.8)
LADDER_LIMIT = (0.04, 0.06, 0.08, 0.10, 0.14)


def joint_probs(rho=RHO, p1=P1, p2=P2):
    cov = rho * math.sqrt(p1 * (1 - p1) * p2 * (1 - p2))
    probs = (p1 * p2 + cov, p1 * (1 - p2) - cov,
             (1 - p1) * p2 - cov,
             (1 - p1) * (1 - p2) + cov)
    if min(probs) < -1e-12:
        raise ValueError("rho supuesto no factible")
    return probs


def growth(f1, f2, rho=RHO):
    if f1 < 0 or f2 < 0 or f1 + f2 >= 1:
        raise ValueError("fracciones supuestas en [0,1)")
    p11, p10, p01, p00 = joint_probs(rho)
    return (p11 * math.log(1 + f1 + f2)
            + p10 * math.log(1 + f1 - f2)
            + p01 * math.log(1 - f1 + f2)
            + p00 * math.log(1 - f1 - f2))


def _optimum(rho, limit):
    cap = 0.30 if limit is None else limit
    best = (-1e9, 0.0, 0.0)
    n = int(round(cap / STEP))
    for i in range(n + 1):
        for j in range(n + 1 - i):
            f1, f2 = i * STEP, j * STEP
            g = growth(f1, f2, rho)
            if g > best[0]:
                best = (g, f1, f2)
    return {"f1": best[1], "f2": best[2],
            "total": best[1] + best[2], "growth": best[0]}


def analyze(rho=RHO, limit=LIMIT):
    if not -1.0 <= rho <= 1.0 or not 0 < limit < 1:
        raise ValueError("rho/limite supuestos fuera de rango")
    joint_probs(rho)
    capped = _optimum(rho, limit)
    free = _optimum(rho, None)
    k1, k2 = 2 * P1 - 1, 2 * P2 - 1
    naive = {"f1": limit * k1 / (k1 + k2),
             "f2": limit * k2 / (k1 + k2)}
    naive["growth"] = growth(naive["f1"], naive["f2"], rho)
    all_best = {"f1": limit, "f2": 0.0,
                "growth": growth(limit, 0.0, rho)}
    equal = {"f1": limit / 2, "f2": limit / 2,
             "growth": growth(limit / 2, limit / 2, rho)}
    return {"rho": rho, "limit": limit, "p1": P1, "p2": P2,
            "independent": (k1, k2), "capped": capped,
            "free": free, "naive_scaled": naive,
            "all_best": all_best, "equal": equal,
            "ladder_rho": [dict(rho=r, **_optimum(r, limit))
                           for r in LADDER_RHO],
            "ladder_limit": [dict(limit=lim,
                                  **_optimum(rho, lim))
                             for lim in LADDER_LIMIT]}
