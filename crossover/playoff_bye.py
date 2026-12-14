"""El valor del bye en playoffs (ola 18): DP exacto, hipotético.

Extiende el diseño de torneos (formato ola 8, siembra ola 12,
premios ola 13): cuadro de 6 equipos HIPOTÉTICOS con ratings
Elo en escalera (2.100 bajando de `step` en `step`), semillas
1-2 con bye a semifinales, 3v6 y 4v5 en ronda previa, cuadro
fijo 1 vs ganador 4v5 y 2 vs ganador 3v6. Probabilidades de
título EXACTAS por programación dinámica sobre el árbol, sin
Monte Carlo. El contrafactual declarado: sin bye, la semilla
debería ganar además una ronda previa contra la semilla más
débil disponible (1 vs 6, 2 vs 5) y después el mismo camino;
el valor del bye es la diferencia exacta en pp de título.
Simplificación declarada: no modela descanso ni óxido (rest
vs rust), ni re-siembra tras la ronda previa.

Titular (step=50): semilla 1 gana el título 44,3 % con bye y
35,8 % sin él, el bye vale +8,5 pp; a la semilla 2 le vale
+9,2 pp (30,9 % vs 21,7 %). Con ratings iguales el bye vale
12,5 pp (un partido moneda al aire menos: 25 % vs 12,5 %);
con step=100 solo +3,2 pp, porque la semilla 1 casi seguro
ganaría la ronda previa de todos modos (94,7 %). El bye
protege sobre todo cuando el favorito es vulnerable.
"""
from .elo_price import win_prob


def _node(left, right, ratings):
    dist = {}
    for i, pi in left.items():
        for j, pj in right.items():
            w = pi * pj
            p = win_prob(ratings[i], ratings[j])
            dist[i] = dist.get(i, 0.0) + w * p
            dist[j] = dist.get(j, 0.0) + w * (1.0 - p)
    return dist


def analyze(step=50.0, top=2100.0):
    if step < 0:
        raise ValueError("paso >= 0")
    ratings = [top - step * i for i in range(6)]
    sf1 = _node({0: 1.0}, _node({3: 1.0}, {4: 1.0}, ratings), ratings)
    sf2 = _node({1: 1.0}, _node({2: 1.0}, {5: 1.0}, ratings), ratings)
    final = _node(sf1, sf2, ratings)
    title = [final.get(i, 0.0) for i in range(6)]
    rows = []
    for seed, opp in ((0, 5), (1, 4)):
        p_extra = win_prob(ratings[seed], ratings[opp])
        no_bye = title[seed] * p_extra
        rows.append({"seed": seed + 1, "title_bye": title[seed],
                     "p_extra_round": p_extra,
                     "title_no_bye": no_bye,
                     "bye_value_pp": 100.0 * (title[seed] - no_bye)})
    return {"ratings": ratings, "title": title, "rows": rows,
            "top2_title_share": title[0] + title[1],
            "expected_matches": 5,
            "effective_contenders":
                1.0 / sum(p * p for p in title)}
