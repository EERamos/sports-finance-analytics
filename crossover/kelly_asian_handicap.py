"""Kelly con handicap asiatico (ola 52), simulador.

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del push (ola 50, tercer resultado
supuesto exogeno) y del draw-no-bet (ola 51, empaque
supuesto 1X2): aqui una misma distribucion supuesta de
margen supuesto se apuesta supuesta en cuatro lineas
supuestas asiaticas, -0,5 supuesto, -0,75 supuesto
(cuarto supuesto: mitad supuesta a -0,5 supuesto y mitad
supuesta a -1,0 supuesto), -1,0 supuesto (ganar supuesto
por uno supuesto devuelve supuesto) y -1,25 supuesto
(ganar supuesto por uno supuesto pierde supuesta media
supuesta apuesta supuesta), cada linea supuesta con su cuota supuesta,
creciente supuesta con la exigencia supuesta. Kelly supuesto
de resultados supuestos multiples: se maximiza supuesto
g(f) = suma p_i ln(1 + f r_i) por biseccion supuesta
sobre la derivada supuesta, sin formula cerrada supuesta
de dos resultados supuestos.

Titular con supuestos por defecto (margen supuesto:
ganar supuesto por 2+ supuesto 35 % supuesto, por 1
supuesto 25 % supuesto, empate supuesto 20 % supuesto,
perder supuesto por 1 supuesto 12 % supuesto, por 2+
supuesto 8 % supuesto; cuotas supuestas 1,80 supuesta
(-0,5 supuesto), 2,00 supuesta (-0,75 supuesto), 2,25
supuesta (-1,0 supuesto) y 2,50 supuesta (-1,25
supuesto)): Kelly supuesto -0,5 supuesto 10,00 %
supuesto, -0,75 supuesto 9,14 % supuesto, -1,0 supuesto
4,00 % supuesto y -1,25 supuesto 0,00 % supuesto. La
linea supuesta de cuarto supuesto suaviza supuesto el
escalon supuesto, conserva supuesto casi todo el stake
supuesto, mientras el -1,25 supuesto, aun a cuota
supuesta 2,50 supuesta, queda supuesto exactamente
supuesto en equilibrio supuesto: la media supuesta
perdida supuesta al ganar supuesto por uno supuesto se
come supuesta la ventaja supuesta. Cuotas supuestas de
equilibrio supuesto: 1,667 supuesta (-0,5 supuesto),
1,842 supuesta (-0,75 supuesto), 2,143 supuesta (-1,0
supuesto) y 2,500 supuesta (-1,25 supuesto). Declarado:
cuotas supuestas fijas supuestas al mover supuesto el
margen supuesto en la escalera supuesta, sin comision
supuesta ni limites supuestos. Educacion, no consejo.
"""

# Distribucion supuesta de margen supuesto del equipo
# supuesto respaldado supuesto: (2+, 1, 0, -1, -2-).
BASE_MARGIN = (0.35, 0.25, 0.20, 0.12, 0.08)
ODDS = {-0.5: 1.80, -0.75: 2.00, -1.0: 2.25,
        -1.25: 2.50}  # cuotas supuestas por linea
LINES = (-0.5, -0.75, -1.0, -1.25)
LADDER_WIN2 = (0.25, 0.30, 0.35, 0.40, 0.45)


def margin_probs(prob_win2=BASE_MARGIN[0]):
    """Resto supuesto escalado supuesto proporcional."""
    if not 0.0 < prob_win2 < 1.0:
        raise ValueError("supuestos fuera de rango")
    rest = (1.0 - prob_win2) / (1.0 - BASE_MARGIN[0])
    return (prob_win2,) + tuple(p * rest
                                 for p in BASE_MARGIN[1:])


def _returns(line, odds):
    """Retorno supuesto por unidad supuesta y margen."""
    b = odds - 1.0
    # (ganar 2+, ganar 1, empate, perder 1, perder 2+)
    if line == -0.5:
        return (b, b, -1.0, -1.0, -1.0)
    if line == -0.75:   # mitad -0,5, mitad -1,0
        return (b, b / 2.0, -1.0, -1.0, -1.0)
    if line == -1.0:
        return (b, 0.0, -1.0, -1.0, -1.0)
    if line == -1.25:   # mitad -1,0, mitad -1,5
        return (b, -0.5, -1.0, -1.0, -1.0)
    raise ValueError("linea supuesta no soportada")


def kelly_multi(probs, returns):
    """f supuesto que anula supuesta la derivada de g."""
    ev = sum(p * r for p, r in zip(probs, returns))
    if ev <= 0.0:
        return 0.0
    lo, hi = 0.0, 0.999999
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        deriv = sum(p * r / (1.0 + mid * r)
                    for p, r in zip(probs, returns))
        if deriv > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def line_terms(line, prob_win2=BASE_MARGIN[0], odds=None):
    if line not in LINES:
        raise ValueError("linea supuesta no soportada")
    if odds is None:
        odds = ODDS[line]
    if odds <= 1.0:
        raise ValueError("cuota supuesta fuera de rango")
    probs = margin_probs(prob_win2)
    returns = _returns(line, odds)
    ev = sum(p * r for p, r in zip(probs, returns))
    # Cuota supuesta de equilibrio: EV lineal en b.
    win_mass = sum(p for p, r in zip(probs, returns)
                   if r > 0.0)
    # r = c_i * b en resultados ganadores supuestos.
    coef = sum(p * r / (odds - 1.0)
               for p, r in zip(probs, returns) if r > 0.0)
    fixed = sum(p * r for p, r in zip(probs, returns)
                if r <= 0.0)
    breakeven = 1.0 - fixed / coef if coef > 0 else None
    return {"line": line, "odds": odds,
            "probs": probs, "returns": returns,
            "ev_per_unit": ev,
            "kelly": kelly_multi(probs, returns),
            "breakeven_odds": breakeven,
            "win_mass": win_mass}


def analyze(prob_win2=BASE_MARGIN[0]):
    chosen = {str(line): line_terms(line, prob_win2)
              for line in LINES}
    return {"prob_win2": prob_win2, "chosen": chosen,
            "ladder": [{"prob_win2": p,
                        **{str(line): line_terms(line, p)
                           for line in LINES}}
                       for p in LADDER_WIN2]}
