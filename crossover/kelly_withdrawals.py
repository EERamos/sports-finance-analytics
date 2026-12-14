"""Kelly con retiros fijos (ola 23), simulador etiquetado.

SIMULACIÓN ETIQUETADA: ninguna casa, cuota ni bankroll real.
El Kelly de la ola 1 es invariante de escala: apostar una
fracción f del bankroll nunca toca cero y la ruina práctica
(caer a <=10 % del inicial) depende solo de f. Un retiro fijo
en dólares rompe esa invarianza: retirar $W cada 25 apuestas
es trivial con el bankroll en su pico y letal tras un
drawdown, porque el retiro no encoge con el bankroll, es
la versión apostador de retirar de un portafolio en
secuencia mala (sequence risk). Monte Carlo con semilla
(mulberry32 idéntico en Python y JS, como kelly/): p=55 % y
cuota 2,00 supuestos (Kelly completo 10 %, como olas 13/19),
bankroll supuesto $10.000, 250 apuestas, retiro tras las
apuestas 25, 50, ..., 225 (9 retiros; si el saldo no alcanza,
se retira lo que haya y se cuenta el faltante), 2.000
trayectorias, semilla 42. Las mismas trayectorias sin retiro
son la línea base pareada.

Titular con supuestos por defecto (f=5 % = medio Kelly,
W=$500): sin retiros la ruina práctica es 0,0 % y la mediana
final $24.305; con retiros de $500 (9 retiros, $4.498 en
media) la ruina sube a 1,7 % y la mediana final cae a
$17.568, incluso sumando lo retirado, la mediana total
($22.068) queda bajo la base, porque cada dólar retirado
deja de componer. Con W=$1.000 la ruina se dispara a
17,0 %: el retiro fijo convierte un drawdown normal en una
espiral. Educación, no consejo de apuesta ni de inversión.
"""
import statistics

from kelly.kelly import Mulberry32


def simulate(f=0.05, withdrawal=500.0, p=0.55, odds=2.0,
             bankroll=10000.0, n_bets=250, every=25,
             paths=2000, seed=42):
    """Trayectorias con retiro fijo; resumen de ruina y final."""
    if not 0.0 <= f < 1.0:
        raise ValueError("f en [0,1)")
    if withdrawal < 0 or bankroll <= 0 or n_bets < 1 \
            or every < 1 or paths < 1:
        raise ValueError("supuestos positivos")
    if not 0.0 < p < 1.0 or odds <= 1.0:
        raise ValueError("p en (0,1), cuota > 1")
    rng = Mulberry32(seed)
    finals, totals = [], []
    ruined = shortfall = 0
    withdrawn_sum = 0.0
    ruin_level = 0.10 * bankroll
    for _ in range(paths):
        bal = bankroll
        withdrawn = 0.0
        hit_ruin = False
        missed = False
        for t in range(1, n_bets + 1):
            bal *= (1.0 + f * (odds - 1.0)) if rng.random() < p \
                else (1.0 - f)
            if bal <= ruin_level:
                hit_ruin = True
            if withdrawal > 0 and t % every == 0 and t < n_bets:
                take = min(withdrawal, bal)
                if take < withdrawal:
                    missed = True
                bal -= take
                withdrawn += take
                if bal <= ruin_level:
                    hit_ruin = True
        finals.append(bal)
        totals.append(bal + withdrawn)
        withdrawn_sum += withdrawn
        ruined += hit_ruin
        shortfall += missed
    finals_sorted = sorted(finals)
    totals_sorted = sorted(totals)
    return {
        "f": f, "withdrawal": withdrawal, "p": p, "odds": odds,
        "bankroll": bankroll, "n_bets": n_bets, "every": every,
        "paths": paths,
        "n_withdrawals": (n_bets - 1) // every,
        "ruin_prob": ruined / paths,
        "shortfall_prob": shortfall / paths,
        "median_final": finals_sorted[paths // 2],
        "mean_final": statistics.mean(finals),
        "p10_final": finals_sorted[int(0.10 * paths)],
        "median_total": totals_sorted[paths // 2],
        "avg_withdrawn": withdrawn_sum / paths,
    }


def analyze(f=0.05, withdrawal=500.0, p=0.55, odds=2.0,
            bankroll=10000.0, n_bets=250, every=25,
            paths=2000, seed=42):
    """Principal + base sin retiro + escalera de retiros."""
    ladder = []
    main = None
    for w in (0.0, 250.0, 500.0, 1000.0):
        row = simulate(f, w, p, odds, bankroll, n_bets, every,
                       paths, seed)
        ladder.append(row)
        if w == withdrawal:
            main = row
    if main is None:
        main = simulate(f, withdrawal, p, odds, bankroll,
                        n_bets, every, paths, seed)
    base = ladder[0]
    return {
        "main": main, "base": base, "ladder": ladder,
        "ruin_delta": main["ruin_prob"] - base["ruin_prob"],
        "median_ratio": main["median_final"]
        / base["median_final"] if base["median_final"] else 0.0,
        "kelly_full": (p * odds - 1.0) / (odds - 1.0),
    }
