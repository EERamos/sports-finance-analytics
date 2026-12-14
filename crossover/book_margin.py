"""Margen de la casa según el mercado (ola 9): EDUCACIÓN, sin cuotas reales.

Sin cuotas de ninguna casa (términos de la fuente, ola 2): aritmética
sobre supuestos del lector. La idea que se enseña: el overround no es
una constante de la casa, depende de cuántos resultados hay y de cómo
se reparte el margen.

Modelo del simulador (declarado): la casa añade `shave_pp` puntos
porcentuales de probabilidad implícita a CADA resultado (redondeo y
protección por resultado). Entonces:

  overround = n * shave_pp
  margen    = overround / (1 + overround)   (parte de lo apostado que
                                             la casa espera quedarse si
                                             el libro está equilibrado)
  retorno esperado apostando al azar/proporcional = -margen

Con el mismo shave por resultado, un mercado de 2 vías y uno de futuros
con 20 resultados no cuestan lo mismo: el segundo acumula 10x overround.
Eso -no una conspiración- es por qué los mercados de futuros/campeón
suelen verse tan caros. Límites: en la práctica el margen no se reparte
uniforme (sesgo favorito-longshot, ola 2), el libro no siempre está
equilibrado y la casa también gana/pierde por gestión de riesgo.
Educación, no consejo de apuesta.
"""


def analyze(n_outcomes=2, shave_pp=0.025, favorite_fair=0.50):
    """shave_pp en fracción (0,025 = 2,5 pp por resultado)."""
    if n_outcomes < 2 or shave_pp < 0 or not 0 < favorite_fair < 1:
        raise ValueError("parámetros fuera de rango")
    overround = n_outcomes * shave_pp
    margin = overround / (1 + overround)
    q_fav = favorite_fair + shave_pp
    return {
        "n_outcomes": n_outcomes, "overround": overround,
        "margin": margin,
        "expected_return_proportional": -margin,
        "expected_loss_per_100": 100 * margin,
        "favorite_implied": q_fav,
        "favorite_odds": 1 / q_fav if q_fav < 1 else float("inf"),
        "favorite_fair_odds": 1 / favorite_fair,
        "favorite_expected_return": favorite_fair / q_fav - 1,
        "breakeven_win_rate_favorite": q_fav,
    }


# Ejemplos aritméticos cerrados (cuotas redondas de pizarra, no de una
# casa real): sirven de ancla verificable en tests y en el sitio.
EXAMPLES = {
    "dos_vias_191": (1.91, 1.91),
    "tres_vias": (2.10, 3.30, 3.40),
}


def overround_of(odds):
    return sum(1 / o for o in odds) - 1
