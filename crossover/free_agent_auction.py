"""Agente libre como subasta de valor común (ola 23), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún jugador, equipo, salario ni
contrato real (las nóminas siguen sin fuente con licencia,
ola 2). Es la subasta de valor común de la ola 7 vestida de
agencia libre: el jugador vale lo mismo para todos, valor
anual supuesto V ~ U[0, $20 M] sobre el reemplazo, pero cada
equipo ve una señal ruidosa V + U[-ruido, +ruido] (proyección,
médicos, encaje) y puja su señal en primer precio. Ganar es
mala noticia: tu señal fue la más optimista de la mesa, y el
contrato garantizado multiplica el error por los años
supuestos (5, sin descontar, declarado). Simulación con
semilla (mulberry32 idéntico en Python y JS): 20.000
subastas, semilla 42; los rivales pujan su señal (ingenuos,
declarado) y tú puedes sombrear un monto fijo, la escalera
de sombreado se evalúa sobre las mismas subastas.

Titular con supuestos por defecto (6 postores, ruido $4 M):
pujar tu señal gana 16,3 % de las veces y pierde
$2,83 M/año en esperanza condicional a ganar, la maldición
del ganador -, que a 5 años garantizados es una exposición
de $14,1 M. Sombrear $3 M/año lleva la esperanza a ~cero
(-$0,003 M por subasta) pero gana solo 1,0 %: en valor
común, ganar seguido y ganar dinero son objetivos
opuestos. Límites: sin valor
privado (encaje real), sin tope salarial ni impuesto de lujo
(ola 5), rivales ingenuos. Educación, no valoración.
"""
from kelly.kelly import Mulberry32

VMAX = 20.0  # $M/año supuestos sobre el reemplazo


def _auctions(n_bidders, noise, trials, seed):
    rng = Mulberry32(seed)
    out = []
    for _ in range(trials):
        value = VMAX * rng.random()
        mine = value + (2.0 * rng.random() - 1.0) * noise
        rival_best = max(
            value + (2.0 * rng.random() - 1.0) * noise
            for _ in range(n_bidders - 1))
        out.append((value, mine, rival_best))
    return out


def _evaluate(auctions, shade, years):
    wins = 0
    profit = 0.0
    for value, mine, rival_best in auctions:
        bid = mine - shade
        if bid > rival_best:
            wins += 1
            profit += value - bid
    trials = len(auctions)
    return {
        "shade": shade,
        "p_win": wins / trials,
        "mean_profit_if_win": profit / wins if wins else 0.0,
        "expected_profit": profit / trials,
        "total_if_win": (profit / wins * years) if wins else 0.0,
    }


def analyze(n_bidders=6, noise=4.0, shade=0.0, years=5,
            trials=20000, seed=42):
    if n_bidders < 2 or int(n_bidders) != n_bidders:
        raise ValueError("postores enteros >= 2")
    if noise <= 0 or shade < 0 or years < 1 or trials < 1:
        raise ValueError("supuestos positivos")
    auctions = _auctions(n_bidders, noise, trials, seed)
    main = _evaluate(auctions, shade, years)
    ladder = [_evaluate(auctions, s, years)
              for s in (0.0, 1.0, 2.0, 3.0, 4.0)]
    grid = [_evaluate(auctions, 0.5 * i, years)
            for i in range(15)]
    best = max(grid, key=lambda r: r["expected_profit"])
    return {
        "n_bidders": n_bidders, "noise": noise, "shade": shade,
        "years": years, "trials": trials, "vmax": VMAX,
        "main": main, "ladder": ladder,
        "best_shade": best["shade"],
        "best_expected_profit": best["expected_profit"],
        "best_p_win": best["p_win"],
    }
