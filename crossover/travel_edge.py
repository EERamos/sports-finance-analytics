"""Viaje, husos y descanso apilados (ola 14), modelo con anclas reales.

Honestidad de datos: la caché hermana nflverse (play-by-play, CC-BY
4.0 salvo FTN no usado) trae ``stadium``/``stadium_id``/``start_time``
pero NO coordenadas ni huso horario del estadio, y no verificamos una
fuente de coordenadas con licencia clara para republicar distancias.
Por tanto NO hay regresión de distancia/husos aquí: hay un conversor
que apila dos anclas REALES ya medidas en este repo, localía 27,4
pts Elo (ola 12, NFL 2021-2025, 53,9 %) y descanso ~5,9 pts Elo/día
(ola 13, pendiente +0,84 pp/día NO significativa: compatible con
cero), más un precio por huso horario cruzado que pone el lector
(defecto 4 pts/h, SUPUESTO ilustrativo, no medido; 0 = «el viaje no
vale nada»). Sumar efectos así supone aditividad en Elo e
independencia: una convención de precio, no una estimación causal.

Titular por defecto (visitante, semana corta -3 días, cruza 3 husos
a 4 pts/h supuesto): desplazamiento -29,7 pts -> 45,7 %, cuota justa
2,19 contra 2,00 neutral. El espejo (local descansado +3 días, sin
viaje): +45,1 pts -> 56,5 %. La lección: los efectos «de calendario»
solo muerden cuando se apilan, y dos de los tres sumandos son
pequeños o supuestos. Educación, no consejo de apuesta.
"""
from .elo_price import win_prob

HOME_ELO = 27.4        # ola 12: NFL real 2021-2025
REST_ELO_PER_DAY = 5.9  # ola 13: pendiente no significativa


def analyze(base_diff=0.0, home=0, rest_diff=-3.0, tz_hours=3.0,
            elo_per_tz_hour=4.0):
    """Precio apilado: base + localía + descanso - viaje (supuesto)."""
    if home not in (0, 1):
        raise ValueError("home es 0 (visitante) o 1 (local)")
    if tz_hours < 0 or elo_per_tz_hour < 0:
        raise ValueError("husos y precio por huso >= 0")
    home_shift = HOME_ELO if home else 0.0
    rest_shift = rest_diff * REST_ELO_PER_DAY
    travel_shift = -tz_hours * elo_per_tz_hour
    shift = home_shift + rest_shift + travel_shift
    p_base = win_prob(base_diff, 0.0)
    p = win_prob(base_diff + shift, 0.0)
    return {"base_diff": base_diff, "home": home,
            "rest_diff": rest_diff, "tz_hours": tz_hours,
            "elo_per_tz_hour": elo_per_tz_hour,
            "home_shift": home_shift, "rest_shift": rest_shift,
            "travel_shift": travel_shift, "shift": shift,
            "p_base": p_base, "p": p,
            "delta_pp": 100.0 * (p - p_base),
            "delta_bp": 10000.0 * (p - p_base),
            "fair_odds_base": 1.0 / p_base, "fair_odds": 1.0 / p}
