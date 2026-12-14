"""La ventaja de localía como precio (ola 12): ancla REAL + conversor.

Ancla real derivada (misma fuente y método que la paridad de la
ola 10): nflverse open data (play-by-play de nflfastR, CC-BY 4.0
salvo FTN, no usado) vía la caché del repo hermano sports-analytics,
temporada regular 2021-2025, excluidos 26 partidos en sede neutral:
1.333 partidos, el local ganó 717, perdió 612 y empató 4; con el
empate como media victoria, 53,9 % (error estándar ~1,4 pp) y margen
medio +2,06 puntos. Reproducible con
``python3 -m crossover --export-home docs/data/nfl_home.json``.

Conversión: si dos equipos iguales difieren solo por la localía,
p = 53,9 % equivale a 400*log10(p/(1-p)) = 27,4 puntos Elo. Es una
equivalencia descriptiva, no causal: el calendario no asigna la
localía al azar entre equipos de igual fuerza (rivales, descanso y
viaje no están controlados), y el tenis del repo hermano no tiene
local/visitante que medir. El conversor del sitio suma h puntos Elo
(supuesto del lector, 27 por defecto) a la diferencia base y lee el
precio: probabilidad, puntos básicos de probabilidad (1 pp = 100 pb)
y cuota justa. Educación, no consejo de apuesta.
"""
import csv
import gzip
import json
import math
import os

from .elo_price import win_prob

SOURCE = ("nflverse open data (play-by-play nflfastR) vía repo hermano "
          "sports-analytics, temporada regular 2021-2025, sede no "
          "neutral; CC-BY 4.0 (salvo FTN, no usado aquí)")

# Derivado de la caché hermana el 2026-12-13; --export-home lo
# regenera y el test lo contrasta contra el JSON exportado.
REAL_NFL_HOME = {"seasons": "2021-2025", "games": 1333,
                 "home_wins": 717, "away_wins": 612, "ties": 4,
                 "neutral_excluded": 26, "p_home": 0.5394,
                 "elo_equivalent": 27.4, "mean_margin": 2.06,
                 "se_pp": 1.37}


def elo_equivalent(p):
    """Puntos Elo que, entre iguales, producen la probabilidad p."""
    if not 0 < p < 1:
        raise ValueError("p en (0,1)")
    return 400.0 * math.log10(p / (1 - p))


def analyze(home_elo=27.0, base_diff=0.0):
    """Precio de la localía: h puntos Elo sobre una diferencia base.

    base_diff = Elo(local) - Elo(visitante) en cancha neutral.
    bp = puntos básicos de probabilidad ganados por la localía
    (delta de p x 10.000), el mismo lenguaje de los spreads.
    """
    if home_elo < 0:
        raise ValueError("la ventaja de localía no es negativa aquí")
    p_neutral = win_prob(base_diff, 0.0)
    p_home = win_prob(base_diff + home_elo, 0.0)
    return {"home_elo": home_elo, "base_diff": base_diff,
            "p_neutral": p_neutral, "p_home": p_home,
            "delta_pp": 100.0 * (p_home - p_neutral),
            "delta_bp": 10000.0 * (p_home - p_neutral),
            "fair_odds_neutral": 1.0 / p_neutral,
            "fair_odds_home": 1.0 / p_home,
            "odds_shortening_pct": 100.0 * (1.0 / p_home
                                            / (1.0 / p_neutral) - 1.0)}


def home_from_pbp(cache_dir, seasons=range(2021, 2026)):
    """Localía NFL real desde la caché hermana (solo lectura)."""
    games = {}
    for season in seasons:
        path = os.path.join(cache_dir,
                            f"play_by_play_{season}.csv.gz")
        with gzip.open(path, "rt", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            idx = {c: i for i, c in enumerate(header)}
            for row in reader:
                gid = row[idx["game_id"]]
                if gid not in games:
                    games[gid] = (row[idx["season_type"]],
                                  row[idx["result"]],
                                  row[idx["location"]])
    reg = [g for g in games.values() if g[0] == "REG"]
    home = [float(r) for _, r, loc in reg if loc == "Home"]
    neutral = len(reg) - len(home)
    wins = sum(1 for r in home if r > 0)
    losses = sum(1 for r in home if r < 0)
    ties = sum(1 for r in home if r == 0)
    p = (wins + 0.5 * ties) / len(home)
    return {"seasons": f"{min(seasons)}-{max(seasons)}",
            "games": len(home), "home_wins": wins,
            "away_wins": losses, "ties": ties,
            "neutral_excluded": neutral,
            "p_home": round(p, 4),
            "elo_equivalent": round(elo_equivalent(p), 1),
            "mean_margin": round(sum(home) / len(home), 2),
            "se_pp": round(100.0 * math.sqrt(p * (1 - p)
                                             / len(home)), 2)}


def export_from_sibling(cache_dir, out_path):
    payload = {"source": SOURCE,
               "note": "Empate = media victoria. Equivalencia Elo "
                       "descriptiva entre iguales; no causal (sin "
                       "control de calendario, descanso ni viaje).",
               "nfl_home": home_from_pbp(cache_dir)}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload
