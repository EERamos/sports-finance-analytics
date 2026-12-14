"""Kelly en futuros y longshots (ola 16), simulador etiquetado.

Sin cuotas reales (términos, ola 2): el sesgo favorito-longshot aquí
es un SUPUESTO del lector, no una medición. Modelo: cuota decimal o,
probabilidad implícita q=1/o, y la casa carga el margen sobre el
longshot según p_verdadera = q*(1 - sesgo*(1-q)). Con sesgo=30 %
supuesto, un futuro a cuota 10,00 (q=10 %) vale en verdad 7,3 %
(EV -27 % por unidad) y el Kelly óptimo es cero; el favorito a 1,25
(q=80 %) vale 75,2 % (EV -6 %): el mismo sesgo castiga al longshot
~4,5 veces más en EV. Subir la cuota no crea ventaja: la destruye
si el margen vive ahí.

La otra asimetría es de tamaño, incluso CON ventaja: con el mismo
ROI esperado de +5 % (p=1,05/o), Kelly manda apostar 20,0 % del
bankroll a cuota 1,25 y solo 0,56 % a cuota 10,00, y con 50
apuestas al longshot hay 0,4 % de no ganar ninguna... y una
distribución tan torcida que la mediana queda muy por debajo de la
media. El tamaño óptimo cae ~1/(o-1): en futuros, la fracción
correcta parece ridículamente chica, y apostar "lo de siempre" es
sobreapostar por un orden de magnitud. Enlace: Kelly (ola 1) y
margen por mercado (ola 9: más resultados, más margen donde
esconderlo). Educación, no consejo.
"""
import math

ASYM_ODDS = (1.25, 2.0, 5.0, 10.0, 20.0)


def _kelly(p, odds):
    return max(0.0, (p * odds - 1.0) / (odds - 1.0))


def _growth(p, odds, f):
    if f <= 0.0:
        return 0.0
    return p * math.log(1.0 + f * (odds - 1.0)) + \
        (1.0 - p) * math.log(1.0 - f)


def analyze(odds=10.0, bias=0.30, bets=50):
    """Sesgo supuesto -> p verdadera, EV, Kelly; + tabla asimetría."""
    if odds <= 1.0:
        raise ValueError("cuota > 1")
    if not 0.0 <= bias < 1.0:
        raise ValueError("sesgo en [0,1)")
    if bets < 1:
        raise ValueError("bets >= 1")
    q = 1.0 / odds
    p = q * (1.0 - bias * (1.0 - q))
    f = _kelly(p, odds)
    fav_q = 0.80
    fav_p = fav_q * (1.0 - bias * (1.0 - fav_q))
    asym = []
    for o in ASYM_ODDS:
        po = 1.05 / o  # mismo ROI esperado +5 % en todas
        fo = _kelly(po, o)
        asym.append({"odds": o, "p": po, "kelly": fo,
                     "growth": _growth(po, o, fo),
                     "p_no_win_50": (1.0 - po) ** 50})
    return {"odds": odds, "implied": q, "p_true": p,
            "ev": p * odds - 1.0, "kelly": f,
            "growth": _growth(p, odds, f),
            "p_no_win": (1.0 - p) ** bets,
            "expected_wins": bets * p,
            "favorite_ev": fav_p * 1.25 - 1.0,
            "asymmetry": asym}
