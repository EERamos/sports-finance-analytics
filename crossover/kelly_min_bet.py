"""Kelly con apuesta mínima (ola 25), simulador etiquetado.

SIMULADOR ETIQUETADO: ninguna casa, cuota, mínimo ni
probabilidad real. Kelly dice qué fracción f del bankroll
apostar; la casa dice cuánto es lo mínimo en dinero. Si el
bankroll es chico, el mínimo manda y la fracción efectiva
supera a Kelly: un piso de tamaño que obliga a
sobre-apostar. Modelo exacto como la ola 24: g(f) =
p ln(1+b f) + (1-p) ln(1-f), sin Monte Carlo. Tres
políticas: Kelly exacto (sin mínimo), forzado (apostar el
mínimo aunque supere a Kelly) y mínimo-o-saltar (si el
stake Kelly no llega al mínimo, no apostar: g=0).

Titular con supuestos por defecto (p supuesta 55 %, cuota
2,00, Kelly f=10 %, bankroll supuesto $500, mínimo
supuesto $100): el stake Kelly sería $50, pero el mínimo
obliga a f=20 %, el doble de Kelly, y el crecimiento cae
de +0,501 %/apuesta a -0,014 %/apuesta: la ventaja sigue
ahí y el tamaño la borra. Saltar (g=0) gana a forzar. El
bankroll donde el mínimo deja de morder es $1.000
(mínimo/f); por debajo de ~$500 el forzado crece negativo.
La escalera por bankroll lo muestra: el mínimo es un
impuesto al bankroll chico, no a la ventaja. Enlaces:
Kelly fraccional (ola 24, pasarse castiga) y límites de la
casa (ola 19, el tope por arriba). Educación, no consejo.
"""
import math

LADDER_BANKROLLS = (250.0, 500.0, 1000.0, 2000.0, 5000.0)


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


def _policy(bankroll, min_bet, p, odds):
    f_kelly = kelly_full(p, odds)
    stake_kelly = f_kelly * bankroll
    stake_forced = max(stake_kelly, min_bet)
    f_forced = stake_forced / bankroll
    binds = stake_kelly < min_bet
    return {
        "bankroll": bankroll, "min_bet": min_bet,
        "f_kelly": f_kelly, "stake_kelly": stake_kelly,
        "stake_forced": stake_forced, "f_forced": f_forced,
        "min_binds": binds,
        "g_kelly": growth(f_kelly, p, odds),
        "g_forced": growth(f_forced, p, odds),
        "g_skip": 0.0 if binds else growth(f_kelly, p, odds),
        "multiple_of_kelly": f_forced / f_kelly
        if f_kelly > 0 else 0.0,
    }


def analyze(bankroll=500.0, min_bet=100.0, p=0.55, odds=2.0,
            n_bets=250):
    if bankroll <= 0 or min_bet < 0 or n_bets < 1:
        raise ValueError("bankroll positivo, mínimo >= 0")
    main = _policy(bankroll, min_bet, p, odds)
    f_kelly = main["f_kelly"]
    ladder = [_policy(b, min_bet, p, odds)
              for b in LADDER_BANKROLLS]
    return {
        "bankroll": bankroll, "min_bet": min_bet, "p": p,
        "odds": odds, "n_bets": n_bets, "main": main,
        "f_kelly": f_kelly,
        "breakeven_bankroll": min_bet / f_kelly
        if f_kelly > 0 else math.inf,
        "median_multiplier_kelly": math.exp(
            n_bets * main["g_kelly"]),
        "median_multiplier_forced": math.exp(
            n_bets * main["g_forced"]),
        "skip_beats_forced": main["g_skip"] > main["g_forced"],
        "ladder": ladder,
    }
