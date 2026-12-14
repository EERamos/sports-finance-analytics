"""Elo contra el mercado (ola 8): educación sobre eficiencia, sin cuotas reales.

Pregunta: tu Elo dice 64 % y el mercado cotiza al favorito a 1,65. ¿Hay
ventaja? Depende de quién tenga razón, y eso no lo sabes por el desacuerdo:
desacuerdo != edge. Sin cuotas reales (términos de la fuente, ola 2): las
cuotas son del lector y el ejemplo es aritmética, no un mercado observado.

Lo que sí se puede calcular sin datos: (1) la probabilidad justa del mercado
quitando el margen proporcionalmente (convención, con su sesgo conocido);
(2) el ROI esperado de apostar al precio del mercado bajo dos hipótesis, si tu modelo es la verdad y si el mercado es la verdad-; (3) qué peso hay
que darle a tu modelo frente al mercado para apenas empatar (la mezcla
p = w*p_modelo + (1-w)*p_mercado iguala 1/cuota); (4) el Brier esperado de
cada pronóstico bajo cada hipótesis. Eficiencia, en llano: el precio ya
incorpora la información pública; para ganarle necesitas información o un
modelo mejor, no solo distinto. Educación, no consejo de apuesta.
"""
import math

from .elo_price import win_prob


def fair_prob(odds_a, odds_b):
    """Probabilidad justa de A: implícita normalizada (convención)."""
    ia, ib = 1.0 / odds_a, 1.0 / odds_b
    return ia / (ia + ib)


def expected_brier(p_forecast, p_true):
    """E[(p - resultado)^2] si la verdad es p_true."""
    return p_true * (1 - p_forecast) ** 2 + (1 - p_true) * p_forecast ** 2


def analyze(elo_diff=100.0, odds_a=1.65, odds_b=2.30):
    """A = jugador con ventaja Elo. Cuotas ilustrativas del lector."""
    p_model = win_prob(1500 + elo_diff, 1500)
    p_market = fair_prob(odds_a, odds_b)
    overround = 1.0 / odds_a + 1.0 / odds_b - 1.0
    breakeven = 1.0 / odds_a
    # Peso w en la mezcla w*modelo + (1-w)*mercado que iguala el empate.
    # None si ni creyendo 100% al modelo (o al mercado) se cruza el empate.
    if p_model == p_market:
        w_star = None
    else:
        w = (breakeven - p_market) / (p_model - p_market)
        w_star = w if 0.0 <= w <= 1.0 else None
    return {
        "p_model": p_model, "p_market": p_market,
        "overround": overround, "breakeven": breakeven,
        "disagreement_pp": (p_model - p_market) * 100,
        "roi_if_model_true": p_model * odds_a - 1.0,
        "roi_if_market_true": p_market * odds_a - 1.0,
        "w_star": w_star,
        "brier_model_if_model_true": expected_brier(p_model, p_model),
        "brier_market_if_model_true": expected_brier(p_market, p_model),
        "brier_model_if_market_true": expected_brier(p_model, p_market),
        "brier_market_if_market_true": expected_brier(p_market, p_market),
        # Kelly si creyeras tu modelo al 100%: la tentación, dimensionada.
        "kelly_if_model_true": max(
            0.0, ((odds_a - 1) * p_model - (1 - p_model)) / (odds_a - 1)),
    }
