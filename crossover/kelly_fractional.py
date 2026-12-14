"""Kelly fraccional: tabla de robustez (ola 24), simulador.

SIMULADOR ETIQUETADO: ninguna casa, cuota ni probabilidad
real. Kelly completo maximiza el crecimiento log g(f) si p
se conoce; la ola 18 mostró que p se estima y el plug-in
sobre-apuesta. Aquí la pregunta es la tabla completa: para
fracciones lambda de Kelly completo (1, 3/4, 1/2, 1/4, 1/10)
calculadas con p supuesta, ¿cuánto crecimiento queda si la
p verdadera es menor (error de sobreestimación de 0 a 5 pp)?
Todo exacto: g(f) = p ln(1+b f) + (1-p) ln(1-f), su SD por
apuesta y el multiplicador mediano tras 250 apuestas,
exp(250 g). Sin Monte Carlo: la tabla es la fórmula.

Titular con supuestos por defecto (p supuesta 55 %, cuota
2,00, Kelly completo 10 %): si p acierta, medio Kelly
retiene el 75 % del crecimiento máximo (0,375 % contra
0,501 % por apuesta) con la mitad de SD, y un cuarto
retiene el 44 %. Si la verdad es 52 % (sobreestimar 3 pp),
Kelly completo crece NEGATIVO (-0,101 %/apuesta) pese a
haber ventaja, mientras medio Kelly crece +0,075 %, casi
el máximo alcanzable con la p verdadera (+0,080 %), y un
cuarto +0,069 %. La asimetría es la lección: pasarse de
tamaño castiga mucho más que quedarse corto, y la fracción
es el seguro contra tu propio error de estimación. Enlaces:
shrinkage (ola 18, la fracción con fundamento bayesiano) y
límites de la casa (ola 19). Educación, no consejo.
"""
import math

LAMBDAS = (1.0, 0.75, 0.5, 0.25, 0.1)
ERRORS = (0.0, 0.01, 0.02, 0.03, 0.04, 0.05)


def kelly_full(p, odds):
    if odds <= 1.0 or not 0.0 < p < 1.0:
        raise ValueError("cuota > 1 y p en (0,1)")
    b = odds - 1.0
    return max(0.0, (b * p - (1.0 - p)) / b)


def growth(f, p, odds):
    if f <= 0.0:
        return 0.0
    if f >= 1.0:
        return -math.inf
    return p * math.log(1.0 + (odds - 1.0) * f) \
        + (1.0 - p) * math.log(1.0 - f)


def log_sd(f, p, odds):
    """SD del log-retorno por apuesta a fracción f."""
    if f <= 0.0:
        return 0.0
    mu = growth(f, p, odds)
    up = math.log(1.0 + (odds - 1.0) * f)
    down = math.log(1.0 - f)
    return math.sqrt(p * (up - mu) ** 2
                     + (1.0 - p) * (down - mu) ** 2)


def analyze(p_hat=0.55, odds=2.0, error=0.03, n_bets=250):
    if not 0.0 < p_hat < 1.0 or odds <= 1.0:
        raise ValueError("p en (0,1), cuota > 1")
    if not 0.0 <= error < p_hat or n_bets < 1:
        raise ValueError("error en [0, p), apuestas >= 1")
    f_full = kelly_full(p_hat, odds)
    p_true = p_hat - error
    g_max_true = growth(kelly_full(p_true, odds), p_true, odds)
    rows = []
    for lam in LAMBDAS:
        f = lam * f_full
        g_hat = growth(f, p_hat, odds)
        g_true = growth(f, p_true, odds)
        rows.append({
            "lambda": lam, "f": f,
            "g_if_right": g_hat,
            "share_of_max_if_right": g_hat
            / growth(f_full, p_hat, odds)
            if growth(f_full, p_hat, odds) > 0 else 0.0,
            "g_true": g_true,
            "share_of_max_true": g_true / g_max_true
            if g_max_true > 0 else 0.0,
            "sd_true": log_sd(f, p_true, odds),
            "median_multiplier": math.exp(n_bets * g_true),
        })
    table = []
    for err in ERRORS:
        pt = p_hat - err
        table.append({
            "error": err, "p_true": pt,
            "g_by_lambda": [growth(lam * f_full, pt, odds)
                            for lam in LAMBDAS],
        })
    return {
        "p_hat": p_hat, "odds": odds, "error": error,
        "p_true": p_true, "n_bets": n_bets,
        "f_full": f_full,
        "g_max_hat": growth(f_full, p_hat, odds),
        "g_max_true": g_max_true,
        "f_true_optimal": kelly_full(p_true, odds),
        "rows": rows, "table": table,
        "full": rows[0], "half": rows[2], "quarter": rows[3],
    }
