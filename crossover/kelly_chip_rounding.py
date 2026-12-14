"""Kelly con redondeo a fichas (ola 26), simulador etiquetado.

SIMULADOR ETIQUETADO: ninguna casa, cuota, ficha ni
probabilidad real. Kelly dice un stake en dinero casi
nunca redondo; la mesa solo acepta múltiplos de la ficha.
Tres políticas exactas con g(f) de la ola 24: redondear
al múltiplo más cercano (mitad hacia arriba, declarado),
redondear hacia abajo y hacia arriba. La pregunta: cuánto
crecimiento cuesta la granularidad, y qué lado del
redondeo duele menos.

Titular con supuestos por defecto (p supuesta 55 %,
cuota 2,00, Kelly f=10 %, bankroll supuesto $850, ficha
supuesta $25): el stake Kelly es $85, que no existe en
fichas de $25. Al más cercano (y hacia abajo) son $75,
f=8,82 %, y g retiene el 98,6 % del máximo
(+0,494 %/apuesta contra +0,501 %); hacia arriba son
$100, f=11,76 %, y retiene el 96,9 % (+0,485 %):
pasarse duele más que quedarse corto, como en Kelly
fraccional (ola 24). El error relativo máximo al
redondear al más cercano es ficha/(2*stake): con stake
de $85 y ficha de $25, hasta 14,7 % de tamaño equivocado;
con bankroll diez veces mayor, 1,5 %. La granularidad es
un impuesto al bankroll chico, primo del mínimo de la
ola 25, pero más suave: acota el error en vez de
forzarlo todo a un lado. Educación, no consejo.
"""
import math

LADDER_CHIPS = (1.0, 5.0, 10.0, 25.0, 50.0, 100.0)


def kelly_full(p, odds):
    if odds <= 1.0 or not 0.0 < p < 1.0:
        raise ValueError("cuota > 1 y p en (0,1)")
    b = odds - 1.0
    return max(0.0, (b * p - (1.0 - p)) / b)


def growth(f, p, odds):
    if f <= 0.0:
        return 0.0
    if f >= 1.0:
        return -math.inf
    return p * math.log(1.0 + (odds - 1.0) * f) \
        + (1.0 - p) * math.log(1.0 - f)


def round_chip(stake, chip, mode):
    """Múltiplo de ficha; 'nearest' mitad hacia arriba."""
    if chip <= 0:
        raise ValueError("ficha positiva")
    units = stake / chip
    if mode == "nearest":
        return math.floor(units + 0.5) * chip
    if mode == "down":
        return math.floor(units) * chip
    if mode == "up":
        return math.ceil(units) * chip
    raise ValueError("modo nearest/down/up")


def _policy(bankroll, chip, p, odds, mode):
    f_kelly = kelly_full(p, odds)
    stake_exact = f_kelly * bankroll
    stake = round_chip(stake_exact, chip, mode)
    f = stake / bankroll
    g = growth(f, p, odds)
    g_max = growth(f_kelly, p, odds)
    return {"mode": mode, "chip": chip, "stake_exact": stake_exact,
            "stake": stake, "f": f, "f_kelly": f_kelly,
            "g": g, "g_max": g_max,
            "retained": g / g_max if g_max > 0 else 0.0,
            "size_error": stake / stake_exact - 1.0
            if stake_exact > 0 else 0.0}


def analyze(bankroll=850.0, chip=25.0, p=0.55, odds=2.0):
    if bankroll <= 0 or chip <= 0:
        raise ValueError("bankroll y ficha positivos")
    policies = {mode: _policy(bankroll, chip, p, odds, mode)
                for mode in ("nearest", "down", "up")}
    main = policies["nearest"]
    ladder = [_policy(bankroll, c, p, odds, "nearest")
              for c in LADDER_CHIPS]
    return {
        "bankroll": bankroll, "chip": chip, "p": p, "odds": odds,
        "f_kelly": main["f_kelly"],
        "stake_exact": main["stake_exact"],
        "g_max": main["g_max"], "policies": policies,
        "main": main, "ladder": ladder,
        "max_rel_error": chip / (2.0 * main["stake_exact"])
        if main["stake_exact"] > 0 else math.inf,
        "down_beats_up": policies["down"]["g"]
        > policies["up"]["g"],
    }
