"""Seguro del atleta: capital humano concentrado y riesgo de ruina de carrera.

MODELO ILUSTRATIVO, sin datos de ningún atleta real. Una carrera vale V
(valor presente de los ingresos deportivos). Cada temporada hay prob. p de
una lesión que termina la carrera; si ocurre en algún momento (prob.
P = 1-(1-p)^n) se pierde una fracción L de V (simplificación declarada: no
depende de cuándo ocurra). Una póliza cubre la fracción c de esa pérdida;
prima justa = P*c*L*V, prima con recargo = (1+lambda)*justa, pagada por
adelantado. Comparamos equivalentes ciertos CRRA con riqueza base W.
Educación únicamente; no es consejo de seguros ni financiero.
"""


def career_ruin_prob(p_season, seasons):
    """P(al menos una lesión que termina la carrera en n temporadas)."""
    return 1.0 - (1.0 - p_season) ** seasons


def _utility(w, gamma):
    if gamma == 1.0:
        import math
        return math.log(w)
    return w ** (1.0 - gamma) / (1.0 - gamma)


def _certainty_equivalent(outcomes, gamma):
    """outcomes: [(prob, riqueza)]. CE = u^-1(E[u(W))]; gamma=0 -> media."""
    if gamma == 0.0:
        return sum(p * w for p, w in outcomes)
    eu = sum(p * _utility(w, gamma) for p, w in outcomes)
    if gamma == 1.0:
        import math
        return math.exp(eu)
    return ((1.0 - gamma) * eu) ** (1.0 / (1.0 - gamma))


def analyze(p_season, seasons, career_value, loss_fraction, coverage,
            loading, gamma, base_wealth=0.0):
    """Todo en las unidades monetarias del lector (p. ej. $M)."""
    P = career_ruin_prob(p_season, seasons)
    loss = loss_fraction * career_value
    indemnity = coverage * loss
    fair_premium = P * indemnity
    premium = (1.0 + loading) * fair_premium
    w = base_wealth + career_value
    uninsured = [(1 - P, w), (P, w - loss)]
    insured = [(1 - P, w - premium), (P, w - loss + indemnity - premium)]
    ce_un = _certainty_equivalent(uninsured, gamma)
    ce_in = _certainty_equivalent(insured, gamma)
    # Prima máxima que aún deja CE_asegurado >= CE_sin: bisección.
    lo, hi = 0.0, indemnity  # pagar más que la indemnización nunca conviene
    for _ in range(80):
        mid = (lo + hi) / 2
        ce = _certainty_equivalent(
            [(1 - P, w - mid), (P, w - loss + indemnity - mid)], gamma)
        if ce >= ce_un:
            lo = mid
        else:
            hi = mid
    return {
        "ruin_prob": P, "expected_loss": P * loss,
        "fair_premium": fair_premium, "premium": premium,
        "ce_uninsured": ce_un, "ce_insured": ce_in,
        "ce_gain": ce_in - ce_un, "max_premium": lo,
    }
