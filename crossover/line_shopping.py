"""Kelly con line shopping entre casas (ola 21), simulación.

SIMULACIÓN ETIQUETADA: ninguna casa, cuota ni mercado real (el
bloqueo de cuotas reales de la ola 2 sigue). La pregunta: si la
misma apuesta se cotiza distinto en N casas, ¿cuánto vale
quedarse con la mejor cuota antes de dimensionar con Kelly?
Distribución de cotización SUPUESTA y discreta, declarada:
cada casa ofrece 1,91 con probabilidad 60 %, 1,98 con 30 % y
2,05 con 10 %, independiente entre casas (en la realidad las
cuotas se copian y correlacionan: la independencia es el caso
optimista, declarado). La mejor de N tiene distribución exacta
por la CDF: P(mejor <= o) = F(o)^N. Con ella se calculan la
cuota esperada, el EV exacto p·E[mejor] - 1 y la fracción de
Kelly que maximiza el crecimiento log esperado sobre la
distribución de la mejor cuota (bisección sobre la derivada,
mismo algoritmo en Python y JS), no el Kelly de la cuota
esperada, que por Jensen no es lo mismo.

Titular con supuestos por defecto (p=55 % supuesta, N=5 casas):
la cuota esperada sube de 1,945 (una casa) a 2,003 y el EV de
+7,0 % a +10,2 % del stake; P(ver el 2,05) pasa de 10 % a
41,0 %, Kelly óptimo de 7,4 % a 10,1 % y el crecimiento log
esperado se duplica (0,258 % a 0,517 % por apuesta). Comprar precio es la ventaja más barata: no exige
saber más, exige mirar más. Límites declarados: p supuesta
conocida (ola 18), topes de stake por casa (ola 19) y cuentas
limitadas pueden impedir cobrar la mejor cuota al tamaño
Kelly, y el CLV (ola 5) sigue siendo el juez ex post.
Educación, no consejo de apuesta.
"""
import math

# Cotización supuesta por casa: (cuota, probabilidad).
QUOTES = ((1.91, 0.60), (1.98, 0.30), (2.05, 0.10))


def best_distribution(n_books, quotes=QUOTES):
    """Distribución exacta de la mejor de N cotizaciones iid."""
    if n_books < 1 or int(n_books) != n_books:
        raise ValueError("N entero >= 1")
    if abs(sum(q for _, q in quotes) - 1.0) > 1e-9:
        raise ValueError("probabilidades suman 1")
    out, cdf = [], 0.0
    for odds, prob in sorted(quotes):
        cdf_new = cdf + prob
        out.append((odds, cdf_new ** n_books - cdf ** n_books))
        cdf = cdf_new
    return out


def _growth(f, p, dist):
    if f <= 0.0:
        return 0.0
    if f >= 1.0:
        return float("-inf")
    return sum(prob * (p * math.log(1.0 + (odds - 1.0) * f)
                       + (1.0 - p) * math.log(1.0 - f))
               for odds, prob in dist)


def _optimal_f(p, dist):
    """f que maximiza E[g] sobre la distribución: bisección en
    la derivada (decreciente), 200 iteraciones, igual en JS."""
    def deriv(f):
        return sum(prob * (p * (odds - 1.0)
                           / (1.0 + (odds - 1.0) * f)
                           - (1.0 - p) / (1.0 - f))
                   for odds, prob in dist)
    if deriv(0.0) <= 0.0:
        return 0.0
    lo, hi = 0.0, 0.999999
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if deriv(mid) > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def analyze(p=0.55, n_books=5, quotes=QUOTES):
    if not 0.0 < p < 1.0:
        raise ValueError("p en (0, 1)")
    dist = best_distribution(n_books, quotes)
    dist1 = best_distribution(1, quotes)
    e_best = sum(o * q for o, q in dist)
    e_one = sum(o * q for o, q in dist1)
    f_star = _optimal_f(p, dist)
    f_one = _optimal_f(p, dist1)
    ladder = []
    for n in (1, 2, 3, 5, 10):
        d = best_distribution(n, quotes)
        e = sum(o * q for o, q in d)
        ladder.append({"n_books": n, "expected_best": e,
                       "ev": p * e - 1.0,
                       "p_top": d[-1][1]})
    return {
        "p": p, "n_books": n_books, "quotes": quotes,
        "distribution": dist,
        "expected_best": e_best, "expected_one": e_one,
        "ev": p * e_best - 1.0, "ev_one": p * e_one - 1.0,
        "p_top": dist[-1][1], "p_top_one": dist1[-1][1],
        "breakeven_p": 1.0 / e_best,
        "f_star": f_star, "f_one": f_one,
        "growth": _growth(f_star, p, dist),
        "growth_one": _growth(f_one, p, dist1),
        "ladder": ladder,
    }
