"""Kelly después de impuestos y comisiones (ola 20).

SIMULADOR ETIQUETADO: ninguna jurisdicción, casa ni tasa real;
impuesto y comisión son supuestos del lector. Kelly (ola 1)
supone que ganar paga b por unidad apostada y perder cuesta 1.
Con impuesto tau sobre la ganancia neta de cada apuesta
(retención por apuesta, SIN compensación de pérdidas, el caso
duro, declarado: un impuesto anual sobre el beneficio neto con
compensación draga menos) y comisión fee como % del stake
pagada siempre, los pagos por unidad son:

    ganar:  A = b*(1-tau) - fee      perder: B = 1 + fee
    g(f) = p*ln(1 + f*A) + q*ln(1 - f*B)
    f*   = (p*A - q*B) / (A*B)       (si p*A > q*B; si no, cero)

El drag es asimétrico: el impuesto recorta solo el lado bueno
y la comisión encarece ambos, así que la ventaja bruta que
sobrevive es mucho menor que la que se ve. Titular con
supuestos por defecto (p=55 %, cuota 2,00, tau=10 % supuesto,
fee=0,5 % del stake supuesta): Kelly bruto manda 10,0 % y
crece 0,501 %/apuesta; después del drag el óptimo cae a
4,4 % y el crecimiento a 0,089 %, el 17,8 % del bruto, y
apostar el 10,0 % ingenuo crece NEGATIVO (-0,052 %/apuesta)
aunque el EV neto por unidad sigue positivo (+4,0 % del
stake). La ventaja deja de existir con tau >= 17,3 % a estos
supuestos. Educación, no consejo fiscal ni de apuesta.
"""
import math

from .kelly_shrinkage import growth, kelly_fraction


def net_growth(f, p, odds, tax=0.10, fee=0.005):
    """g(f) con pagos A (ganar) y B (perder) tras impuesto/comisión."""
    if f <= 0:
        return 0.0
    a = (odds - 1.0) * (1.0 - tax) - fee
    b_loss = 1.0 + fee
    if 1.0 + f * a <= 0 or 1.0 - f * b_loss <= 0:
        return -math.inf
    return p * math.log(1.0 + f * a) \
        + (1.0 - p) * math.log(1.0 - f * b_loss)


def analyze(p=0.55, odds=2.0, tax=0.10, fee=0.005):
    if not 0.0 < p < 1.0 or odds <= 1.0 \
            or not 0.0 <= tax < 1.0 or fee < 0.0:
        raise ValueError("supuestos fuera de rango")
    b = odds - 1.0
    a = b * (1.0 - tax) - fee
    b_loss = 1.0 + fee
    f_gross = kelly_fraction(p, odds)
    ev_net = p * a - (1.0 - p) * b_loss
    f_net = max(0.0, ev_net / (a * b_loss)) if a > 0 else 0.0
    g_gross = growth(f_gross, p, odds)
    g_net = net_growth(f_net, p, odds, tax, fee)
    g_naive = net_growth(f_gross, p, odds, tax, fee)
    # tau de equilibrio: p*(b*(1-tau)-fee) = q*(1+fee)
    tax_breakeven = 1.0 - (fee + (1.0 - p) * b_loss / p) / b
    ladder = []
    for tau in (0.0, 0.05, 0.10, 0.15, 0.20, 0.30):
        aa = b * (1.0 - tau) - fee
        ev = p * aa - (1.0 - p) * b_loss
        f = max(0.0, ev / (aa * b_loss)) if aa > 0 else 0.0
        ladder.append({"tax": tau, "f_net": f,
                       "growth_net": net_growth(f, p, odds, tau, fee),
                       "ev_net": ev})
    return {
        "p": p, "odds": odds, "tax": tax, "fee": fee,
        "payoff_win": a, "payoff_loss": b_loss,
        "edge_gross": p * odds - 1.0, "ev_net_per_stake": ev_net,
        "f_gross": f_gross, "f_net": f_net,
        "growth_gross": g_gross, "growth_net": g_net,
        "growth_naive_after_drag": g_naive,
        "growth_ratio": g_net / g_gross if g_gross > 0 else 1.0,
        "tax_breakeven": tax_breakeven,
        "bets_to_double_net": math.log(2) / g_net
        if g_net > 0 else math.inf,
        "bets_to_double_gross": math.log(2) / g_gross
        if g_gross > 0 else math.inf,
        "ladder": ladder,
    }
