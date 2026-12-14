"""Cobertura escalonada de un futuro de campeonato (ola 17).

SIMULADOR ETIQUETADO: ninguna cuota real (términos de la fuente,
ola 2), ningún equipo ni torneo real. La trayectoria de
probabilidad del título y el margen de la casa son supuestos del
lector; la aritmética de cobertura es exacta.

La idea: apuestas S a cuota inicial O0 a que un equipo gana el
torneo. En cada ronda puedes cubrir apostando contra él (al
«campo») a la cuota o_r que ofrece el mercado en ese momento. Si
en total cumples suma(h_r * o_r) = S*O0, el beneficio queda
bloqueado sea cual sea el resultado:

  campeón:    S*(O0-1) - suma(h_r)
  no campeón: -S + suma(h_r*(o_r-1))     (iguales por construcción)

Cubrir todo en una ronda r cuesta h = S*O0/o_r y bloquea
S*(O0-1) - S*O0/o_r: cuanto más tarde (o_r mayor, porque el campo
ya es improbable), menos stake de cobertura y más beneficio
bloqueado, pero entre tanto el equipo puede caer y te quedas
con el -S sin cubrir. La escalera reparte el objetivo en
fracciones iguales por ronda (h_r = S*O0/(R*o_r)): bloquea un
beneficio intermedio si se completa, y si el equipo cae tras la
ronda r, las coberturas ya puestas amortiguan la pérdida.

Supuestos declarados: probabilidad de título p_r interpolada
geométricamente de p0=1/O0 a p_final en R rondas; cuota de
cobertura o_r = (1-margen)/(1-p_r) (margen cargado al campo);
sin límites de apuesta, sin impuestos, la cobertura siempre está
disponible a esa cuota, en la realidad el mercado puede no
ofrecer «campo» y cubrir ronda a ronda contra el rival de turno
tiene otra aritmética (riesgo de base). Educación, no consejo.
"""


def analyze(stake=100.0, odds0=9.0, rounds=4, p_final=0.68,
            margin=0.05):
    """Escalera de cobertura con supuestos del lector.

    Devuelve filas por ronda (p, cuota de cobertura, stake de la
    escalera, beneficio si cae ahí, beneficio bloqueado si se
    cubriera todo ahí) y los totales de la escalera completa.
    """
    if stake <= 0:
        raise ValueError("stake debe ser positivo")
    if odds0 <= 1.0:
        raise ValueError("odds0 debe ser > 1")
    if rounds < 1:
        raise ValueError("rounds debe ser >= 1")
    p0 = 1.0 / odds0
    if not p0 < p_final < 1.0:
        raise ValueError("p_final debe estar entre 1/odds0 y 1")
    if not 0.0 <= margin < 1.0:
        raise ValueError("margin debe estar en [0, 1)")

    target = stake * odds0  # suma(h_r * o_r) que bloquea el beneficio
    rows = []
    hedge_staked = 0.0       # suma(h_i) hasta la ronda actual
    hedge_return_if_out = 0.0  # suma(h_i*(o_i-1)) hasta la ronda
    for r in range(1, rounds + 1):
        p = p0 * (p_final / p0) ** (r / rounds)
        o = (1.0 - margin) / (1.0 - p)
        h = target / (rounds * o)
        hedge_staked += h
        hedge_return_if_out += h * (o - 1.0)
        rows.append({
            "round": r, "p_title": p, "hedge_odds": o,
            "hedge_stake": h,
            "profit_if_out_here": -stake + hedge_return_if_out,
            "locked_if_all_here": stake * (odds0 - 1.0)
            - target / o,
            "full_hedge_stake_here": target / o,
        })
    locked_ladder = stake * (odds0 - 1.0) - hedge_staked
    return {
        "stake": stake, "odds0": odds0, "rounds": rounds,
        "p0": p0, "p_final": p_final, "margin": margin,
        "rows": rows,
        "total_hedge_staked": hedge_staked,
        "locked_ladder": locked_ladder,
        # Identidad: con la escalera completa, campeón y no campeón
        # pagan lo mismo (ver docstring).
        "profit_champion": stake * (odds0 - 1.0) - hedge_staked,
        "profit_not_champion": -stake + hedge_return_if_out,
        "locked_first_round": rows[0]["locked_if_all_here"],
        "locked_last_round": rows[-1]["locked_if_all_here"],
        "unhedged_champion": stake * (odds0 - 1.0),
        "unhedged_out": -stake,
    }
