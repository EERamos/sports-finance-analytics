"""Kelly por tramos de bankroll (ola 27), simulador etiquetado.

SIMULADOR ETIQUETADO: ninguna casa, cuota ni probabilidad
real. Muchas mesas de riesgo (y apostadores) no usan una
fracción de Kelly fija: usan tramos según el bankroll, cuarto de Kelly con bankroll chico, medio al crecer, tres
cuartos con bankroll grande. La fracción óptima de Kelly
no depende de la escala del bankroll, así que el tramo es
una política de riesgo, no una mejora matemática; la
pregunta es cuánto crecimiento compra cada tramo y qué
pasa en la frontera.

Titular con supuestos por defecto (p supuesta 55 %, cuota
supuesta 2,00, Kelly completo f=10 %; tramos supuestos
lambda=0,25 bajo $1.000, 0,50 de $1.000 a $5.000 y 0,75
desde $5.000): el crecimiento retenido es 43,7 % / 74,9 % /
93,7 % del máximo y las apuestas esperadas para duplicar
(log) pasan de ~317 a ~185 a ~148, contra ~138 del Kelly
completo; la volatilidad log por apuesta sube en la misma
proporción que lambda. El defecto del tramo es el acantilado:
con $999 el stake supuesto es $24,98 y con $1.000 salta a
$50,00 (+100 %) sin que la ventaja cambie; en $5.000 salta
de $249,95 a $375,00 (+50 %). Una lambda suave que interpola
en log-bankroll entre los mismos extremos elimina el salto
y cobra casi lo mismo en crecimiento. Educación, no consejo.
"""
import math

from .kelly_chip_rounding import growth, kelly_full

# (bankroll mínimo supuesto del tramo, lambda supuesta)
TIERS = ((0.0, 0.25), (1000.0, 0.50), (5000.0, 0.75))
LADDER_BANKROLLS = (250.0, 500.0, 999.0, 1000.0, 2500.0,
                    4999.0, 5000.0, 10000.0, 50000.0)


def tier_lambda(bankroll):
    if bankroll <= 0:
        raise ValueError("bankroll positivo")
    lam = TIERS[0][1]
    for floor, value in TIERS:
        if bankroll >= floor:
            lam = value
    return lam


def smooth_lambda(bankroll):
    """Interpola lambda en log10 entre $1.000 y $50.000."""
    if bankroll <= 0:
        raise ValueError("bankroll positivo")
    lo, hi = math.log10(1000.0), math.log10(50000.0)
    t = min(1.0, max(0.0, (math.log10(bankroll) - lo) / (hi - lo)))
    return 0.25 + 0.50 * t


def _row(bankroll, lam, p, odds):
    f_full = kelly_full(p, odds)
    f = lam * f_full
    g = growth(f, p, odds)
    g_max = growth(f_full, p, odds)
    up = math.log(1.0 + (odds - 1.0) * f)
    down = math.log(1.0 - f) if f < 1.0 else -math.inf
    var = p * (up - g) ** 2 + (1.0 - p) * (down - g) ** 2
    return {"bankroll": bankroll, "lam": lam, "f": f,
            "f_full": f_full, "stake": f * bankroll,
            "g": g, "g_max": g_max,
            "retained": g / g_max if g_max > 0 else 0.0,
            "bets_to_double": math.log(2.0) / g if g > 0
            else math.inf,
            "log_sd": math.sqrt(var)}


def analyze(bankroll=2500.0, p=0.55, odds=2.0):
    if bankroll <= 0:
        raise ValueError("bankroll positivo")
    main = _row(bankroll, tier_lambda(bankroll), p, odds)
    smooth = _row(bankroll, smooth_lambda(bankroll), p, odds)
    cliffs = []
    for floor, _ in TIERS[1:]:
        below = _row(floor - 1.0, tier_lambda(floor - 1.0), p, odds)
        at = _row(floor, tier_lambda(floor), p, odds)
        cliffs.append({
            "floor": floor, "stake_below": below["stake"],
            "stake_at": at["stake"],
            "jump": at["stake"] / below["stake"] - 1.0})
    ladder = [_row(b, tier_lambda(b), p, odds)
              for b in LADDER_BANKROLLS]
    return {"bankroll": bankroll, "p": p, "odds": odds,
            "main": main, "smooth": smooth, "cliffs": cliffs,
            "ladder": ladder,
            "tiers": [{"floor": f, "lam": lam,
                       **{k: _row(max(f, 1.0), lam, p, odds)[k]
                          for k in ("retained", "bets_to_double",
                                    "log_sd", "g")}}
                      for f, lam in TIERS]}
