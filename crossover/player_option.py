"""Opción del jugador como put de Black-Scholes (ola 19).

ILUSTRATIVO etiquetado: ningún jugador, contrato ni salario
real; enlaza el portafolio de contratos (ola 9, #contratos).
Una player option es un put que el jugador ejerce si su valor
de mercado al vencimiento S_T cae bajo el salario pactado K:
cobra máx(K - S_T, 0) por encima de su mercado. Una team
option es el call simétrico máx(S_T - K, 0) a favor del
equipo. Con S lognormal (volatilidad supuesta σ), Black-
Scholes da el valor y la probabilidad de ejercicio bajo la
medida neutral al riesgo, una convención de precio, no una
predicción: el subyacente no cotiza, no se puede cubrir, y
cap/impuestos/garantías quedan fuera (declarado).

Titular con supuestos por defecto (S=$20 M, K=$22 M, σ=35 %,
T=1 año, r=4 % supuesto): el put del jugador vale $3,46 M
(17,3 % de S) con P(ejercer) neutral al riesgo 63,0 %; su
valor intrínseco descontado es $1,14 M y el resto, $2,32 M,
es valor tiempo, igual al call del equipo por paridad
put-call. La opción vale aunque hoy parezca fuera de dinero:
con σ=15 % el put baja a $1,88 M y con σ=60 % sube a
$5,44 M. Quien concede la opción regala volatilidad.
Educación, no consejo.
"""
import math


def _norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def analyze(spot=20.0, strike=22.0, vol=0.35, years=1.0,
            rate=0.04):
    if spot <= 0 or strike <= 0 or vol <= 0 or years <= 0:
        raise ValueError("supuestos fuera de rango")
    d1 = (math.log(spot / strike)
          + (rate + vol * vol / 2.0) * years) \
        / (vol * math.sqrt(years))
    d2 = d1 - vol * math.sqrt(years)
    disc = math.exp(-rate * years)
    call = spot * _norm_cdf(d1) - strike * disc * _norm_cdf(d2)
    put = strike * disc * _norm_cdf(-d2) - spot * _norm_cdf(-d1)
    intrinsic_put = max(strike * disc - spot, 0.0)
    return {
        "spot": spot, "strike": strike, "vol": vol,
        "years": years, "rate": rate, "d1": d1, "d2": d2,
        "player_put": put, "team_call": call,
        "put_share_spot": put / spot,
        "p_exercise_player": _norm_cdf(-d2),
        "p_exercise_team": _norm_cdf(d2),
        "intrinsic_put_disc": intrinsic_put,
        "time_value_put": put - intrinsic_put,
        "parity_residual": (call - put) - (spot - strike * disc),
        "expected_salary_if_player_option":
            spot + put,  # mercado + put, en valor presente
    }
