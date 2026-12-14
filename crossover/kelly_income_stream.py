"""Kelly con flujo de ingresos / capital humano (ola 29).

SIMULACIÓN ETIQUETADA: ninguna casa, cuota, probabilidad ni
ingreso real (bloqueo de cuotas sin cambios; el capital
humano del atleta es la ola 8). Kelly clásico trata el
bankroll como toda tu riqueza; si además entra un ingreso
seguro y por periodo igual a y veces el bankroll, la riqueza
final es 1+bf+y si ganas y 1-f+y si pierdes, y maximizar
E[ln] da una identidad exacta: f* = f_Kelly*(1+y). Con
p supuesta 55 % y cuota supuesta 2,00 (f_Kelly supuesto
10 %) e y supuesto 5 %: f* = 10,50 % del bankroll líquido.

Capitalizando el flujo: si el valor presente de tus ingresos
futuros (capital humano H, ola 8) es H/B veces el bankroll
líquido B, el stake Kelly es f_Kelly*(B+H), o sea
f_Kelly*(1+H/B) como fracción del líquido: con H/B supuesto
1, el 20 % del líquido (sigue siendo 10 % de la riqueza
total); con H/B supuesto 9 sería el 100 % del líquido y la
restricción de liquidez manda. Declarado fuera: el ingreso
no es seguro ni líquido, puede caer justo cuando pierdes
(correlación, ola 28) y no paga una pérdida hoy; por eso el
simulador capa en el líquido y la fracción de riqueza total
nunca cambia. Educación, no consejo de apuesta.
"""
import math

P = 0.55
ODDS = 2.00
LADDER_H = (0.0, 0.5, 1.0, 2.0, 5.0, 9.0)


def kelly_fraction(p=P, odds=ODDS):
    if not 0.0 < p < 1.0 or odds <= 1.0:
        raise ValueError("p en (0,1), cuota > 1")
    b = odds - 1.0
    return (b * p - (1.0 - p)) / b


def growth(f, income_ratio, p=P, odds=ODDS):
    """E[ln(riqueza final)] con ingreso seguro y por periodo."""
    if income_ratio < 0.0 or f < 0.0 or 1.0 - f + income_ratio <= 0:
        raise ValueError("ingreso >= 0 y riqueza final positiva")
    b = odds - 1.0
    return (p * math.log(1.0 + b * f + income_ratio)
            + (1.0 - p) * math.log(1.0 - f + income_ratio))


def optimal_f(income_ratio, p=P, odds=ODDS):
    """Identidad exacta f* = f_Kelly*(1+y), sin ventaja -> 0."""
    if income_ratio < 0.0:
        raise ValueError("ingreso no negativo")
    return max(0.0, kelly_fraction(p, odds)) * (1.0 + income_ratio)


def analyze(income_ratio=0.05, human_ratio=1.0, p=P, odds=ODDS):
    if human_ratio < 0.0:
        raise ValueError("capital humano no negativo")
    f_naive = max(0.0, kelly_fraction(p, odds))
    f_star = optimal_f(income_ratio, p, odds)
    f_liquid = f_naive * (1.0 + human_ratio)
    ladder = []
    for h in LADDER_H:
        frac = f_naive * (1.0 + h)
        ladder.append({"human_ratio": h,
                       "f_of_liquid": frac,
                       "f_capped": min(frac, 1.0),
                       "liquidity_binds": frac > 1.0})
    return {"p": p, "odds": odds,
            "income_ratio": income_ratio,
            "human_ratio": human_ratio,
            "f_naive": f_naive, "f_star": f_star,
            "growth_star": growth(f_star, income_ratio, p, odds),
            "growth_naive": growth(f_naive, income_ratio, p, odds),
            "f_of_liquid": f_liquid,
            "f_capped": min(f_liquid, 1.0),
            "liquidity_binds": f_liquid > 1.0,
            "human_ratio_full_liquid": (1.0 / f_naive - 1.0
                                        if f_naive > 0 else None),
            "ladder": ladder}
