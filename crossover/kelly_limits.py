"""Kelly con límite de stake de la casa (ola 19).

SIMULADOR ETIQUETADO, sin cuotas ni límites reales de ninguna
casa. Kelly (ola 1) supone que puedes apostar f*·bankroll;
una casa con stake máximo en dólares rompe la proporcionalidad:
f_usada = mín(f*, tope/bankroll). El tope nunca aumenta el
riesgo, recorta tamaño, pero su costo en crecimiento es
convexo y dinámico: si el bankroll crece, el mismo tope en
dólares es una fracción cada vez menor (el límite aprieta más
justo cuando ganas); si cae, el tope deja de morder.

Titular con supuestos por defecto (p=55 %, cuota 2,00,
bankroll $10.000, tope supuesto $500): Kelly manda 10,0 %
($1.000), el tope lo deja en 5,0 %, medio Kelly forzado -,
el EV por apuesta se parte a la mitad ($100 → $50) pero el
crecimiento log solo cae al 74,9 % del libre (g 0,375 % vs
0,501 % por apuesta): duplicar el bankroll tarda ~185
apuestas en vez de ~138. Con el bankroll en $20.000 el mismo
tope es 2,5 % y g cae al 43,7 %; en $5.000 el tope ya no
muerde. Educación, no consejo.
"""
import math

from .kelly_shrinkage import growth, kelly_fraction


def analyze(p=0.55, odds=2.0, bankroll=10000.0, max_stake=500.0):
    if not 0.0 < p < 1.0 or odds <= 1.0 or bankroll <= 0 \
            or max_stake <= 0:
        raise ValueError("supuestos fuera de rango")
    f_star = kelly_fraction(p, odds)
    f_cap = max_stake / bankroll
    f_used = min(f_star, f_cap)
    g_free, g_used = growth(f_star, p, odds), growth(f_used, p, odds)
    edge = p * odds - 1.0
    ladder = []
    for mult in (0.5, 1.0, 2.0, 4.0):
        bank = bankroll * mult
        f = min(f_star, max_stake / bank)
        ladder.append({"bankroll": bank, "f_used": f,
                       "stake": f * bank,
                       "growth": growth(f, p, odds),
                       "binds": max_stake / bank < f_star - 1e-12})
    return {
        "p": p, "odds": odds, "bankroll": bankroll,
        "max_stake": max_stake, "edge": edge,
        "f_star": f_star, "stake_star": f_star * bankroll,
        "f_cap": f_cap, "f_used": f_used,
        "stake_used": f_used * bankroll,
        "binds": f_cap < f_star,
        "growth_free": g_free, "growth_used": g_used,
        "growth_ratio": g_used / g_free if g_free > 0 else 1.0,
        "ev_free": f_star * bankroll * edge,
        "ev_used": f_used * bankroll * edge,
        "bets_to_double_free": math.log(2) / g_free
        if g_free > 0 else math.inf,
        "bets_to_double_used": math.log(2) / g_used
        if g_used > 0 else math.inf,
        "bankroll_no_bind": max_stake / f_star if f_star > 0
        else math.inf,
        "ladder": ladder,
    }
