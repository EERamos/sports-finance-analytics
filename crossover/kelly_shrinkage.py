"""Kelly con error de estimación: plug-in vs shrinkage (ola 18).

SIMULADOR ETIQUETADO, sin cuotas ni resultados reales. Kelly
(ola 1) trata p como conocida; en la práctica p se estima de
una muestra y el plug-in f(p̂) sobre-apuesta sistemáticamente
porque f es convexa en el error hacia arriba. La corrección
bayesiana: prior Beta con media p0 (p. ej. la probabilidad
justa del mercado) y fuerza s (pseudo-observaciones), datos
k aciertos en n, posterior media p̃ = (k + p0·s)/(n + s), shrinkage hacia el prior, y stake f(p̃). Se comparan plug-in,
shrinkage y medio Kelly plug-in por su crecimiento log g(f)
evaluado en p̃ (la mejor estimación honesta disponible;
declarado: si la verdad fuera p̂, el plug-in ganaría, ese es
justo el sesgo de selección que el shrinkage corrige).

Titular con supuestos por defecto (p̂=58 % en n=50, prior
50 % con fuerza 100, cuota 2,00): p̃=52,7 % (SD posterior
4,1 pp), plug-in manda 16,0 % del bankroll y su crecimiento
en p̃ es NEGATIVO (−0,44 % por apuesta) pese a la ventaja
real; shrinkage manda 5,3 % y crece +0,14 %; medio Kelly
plug-in (8,0 %) crece +0,11 %: el shrinkage bayesiano es el
Kelly fraccionario con fundamento. Educación, no consejo.
"""
import math


def kelly_fraction(p, odds):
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


def analyze(p_hat=0.58, n=50, prior_mean=0.50, prior_strength=100,
            odds=2.0):
    if not 0.0 < p_hat < 1.0 or n <= 0 or prior_strength < 0 \
            or not 0.0 < prior_mean < 1.0 or odds <= 1.0:
        raise ValueError("supuestos fuera de rango")
    k = p_hat * n
    a = k + prior_mean * prior_strength
    b = (n - k) + (1.0 - prior_mean) * prior_strength
    p_post = a / (a + b)
    sd_post = math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1.0)))
    f_plugin = kelly_fraction(p_hat, odds)
    f_shrink = kelly_fraction(p_post, odds)
    f_half = f_plugin / 2.0
    return {
        "p_hat": p_hat, "n": n, "prior_mean": prior_mean,
        "prior_strength": prior_strength, "odds": odds,
        "p_post": p_post, "sd_post": sd_post,
        "shrink_weight_data": n / (n + prior_strength),
        "f_plugin": f_plugin, "f_shrink": f_shrink,
        "f_half_plugin": f_half,
        "g_plugin_at_post": growth(f_plugin, p_post, odds),
        "g_shrink_at_post": growth(f_shrink, p_post, odds),
        "g_half_at_post": growth(f_half, p_post, odds),
        "g_plugin_at_hat": growth(f_plugin, p_hat, odds),
        "edge_post": p_post * odds - 1.0,
    }
