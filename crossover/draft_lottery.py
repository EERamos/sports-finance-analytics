"""Diseño de lotería del draft, DP exacto (ola 21), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, equipo ni ponderación
real (la NBA sigue bloqueada por red; esto es diseño, no la
lotería de nadie). Diez equipos ordenados de peor a mejor
récord supuesto; los 4 primeros picks se sortean sin reemplazo
con pesos w_i proporcionales a (11 - i)^alpha, donde alpha es
la perilla de diseño del lector: alpha=0 es sorteo plano (ayuda
solo vía orden de reserva), alpha grande concentra
en el peor (ayuda máxima, incentivo máximo a tankear). Los
picks 5-10 van por orden inverso de récord entre los no
sorteados, declarado. Probabilidades EXACTAS por DP sobre
subconjuntos (2^10 estados): P(equipo, pick) para todo pick,
pick esperado y la prima de tanking = pick esperado que se
gana bajando del puesto 5 al 1 en la tabla de pesos.

Titular con alpha=1 supuesto (pesos 10,9,...,1): el peor tiene
18,2 % del pick 1, 64,1 % de salir en el sorteo y pick
esperado 3,32 contra 4,00 con sorteo plano. La sorpresa del
diseño: la prima de tanking 5->1 vale 1,35 picks esperados
con alpha=1 y 1,33 incluso con alpha=0, casi todo el
incentivo a perder vive en el orden de reserva (el peor no
sorteado elige quinto), no en los pesos; subir alpha a 2 la
lleva solo a 1,69. La lotería no elimina el incentivo: lo
cotiza, y la perilla que manda es la que no se sortea. Límites: récord
supuesto exógeno (perder a propósito también cuesta taquilla
y desarrollo, fuera del modelo), sin protección de picks ni
traspasos (ola 14), un solo año. Educación, no diseño de
ninguna liga real.
"""

N_TEAMS = 10
N_DRAWN = 4


def weights(alpha=1.0, n_teams=N_TEAMS):
    if alpha < 0.0:
        raise ValueError("alpha >= 0")
    return [(n_teams + 1 - i) ** alpha
            for i in range(1, n_teams + 1)]


def pick_probabilities(alpha=1.0, n_teams=N_TEAMS,
                       n_drawn=N_DRAWN):
    """P[equipo][pick] exacta por DP sobre subconjuntos.

    Estado: conjunto ya sorteado; transición al siguiente pick
    con probabilidad proporcional al peso entre los restantes.
    Tras el sorteo, los no sorteados ocupan los picks restantes
    en orden de tabla (peor primero), declarado.
    """
    if not 1 <= n_drawn <= n_teams:
        raise ValueError("picks sorteados en [1, equipos]")
    w = weights(alpha, n_teams)
    total = sum(w)
    # dp[subconjunto sorteado] = probabilidad de llegar ahí.
    dp = {0: 1.0}
    probs = [[0.0] * n_teams for _ in range(n_teams)]
    for pick in range(n_drawn):
        nxt = {}
        for mask, p_mask in dp.items():
            drawn_w = sum(w[i] for i in range(n_teams)
                          if mask >> i & 1)
            for i in range(n_teams):
                if mask >> i & 1:
                    continue
                p = p_mask * w[i] / (total - drawn_w)
                probs[i][pick] += p
                nxt[mask | (1 << i)] = nxt.get(mask | (1 << i),
                                               0.0) + p
        dp = nxt
    for mask, p_mask in dp.items():
        rest = [i for i in range(n_teams) if not mask >> i & 1]
        for j, i in enumerate(rest):
            probs[i][n_drawn + j] += p_mask
    return probs


def analyze(alpha=1.0, n_teams=N_TEAMS, n_drawn=N_DRAWN):
    probs = pick_probabilities(alpha, n_teams, n_drawn)
    rows = []
    for i in range(n_teams):
        rows.append({
            "team_rank": i + 1,  # 1 = peor récord supuesto
            "weight": weights(alpha, n_teams)[i],
            "p_first": probs[i][0],
            "p_top_drawn": sum(probs[i][:n_drawn]),
            "expected_pick": sum((j + 1) * probs[i][j]
                                 for j in range(n_teams)),
            "probs": probs[i],
        })
    flat = pick_probabilities(0.0, n_teams, n_drawn)
    flat_expected = sum((j + 1) * flat[0][j]
                        for j in range(n_teams))
    ladder = []
    for a in (0.0, 0.5, 1.0, 1.5, 2.0):
        pr = pick_probabilities(a, n_teams, n_drawn)
        exp = [sum((j + 1) * pr[i][j] for j in range(n_teams))
               for i in range(n_teams)]
        ladder.append({"alpha": a, "p_first_worst": pr[0][0],
                       "expected_worst": exp[0],
                       "tanking_premium_5_to_1": exp[4] - exp[0]})
    return {
        "alpha": alpha, "n_teams": n_teams, "n_drawn": n_drawn,
        "rows": rows, "probs": probs,
        "p_first_worst": rows[0]["p_first"],
        "expected_worst": rows[0]["expected_pick"],
        "expected_fifth": rows[4]["expected_pick"],
        "tanking_premium_5_to_1": rows[4]["expected_pick"]
        - rows[0]["expected_pick"],
        "flat_expected": flat_expected,
        "ladder": ladder,
    }
