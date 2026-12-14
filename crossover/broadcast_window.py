"""Valor de programar ventanas de TV (ola 27), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, cadena, rating,
contrato ni audiencia real (bloqueo de derechos de medios
sin cambios; la anualidad es la ola 7). Una liga no vende
solo partidos: vende partidos en ventanas. Si la ventana
prime multiplica la audiencia, asignar los mejores partidos
a las mejores ventanas (matching asortativo) crea valor sin
jugar un minuto más; programar al azar lo deja sobre la mesa
y programar al revés lo destruye.

Titular con supuestos por defecto (16 partidos supuestos
con calidad supuesta 1,60 bajando de 0,07 en 0,07 hasta
0,55; ventanas supuestas: prime 4 partidos con
multiplicador supuesto 1,50, fin de semana 6 con 1,00,
tarde 6 con 0,60; valor supuesto $10 M por punto de
índice): el matching asortativo suma 18,45 puntos
($184,5 M supuestos) contra 16,77 esperado al azar
($167,7 M) y 15,09 al revés ($150,9 M). Programar bien
vale +$16,8 M supuestos (+10,0 %) sobre el azar, y el
rango completo entre hacerlo bien y mal es $33,6 M: la
programación es una palanca del tamaño de un contrato
mediano, sin tocar el producto. Declarado fuera: flex
scheduling, mercados locales, cannibalización entre
ventanas simultáneas, incertidumbre de calidad ex ante.
Educación.
"""

QUALITIES = tuple(round(1.60 - 0.07 * i, 2) for i in range(16))
# (nombre, capacidad supuesta, multiplicador supuesto)
WINDOWS = (("prime", 4, 1.50), ("fin de semana", 6, 1.00),
           ("tarde", 6, 0.60))
LADDER_PRIME = (1.00, 1.20, 1.50, 1.80, 2.10)


def _assign(qualities, windows):
    rows, idx = [], 0
    total = 0.0
    for name, capacity, mult in windows:
        chunk = qualities[idx:idx + capacity]
        idx += capacity
        value = sum(chunk) * mult
        total += value
        rows.append({"window": name, "capacity": capacity,
                     "multiplier": mult, "quality": sum(chunk),
                     "index_points": value})
    return rows, total


def analyze(prime_multiplier=1.50, unit_value=10.0):
    if prime_multiplier <= 0 or unit_value <= 0:
        raise ValueError("supuestos positivos")
    windows = (("prime", 4, prime_multiplier),
               ("fin de semana", 6, 1.00), ("tarde", 6, 0.60))
    if sum(c for _, c, _ in windows) != len(QUALITIES):
        raise ValueError("capacidades no cuadran")
    rows, assortative = _assign(QUALITIES, windows)
    _, reverse = _assign(tuple(reversed(QUALITIES)), windows)
    mean_mult = sum(c * m for _, c, m in windows) / len(QUALITIES)
    random_expected = sum(QUALITIES) * mean_mult
    ladder = []
    for mult in LADDER_PRIME:
        w = (("prime", 4, mult), ("fin de semana", 6, 1.00),
             ("tarde", 6, 0.60))
        _, total = _assign(QUALITIES, w)
        mm = sum(c * m for _, c, m in w) / len(QUALITIES)
        rnd = sum(QUALITIES) * mm
        ladder.append({"prime_multiplier": mult,
                       "assortative": total,
                       "random_expected": rnd,
                       "gain_vs_random": total - rnd})
    return {
        "prime_multiplier": prime_multiplier,
        "unit_value": unit_value,
        "qualities": list(QUALITIES), "windows": rows,
        "assortative": assortative,
        "random_expected": random_expected,
        "reverse": reverse,
        "gain_vs_random": assortative - random_expected,
        "gain_pct_vs_random":
            assortative / random_expected - 1.0,
        "full_range": assortative - reverse,
        "value_assortative": assortative * unit_value,
        "value_random": random_expected * unit_value,
        "value_reverse": reverse * unit_value,
        "value_gain": (assortative - random_expected)
        * unit_value,
        "ladder": ladder,
    }
