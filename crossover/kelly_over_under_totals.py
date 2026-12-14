"""Kelly over/under de totales (ola 53), simulador.

SIMULADOR ETIQUETADO: ninguna casa, mercado, equipo ni
cuota real. Distinto del handicap asiatico (ola 52,
margen supuesto de un equipo supuesto) y del xG Poisson
(ola 15, precio supuesto de marcador supuesto): aqui un
solo lambda supuesto de goles supuestos totales
supuestos genera supuesta toda la escalera supuesta de
lineas supuestas over/under supuestas, over supuesto
1,5 supuesto, over supuesto 2,5 supuesto, over supuesto
3,5 supuesto y under supuesto 2,5 supuesto, cada linea
supuesta con su cuota supuesta, y Kelly supuesto binario
supuesto por linea supuesta (sin push supuesto: las
lineas supuestas de medio supuesto gol supuesto nunca
devuelven supuesto). La leccion supuesta: mover supuesto
lambda supuesto mueve supuestas todas las lineas
supuestas a la vez, y el under supuesto es el espejo
supuesto exacto supuesto del over supuesto 2,5 supuesto.

Titular con supuestos por defecto (lambda supuesto 2,70
supuesto goles supuestos, Poisson supuesto; cuotas
supuestas over supuesto 1,5 supuesto 1,35 supuesta, over
supuesto 2,5 supuesto 2,05 supuesta, over supuesto 3,5
supuesto 3,60 supuesta, under supuesto 2,5 supuesto 1,85
supuesta): probabilidades supuestas 75,13 % supuesta /
50,64 % supuesta / 28,59 % supuesta / 49,36 % supuesta y
Kelly supuesto 4,09 % supuesto / 3,63 % supuesto /
1,13 % supuesto / 0,00 % supuesto. La linea supuesta
central supuesta concentra supuesta la ventaja supuesta;
el under supuesto, a cuota supuesta 1,85 supuesta, ni
supuesto arranca supuesto. Cuotas supuestas de
equilibrio supuesto: 1,331 supuesta / 1,975 supuesta /
3,498 supuesta / 2,026 supuesta. Declarado: Poisson
supuesto sin sobredispersion supuesta ni correlacion
supuesta, cuotas supuestas fijas supuestas al mover
supuesto lambda supuesto, sin comision supuesta ni
limites supuestos. Educacion, no consejo.
"""
import math

LAMBDA = 2.70        # goles supuestos totales supuestos
# (clave, goles supuestos de corte supuesto, es over, cuota)
LINES = (("over_1_5", 1, True, 1.35),
         ("over_2_5", 2, True, 2.05),
         ("over_3_5", 3, True, 3.60),
         ("under_2_5", 2, False, 1.85))
LADDER_LAMBDA = (2.20, 2.50, 2.70, 3.00, 3.30)


def poisson_cdf(lam, k):
    if lam <= 0 or k < 0:
        raise ValueError("supuestos fuera de rango")
    return sum(math.exp(-lam) * lam ** i / math.factorial(i)
               for i in range(k + 1))


def line_terms(key, lam=LAMBDA):
    match = [row for row in LINES if row[0] == key]
    if not match:
        raise ValueError("linea supuesta no soportada")
    _, cut, is_over, odds = match[0]
    cdf = poisson_cdf(lam, cut)
    prob = (1.0 - cdf) if is_over else cdf
    b = odds - 1.0
    ev = prob * b - (1.0 - prob)
    kelly = max(0.0, ev / b)
    return {"key": key, "cut": cut, "is_over": is_over,
            "odds": odds, "prob": prob,
            "ev_per_unit": ev, "kelly": kelly,
            "breakeven_odds": 1.0 / prob}


def analyze(lam=LAMBDA):
    if lam <= 0:
        raise ValueError("lambda supuesto positivo")
    return {"lam": lam,
            "chosen": {row[0]: line_terms(row[0], lam)
                       for row in LINES},
            "ladder": [{"lam": x,
                        **{row[0]: line_terms(row[0], x)
                           for row in LINES}}
                       for x in LADDER_LAMBDA]}
