"""Subastas y pujas de draft (ola 7): teoría de juegos, SIMULADOR etiquetado.

Ningún jugador, liga ni subasta real: valores uniformes de libro de texto
para enseñar dos ideas que sí aparecen en un auction draft / FAAB y en
cualquier puja por un activo:

1. Valor privado, primer precio, n postores con valores U[0, Vmax]: la puja
   de equilibrio es b = v*(n-1)/n (sombrear: pujar tu valor gana siempre
   que ganas y no deja excedente). P(ganar|b) contra rivales en equilibrio
   y excedente esperado (v-b)*P(ganar) son analíticos.
2. Valor común (el jugador vale lo mismo para todos, cada quien ve una
   señal ruidosa): ganar es mala noticia, tu señal fue la más optimista.
   Simulación con semilla (mulberry32, igual que kelly/ y docs/auction.js):
   pujar tu señal pierde en esperanza (maldición del ganador); sombrear un
   monto fijo lo corrige parcialmente. El sombreado "óptimo" aquí es
   ilustrativo, no una estrategia recomendada.
Educación únicamente; no es consejo de apuesta ni de inversión.
"""
from kelly.kelly import Mulberry32

VMAX = 100.0


def optimal_bid(value, n_bidders, vmax=VMAX):
    """Equilibrio simétrico primer precio, valores U[0, vmax]: v*(n-1)/n."""
    if n_bidders < 2:
        raise ValueError("n_bidders >= 2")
    return value * (n_bidders - 1) / n_bidders


def win_prob(bid, n_bidders, vmax=VMAX):
    """P(ganar) si los n-1 rivales pujan en equilibrio con valores U[0,vmax]:
    rival puja < bid  <=>  su valor < bid*n/(n-1)."""
    if bid <= 0:
        return 0.0
    p_one = min(1.0, bid * n_bidders / ((n_bidders - 1) * vmax))
    return p_one ** (n_bidders - 1)


def analyze_private(value, n_bidders, shade_frac, vmax=VMAX):
    """Tu puja = value*(1-shade_frac); compara contra la de equilibrio."""
    bid = value * (1.0 - shade_frac)
    opt = optimal_bid(value, n_bidders, vmax)
    return {
        "bid": bid, "optimal_bid": opt,
        "optimal_shade": 1.0 / n_bidders,
        "p_win": win_prob(bid, n_bidders, vmax),
        "expected_surplus": (value - bid) * win_prob(bid, n_bidders, vmax),
        "p_win_optimal": win_prob(opt, n_bidders, vmax),
        "expected_surplus_optimal":
            (value - opt) * win_prob(opt, n_bidders, vmax),
    }


def simulate_winners_curse(n_bidders=8, noise=20.0, shade=15.0,
                           trials=20000, seed=42):
    """Valor común V~U[0,100]; señal_i = V + U[-noise, noise]. Tú pujas
    señal - shade en primer precio contra rivales que pujan su señal.
    Devuelve P(ganar) y ganancia media condicional a ganar (V - puja):
    con shade=0 debe salir negativa (maldición del ganador)."""
    rng = Mulberry32(seed)
    wins = profit = 0.0
    for _ in range(trials):
        value = VMAX * rng.random()
        my_signal = value + (2 * rng.random() - 1) * noise
        my_bid = my_signal - shade
        rival_best = max(value + (2 * rng.random() - 1) * noise
                         for _ in range(n_bidders - 1))
        if my_bid > rival_best:
            wins += 1
            profit += value - my_bid
    return {"p_win": wins / trials,
            "mean_profit_if_win": profit / wins if wins else 0.0,
            "expected_profit": profit / trials}
