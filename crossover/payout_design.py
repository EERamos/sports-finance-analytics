"""Diseño de la estructura de premios (ola 13): DP exacto, ratings
HIPOTÉTICOS.

Extiende el premio EV (ola 6) y la siembra (ola 12): mismo cuadro
sembrado de 8 con ratings inventados (2.100 bajando por el paso del
lector, 50 por defecto) y probabilidades de etapa EXACTAS por DP
(título, final, semifinal). Ningún torneo, bolsa ni reparto real:
la bolsa es 100 unidades y el diseño es una sola palanca de
convexidad, la razón r entre rondas, cuartofinalista cobra a,
semifinalista a*r, finalista a*r^2, campeón a*r^3, con a fijado
para que la bolsa sume 100. Con r=2 reproduce el reparto redondo de
la ola 6 (40/20/10/5); r=1 es plano (12,5 para todos).

La tensión de diseño: subir r concentra el valor esperado en el
favorito y expulsa al débil. Por defecto (paso 50, r=2, cuota de
entrada 10): el campeón cobra 40, EV semilla 1 = 23,9 contra
EV semilla 8 = 6,0 (razón 4,0x); el débil pierde 4,0 en esperanza
pagando la entrada y el favorito gana 13,9. Con r=3 el campeón
cobra 58,7 y la razón de EV sube a 9,1x (EV8 = 3,3): espectáculo
de favorito, campo que no entra. Con campo igualado (paso 0) todo
EV es 12,5 sea cual sea r: la convexidad solo muerde si hay
diferencias de fuerza, igual que la siembra (ola 12). La suma de
EV es la bolsa (identidad testeada): diseñar premios redistribuye,
no crea dinero.
"""
from . import seeding


def stage_probs(step=50.0):
    """P(semifinal), P(final), P(título) exactas por semilla 1-8."""
    ratings = seeding.hypothetical_ratings(step)
    rounds = seeding._rounds(seeding.SEED_ORDER, ratings)

    def reach(round_index):
        out = [0.0] * 8
        for node in rounds[round_index]:
            for i, p in node.items():
                out[i] += p
        return out

    return reach(0), reach(1), reach(2)


def analyze(ratio=2.0, step=50.0, entry_fee=10.0, pool=100.0):
    """Convexidad r, fuerza del campo (paso Elo) y cuota de entrada."""
    if ratio < 1:
        raise ValueError("razón entre rondas >= 1")
    if entry_fee < 0 or pool <= 0:
        raise ValueError("cuota >= 0 y bolsa > 0")
    sf, fin, title = stage_probs(step)
    # 4 cuartofinalistas, 2 semifinalistas, 1 finalista, 1 campeón.
    base = pool / (4 + 2 * ratio + ratio ** 2 + ratio ** 3)
    prizes = {"quarterfinalist": base,
              "semifinalist": base * ratio,
              "finalist": base * ratio ** 2,
              "champion": base * ratio ** 3}
    evs = [title[i] * prizes["champion"]
           + (fin[i] - title[i]) * prizes["finalist"]
           + (sf[i] - fin[i]) * prizes["semifinalist"]
           + (1 - sf[i]) * prizes["quarterfinalist"]
           for i in range(8)]
    return {"ratio": ratio, "step": step, "entry_fee": entry_fee,
            "pool": pool, "prizes": prizes, "evs": evs,
            "ev_top": evs[0], "ev_bottom": evs[7],
            "ev_ratio": evs[0] / evs[7] if evs[7] else float("inf"),
            "net_top": evs[0] - entry_fee,
            "net_bottom": evs[7] - entry_fee,
            "champion_share": prizes["champion"] / pool,
            "title_top": title[0], "title_bottom": title[7]}
