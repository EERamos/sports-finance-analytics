"""Futuros y opciones sobre un rating Elo (ola 9): SIMULADOR hipotético.

No existe un mercado real de futuros/opciones sobre Elo: esto es un
ejercicio de estructura. Si lo hubiera, el subyacente no sería un precio
sino un rating, que se mueve en puntos (puede bajar sin suelo en 0 en
términos relativos), así que el modelo natural no es Black-Scholes
lognormal sino Bachelier (normal):

  F = rating + deriva_mensual * meses        (futuro, sin descuento)
  sigma_T = sigma_mensual * sqrt(meses)
  d = (F - K) / sigma_T
  call = (F-K)*Phi(d) + sigma_T*phi(d)       (en puntos de Elo)
  put  = call - (F-K)                        (paridad put-call)
  P(rating_T > K) = Phi(d);  delta_call = Phi(d);  vega = phi(d)*sqrt(T)

Anclas reales citadas (olas 4-8, repo hermano en curso, Sackmann
CC BY-NC-SA 4.0, corte 2026-05-25): Sinner 2.249,6 y sigma mensual
observada de 31-42 puntos entre los 6 jugadores. El strike, la deriva y
el contrato son del lector. Límites declarados: el Elo es suma cero
contra el campo (si uno sube, otros bajan: no hay subyacente invertible
ni arbitraje que fuerce el precio), la volatilidad no es constante
(depende de partidos jugados y de K) y la normal ignora saltos por
lesión/retiro. Educación, no consejo de apuesta ni de inversión.
"""
import math


def _phi(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def _cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def analyze(rating=2249.6, strike=2300.0, sigma_monthly=35.0, months=6,
            drift_monthly=0.0):
    """Precios en puntos de Elo. Sin tasa de descuento (declarado)."""
    if sigma_monthly <= 0 or months <= 0:
        raise ValueError("sigma y meses deben ser positivos")
    forward = rating + drift_monthly * months
    sigma_t = sigma_monthly * math.sqrt(months)
    d = (forward - strike) / sigma_t
    call = (forward - strike) * _cdf(d) + sigma_t * _phi(d)
    put = call - (forward - strike)
    return {
        "forward": forward, "sigma_t": sigma_t, "d": d,
        "call": call, "put": put,
        "p_above_strike": _cdf(d),
        "delta_call": _cdf(d), "delta_put": _cdf(d) - 1,
        "vega_per_sigma_point": _phi(d) * math.sqrt(months),
        # Pago esperado del futuro largo: F - precio pactado (=rating hoy
        # si se pacta sin deriva); con deriva 0 es 0 por construcción.
        "futures_expected_payoff": forward - rating,
        "breakeven_call": strike + call,
        "breakeven_put": strike - put,
    }
