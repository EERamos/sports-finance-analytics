"""Valor del torneo play-in, exacto por DP (ola 28).

ILUSTRATIVO ETIQUETADO: ninguna liga, equipo, rating ni
valor real (bloqueo NBA sin cambios; la lotería del draft
es la ola 21 y el bye la ola 18). Formato genérico de
play-in: siembras 7 y 8 juegan, el ganador es la siembra 7
y el perdedor juega contra el ganador de 9 contra 10 por
la siembra 8. Ratings Elo supuestos decrecientes por
siembra y valores supuestos por destino (siembra 6
automática, 7, 8, eliminado con consuelo de lotería).

Titular con supuestos por defecto (Elo supuestos
1620/1580/1550/1520/1490/1460 para siembras 6-11; valores
supuestos $30/22/18/2 M): clasificar vale 81,9 % para la
siembra 7, 76,2 % la 8, 23,8 % la 9 y 18,1 % la 10;
valores esperados $17,28/16,03/5,80/4,89 M. La suma de
las cuatro es $44,0 M, idéntica a sin play-in
($22+18+2+2): el play-in no crea valor de siembra, lo
redistribuye y MUEVE los acantilados. El salto 8->9 se
suaviza ($16,0 M -> $10,2 M supuestos) pero aparecen o
crecen otros: 6->7 pasa de $8,0 M a $12,7 M y 10->11 de
$0 a $2,9 M. Suavizar un acantilado crea incentivos en
otro borde: el tanking no desaparece, cambia de siembra.
Declarado fuera: ventaja de localía, descanso, ingresos
de los partidos extra, valor real de lotería. Educación.
"""

RATINGS = {6: 1620.0, 7: 1580.0, 8: 1550.0, 9: 1520.0,
           10: 1490.0, 11: 1460.0}
# Valores supuestos por destino: siembra o 0 = eliminado.
VALUES = {6: 30.0, 7: 22.0, 8: 18.0, 0: 2.0}


def win_prob(rating_a, rating_b):
    return 1.0 / (1.0 + 10.0 ** (-(rating_a - rating_b) / 400.0))


def outcome_probs(seed, ratings=RATINGS):
    """P(destino) exacto por enumeración del cuadro play-in."""
    if seed == 6:
        return {6: 1.0, 7: 0.0, 8: 0.0, 0: 0.0}
    if seed == 11:
        return {6: 0.0, 7: 0.0, 8: 0.0, 0: 1.0}
    if seed not in (7, 8, 9, 10):
        raise ValueError("siembra 6-11")
    if seed in (7, 8):
        other = 8 if seed == 7 else 7
        p_first = win_prob(ratings[seed], ratings[other])
        p_9 = win_prob(ratings[9], ratings[10])
        p_second = p_9 * win_prob(ratings[seed], ratings[9]) \
            + (1.0 - p_9) * win_prob(ratings[seed],
                                     ratings[10])
        return {6: 0.0, 7: p_first,
                8: (1.0 - p_first) * p_second,
                0: (1.0 - p_first) * (1.0 - p_second)}
    other = 10 if seed == 9 else 9
    p_first = win_prob(ratings[seed], ratings[other])
    p_7 = win_prob(ratings[7], ratings[8])
    # El rival de la segunda ronda es el perdedor de 7-8.
    p_second = p_7 * win_prob(ratings[seed], ratings[8]) \
        + (1.0 - p_7) * win_prob(ratings[seed], ratings[7])
    return {6: 0.0, 7: 0.0, 8: p_first * p_second,
            0: 1.0 - p_first * p_second}


def analyze(gap_scale=1.0, values=VALUES):
    """gap_scale escala las brechas Elo supuestas (1 = defecto)."""
    if gap_scale < 0.0:
        raise ValueError("escala no negativa")
    base = RATINGS[8]
    ratings = {s: base + (r - base) * gap_scale
               for s, r in RATINGS.items()}
    rows = []
    for seed in range(6, 12):
        probs = outcome_probs(seed, ratings)
        ev = sum(values[d] * p for d, p in probs.items())
        no_playin = values[seed] if seed in (6, 7, 8) \
            else values[0]
        rows.append({"seed": seed, "rating": ratings[seed],
                     "probs": probs,
                     "p_qualify": probs[6] + probs[7] + probs[8],
                     "ev": ev, "ev_no_playin": no_playin,
                     "delta": ev - no_playin})
    cliffs = []
    for upper, lower in ((6, 7), (7, 8), (8, 9), (9, 10),
                         (10, 11)):
        a = rows[upper - 6]
        b = rows[lower - 6]
        cliffs.append({"from": upper, "to": lower,
                       "cliff": a["ev"] - b["ev"],
                       "cliff_no_playin":
                           a["ev_no_playin"] - b["ev_no_playin"]})
    return {"gap_scale": gap_scale, "ratings": ratings,
            "values": values, "rows": rows, "cliffs": cliffs,
            "total_ev_playin": sum(r["ev"] for r in rows[1:5]),
            "total_ev_no_playin": sum(
                r["ev_no_playin"] for r in rows[1:5])}
