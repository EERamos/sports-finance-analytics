"""Mercado de predicción con creador automático LMSR (ola 12).

SIMULADOR ILUSTRATIVO etiquetado: ningún mercado, plataforma ni
precio real. El LMSR (logarithmic market scoring rule, Hanson) es la
regla clásica de un creador de mercado automatizado para resultados
mutuamente excluyentes. Con q_i acciones vendidas de cada resultado
y parámetro de liquidez b, el costo de pasar de q a q' es
C(q') - C(q) con C(q) = b * ln(sum_i exp(q_i / b)), y el precio
instantáneo del resultado i es softmax(q/b)_i: los precios suman
exactamente 1, sin overround (ola 9: la casa cobra margen; aquí el
creador cobra otra cosa).

La otra cara: el creador subsidia la liquidez. Su pérdida máxima
está acotada y se conoce antes de abrir: b * ln(n) para n
resultados, si arranca en precios uniformes. b grande = precios que
casi no se mueven (impacto bajo) y subsidio grande; b chico = lo
contrario. Comprar q acciones del resultado 1 desde el arranque
uniforme cuesta b * ln((exp(q/b) + n - 1) / n). Conexión con CLV
(ola 5): en un LMSR tu propio tamaño mueve el cierre contra ti; el
precio medio que pagas, no el inicial, es tu línea de entrada.
Educación, no consejo de apuesta ni de inversión.
"""
import math


def analyze(n_outcomes=2, liquidity=100.0, shares=50.0):
    """Compra ilustrativa de `shares` acciones del resultado 1.

    Arranque uniforme (precio 1/n cada uno). Devuelve costo total,
    precio medio, precio marginal tras la compra, impacto en pp y la
    pérdida máxima acotada del creador b*ln(n).
    """
    if n_outcomes < 2 or liquidity <= 0 or shares <= 0:
        raise ValueError("n>=2, b>0, acciones>0")
    b, n, q = liquidity, n_outcomes, shares
    cost = b * math.log((math.exp(q / b) + n - 1) / n)
    marginal_after = math.exp(q / b) / (math.exp(q / b) + n - 1)
    return {"n_outcomes": n, "liquidity_b": b, "shares": q,
            "price_before": 1.0 / n,
            "cost": cost, "avg_price": cost / q,
            "marginal_after": marginal_after,
            "impact_pp": 100.0 * (marginal_after - 1.0 / n),
            "avg_vs_initial_pp": 100.0 * (cost / q - 1.0 / n),
            "max_maker_loss": b * math.log(n),
            "prices_sum": 1.0}
