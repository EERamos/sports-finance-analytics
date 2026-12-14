"""Kelly correlacionado con límites por casa (ola 22), simulador.

SIMULADOR ETIQUETADO: ninguna casa, cuota, límite ni
correlación real (el bloqueo de cuotas de la ola 2 sigue).
Junta dos piezas previas: las dos apuestas simétricas
correlacionadas de la ola 13 (p=55 % supuesta conocida, cuota
2,00 supuesta, correlación rho del lector) y el tope de stake
por casa de la ola 19. Ahora cada apuesta puede repartirse
entre N casas con tope supuesto de $500 cada una sobre un
bankroll supuesto de $10.000, así que el tope efectivo por
apuesta es N·$500/bankroll. El tamaño usado es
mín(óptimo correlacionado, tope efectivo); el ingenuo de la
ola 13 (Kelly independiente en cada una, 10,0 %) se recorta
con el mismo tope para comparar.

Titular con supuestos por defecto (rho=0,5, una casa): el
óptimo correlacionado es 6,64 % por apuesta ($664) y el tope
lo deja en 5,00 %; el crecimiento cae solo al 93,8 % del
libre (0,625 % contra 0,666 %/ronda) porque cerca del óptimo
la curva es plana. La sorpresa: el tope rescata al ingenuo, sin tope crece 0,491 %/ronda, con tope crece lo mismo que el
óptimo recortado, 0,625 %, un límite de la casa como
shrinkage accidental. Con dos casas el tope efectivo ($1.000)
ya no muerde el óptimo, pero el ingenuo sin recortar sigue
siendo el peor de la mesa. Límites declarados: repartir entre
casas supone cuentas y cuotas idénticas disponibles (olas 19
y 21: en la práctica las cuentas se limitan y las cuotas se
copian), p supuesta conocida. Educación, no consejo.
"""
from .kelly_correlated import analyze as _correlated
import math

from .kelly_correlated import growth


def analyze(p=0.55, rho=0.5, bankroll=10000.0, cap_per_book=500.0,
            n_books=1):
    if bankroll <= 0 or cap_per_book <= 0 or n_books < 1 \
            or int(n_books) != n_books:
        raise ValueError("bankroll/tope positivos, casas enteras")
    base = _correlated(p, rho)  # valida p y rho factible
    cap_frac = n_books * cap_per_book / bankroll
    f_opt = base["f_each"]
    f_used = min(f_opt, cap_frac)
    f_naive = base["f_naive_each"]
    f_naive_capped = min(f_naive, cap_frac)
    g_free = base["growth_optimal"]
    g_used = growth(f_used, p, rho)
    ladder = []
    for n in (1, 2, 3, 5):
        cap_n = n * cap_per_book / bankroll
        f_n = min(f_opt, cap_n)
        ladder.append({"n_books": n, "cap_frac": cap_n,
                       "f_used": f_n,
                       "growth": growth(f_n, p, rho),
                       "binds": cap_n < f_opt - 1e-12})
    return {
        "p": p, "rho": rho, "bankroll": bankroll,
        "cap_per_book": cap_per_book, "n_books": n_books,
        "cap_frac": cap_frac, "cap_dollars": cap_frac * bankroll,
        "f_optimal": f_opt, "f_used": f_used,
        "stake_used": f_used * bankroll,
        "binds": cap_frac < f_opt - 1e-12,
        "books_to_unbind": math.ceil(
            f_opt * bankroll / cap_per_book - 1e-12),
        "growth_free": g_free, "growth_used": g_used,
        "growth_ratio": g_used / g_free if g_free > 0 else 1.0,
        "f_naive": f_naive, "f_naive_capped": f_naive_capped,
        "growth_naive": base["growth_naive"],
        "growth_naive_capped": growth(f_naive_capped, p, rho),
        "ladder": ladder,
    }
