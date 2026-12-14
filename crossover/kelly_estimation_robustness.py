"""Kelly fracciónal robusto al error de estimación (ola 36).

SIMULADOR ETIQUETADO: ningúna casa, cuota ni probabilidad
real. Distinto de la ola 24 (tabla determinista: si la p
verdadera es X pp menor, cuánto crece cada fracción) y de
la 18 (shrinkage bayesiaño de un p-hat concreto): aqui el
error es una DISTRIBUCION supuesta. p-hat supuesta 55 % a
cuota supuesta 2,00 (Kelly pleno supuesto f=10 %); la p
verdadera supuesta se reparte normal con media p-hat y SD
sigma supuesta (error de estimación, 3 pp por defecto).
Como g(f,p) es lineal en p, E[g] no castiga el tamaño: lo
que castiga es la dispersión de g entre mundos posibles.
Por fracción lambda se calcula exacto: E[g], SD de g entre
mundos, P(g<0) supuesta, cuantil 10 % de g y tolerancia
(cuánto puede sobreestimarse p antes de que g<0).

Titular con sigma supuesta 3 pp: Kelly pleno supuesto tiene
E[g] supuesto 0,501 %/apuesta pero P(g<0) supuesta 20,3 %
y cuantil 10 % supuesto -0,271 %; medio Kelly supuesto
baja P(g<0) a 10,6 % supuesta con E[g] 0,375 % supuesto;
un cuarto supuesto, 7,2 % y 0,219 %. La fracción que
maximiza el cuantil 10 % supuesto es lambda=0,23 supuesta, es el Kelly pleno de la p pesimista p-hat-1,28 sigma
supuesta, contra lambda=1 si solo miras E[g] y 0,40 si
maximizas E[g]-SD supuesta. Con sigma supuesta 1 pp el
lambda robusto sube a 0,74 supuesto: la fracción correcta
depende de cuánto puedes estar equivocado, no de una
regla fija tipo medio Kelly. Declarado: normal sin truncar
(con sigma supuesta <=4 pp la masa fuera de [0,1] es
despreciable), p verdadera fija pero desconocida (no se
re-estima entre apuestas), sin costos ni limites.
Educación, no consejo.
"""
import math
from statistics import NormalDist

P_HAT = 0.55
ODDS = 2.0
LAMBDAS = (1.0, 0.75, 0.5, 0.25, 0.1)
LADDER_SIGMA = (0.01, 0.02, 0.03, 0.04)
_ND = NormalDist()
Z10 = _ND.inv_cdf(0.10)


def kelly_full(p, odds=ODDS):
    if odds <= 1.0 or not 0.0 < p < 1.0:
        raise ValueError("cuota > 1 y p en (0,1)")
    b = odds - 1.0
    return max(0.0, (b * p - (1.0 - p)) / b)


def growth(f, p, odds=ODDS):
    if f < 0.0 or f >= 1.0:
        raise ValueError("f supuesto en [0,1)")
    if f == 0.0:
        return 0.0
    return p * math.log(1.0 + (odds - 1.0) * f) \
        + (1.0 - p) * math.log(1.0 - f)


def breakeven_p(f, odds=ODDS):
    """p verdadera minima supuesta para que g(f,p) >= 0."""
    if f <= 0.0 or f >= 1.0:
        raise ValueError("f supuesto en (0,1)")
    up = math.log(1.0 + (odds - 1.0) * f)
    down = math.log(1.0 - f)
    return -down / (up - down)


def _row(lam, sigma, p_hat=P_HAT):
    f = lam * kelly_full(p_hat)
    if f == 0.0:
        return {"lambda": lam, "f": 0.0, "expected_g": 0.0,
                "sd_g": 0.0, "p_negative": 0.0, "q10_g": 0.0,
                "breakeven_p": None, "tolerance": None}
    p_be = breakeven_p(f)
    spread = math.log(1.0 + f) - math.log(1.0 - f)
    return {"lambda": lam, "f": f,
            "expected_g": growth(f, p_hat),
            "sd_g": sigma * spread,
            "p_negative": _ND.cdf((p_be - p_hat) / sigma)
            if sigma > 0 else (1.0 if p_be > p_hat else 0.0),
            "q10_g": growth(f, p_hat + Z10 * sigma),
            "breakeven_p": p_be, "tolerance": p_hat - p_be}


def robust_lambda(sigma, p_hat=P_HAT):
    """Lambda que maximiza el cuantil 10 % supuesto de g.

    Es Kelly pleno evaluado en la p pesimista supuesta
    p-hat + z10*sigma, reescalado al f pleno de p-hat.
    """
    if sigma < 0.0 or not 0.0 < p_hat < 1.0:
        raise ValueError("sigma supuesta >= 0, p en (0,1)")
    p_pess = p_hat + Z10 * sigma
    if p_pess <= 0.5:
        return 0.0
    return kelly_full(p_pess) / kelly_full(p_hat)


def analyze(sigma=0.03, p_hat=P_HAT):
    if sigma < 0.0 or not 0.0 < p_hat < 1.0:
        raise ValueError("sigma supuesta >= 0, p en (0,1)")
    rows = [_row(lam, sigma, p_hat) for lam in LAMBDAS]
    lam_q10 = robust_lambda(sigma, p_hat)
    ladder = [{"sigma": s, "lambda_q10": robust_lambda(s, p_hat),
               "p_negative_full": _row(1.0, s, p_hat)["p_negative"],
               "p_negative_half": _row(0.5, s, p_hat)["p_negative"]}
              for s in LADDER_SIGMA]
    return {"sigma": sigma, "p_hat": p_hat, "odds": ODDS,
            "f_full": kelly_full(p_hat), "rows": rows,
            "full": rows[0], "half": rows[2], "quarter": rows[3],
            "lambda_q10": lam_q10,
            "q10_at_robust": _row(lam_q10, sigma, p_hat)["q10_g"]
            if lam_q10 > 0 else 0.0,
            "p_pessimistic": p_hat + Z10 * sigma,
            "ladder": ladder}
