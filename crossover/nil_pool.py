"""Pool de imagen / NIL: cómo se reparte (ola 30).

ILUSTRATIVO ETIQUETADO: ninguna liga, universidad, atleta,
pool ni regalía real; ninguna cifra real se afirma. Un pool
supuesto de derechos de imagen ($10 M supuestos, p. ej. una
regalía supuesta sobre ingresos supuestos) se reparte entre
una plantilla supuesta de 25 con pesos de potencia
w_i = i^-alpha (i = rango de visibilidad supuesto):
alpha=0 es reparto igualitario, alpha=1 es Zipf.

Titular con alpha supuesto 1: el primero se lleva 26,2 %
($2,62 M supuestos), el top-5 el 59,8 %, y la mediana
(puesto 13) 2,0 % ($0,20 M supuestos) contra $0,40 M del
reparto igual; Gini supuesto 0,52 contra 0. El pool total
no cambia: la regla de reparto decide quién carga la
concentración, igual que el play-in movía acantilados
(ola 28) sin crear valor. Límites: visibilidad supuesta
ordenada sin ruido, sin negociación individual, sin
impuestos ni elegibilidad; alpha es el supuesto, no una
medición. Educación, no valoración.
"""
POOL, ROSTER = 10.0, 25
LADDER_ALPHA = (0.0, 0.5, 1.0, 1.5)


def shares(alpha, roster=ROSTER):
    if alpha < 0 or roster < 1:
        raise ValueError("supuestos fuera de rango")
    weights = [(i + 1) ** (-alpha) for i in range(roster)]
    total = sum(weights)
    return [w / total for w in weights]


def gini(values):
    n = len(values)
    mean = sum(values) / n
    if mean == 0:
        return 0.0
    return (sum(abs(a - b) for a in values for b in values)
            / (2.0 * n * n * mean))


def analyze(alpha=1.0, pool=POOL, roster=ROSTER):
    if pool <= 0:
        raise ValueError("pool supuesto positivo")
    sh = shares(alpha, roster)
    median_idx = roster // 2
    return {
        "alpha": alpha, "pool": pool, "roster": roster,
        "top1_share": sh[0], "top1_amount": sh[0] * pool,
        "top5_share": sum(sh[:5]),
        "median_share": sh[median_idx],
        "median_amount": sh[median_idx] * pool,
        "equal_amount": pool / roster,
        "gini": gini(sh),
        "ladder": [{"alpha": a,
                    "top1_share": shares(a, roster)[0],
                    "top5_share": sum(shares(a, roster)[:5]),
                    "median_amount":
                        shares(a, roster)[median_idx] * pool,
                    "gini": gini(shares(a, roster))}
                   for a in LADDER_ALPHA],
    }
