"""Descanso y viaje como precio (ola 13): ancla REAL + conversor.

Ancla real derivada (misma fuente que localía, ola 12, y paridad,
ola 10): nflverse open data (play-by-play de nflfastR, CC-BY 4.0
salvo FTN, no usado) vía la caché del repo hermano sports-analytics,
temporada regular 2021-2025, sede no neutral. El descanso de cada
equipo se deriva de ``game_date``: días desde su partido anterior de
temporada regular en la misma temporada (la semana 1 no tiene previo
y queda fuera; 1.256 de 1.333 partidos con ambos descansos).

Resultado honesto: la señal es pequeña y ruidosa, mucho menor que la
localía (27,4 pts Elo). El equipo con más descanso ganó el 50,1 %
cuando el diferencial no era cero (n=493); solo con |diferencial| >= 3
días sube a 54,3 % (n=293). La regresión lineal de probabilidad del
local sobre el diferencial (local - visitante) da +0,84 pp por día
(EE ~0,57 pp: ni siquiera se distingue de cero al 5 %),
equivalente a ~5,9 puntos Elo por día cerca del 50 % si se toma
al pie de la letra.
Los cubos no son monótonos (el local en semana corta ganó 63,8 %,
n=98: el calendario de jueves/lunes selecciona quién juega corto, no
es un experimento). Descriptivo, NO causal: fuerza de rivales,
localía y selección de calendario no están controlados. Reproducible
con ``python3 -m crossover --export-rest docs/data/nfl_rest.json``.

El conversor suma diferencial_días x Elo/día (supuestos del lector,
defecto +3 días a 6 pts/día = +18 pts: 50,0 % -> 52,6 %, +259 pb,
cuota justa 2,00 -> 1,90) a la diferencia base, igual que la pieza
de localía. Educación, no consejo de apuesta.
"""
import csv
import gzip
import json
import math
import os
from datetime import date

from .elo_price import win_prob
from .home_advantage import elo_equivalent

SOURCE = ("nflverse open data (play-by-play nflfastR) vía repo hermano "
          "sports-analytics, temporada regular 2021-2025, sede no "
          "neutral; descanso derivado de game_date; CC-BY 4.0 "
          "(salvo FTN, no usado aquí)")

# Derivado de la caché hermana el 2026-12-13; --export-rest lo
# regenera y el test lo contrasta contra el JSON exportado.
REAL_NFL_REST = {
    "seasons": "2021-2025", "games_with_rest": 1256,
    "more_rest_win_pct": 0.501, "more_rest_n": 493,
    "big_diff_win_pct": 0.5427, "big_diff_n": 293,
    "slope_pp_per_day": 0.84, "slope_se_pp": 0.57,
    "elo_per_day": 5.9,
    "buckets": [
        {"label": "<=-4", "n": 63, "home_win_pct": 0.4841,
         "mean_margin": 0.83},
        {"label": "-3..-1", "n": 187, "home_win_pct": 0.5775,
         "mean_margin": 2.54},
        {"label": "0", "n": 763, "home_win_pct": 0.5341,
         "mean_margin": 1.91},
        {"label": "1..3", "n": 167, "home_win_pct": 0.518,
         "mean_margin": 2.34},
        {"label": ">=4", "n": 76, "home_win_pct": 0.6447,
         "mean_margin": 5.01},
    ],
    "home_short_week": {"n": 98, "home_win_pct": 0.6378},
    "home_off_bye": {"n": 61, "home_win_pct": 0.6393},
}


def analyze(rest_diff=3.0, elo_per_day=6.0, base_diff=0.0):
    """Precio del descanso: días x Elo/día sobre una diferencia base.

    rest_diff = descanso del equipo de interés menos el del rival, en
    días (puede ser negativo). bp = puntos básicos de probabilidad.
    """
    if elo_per_day < 0:
        raise ValueError("Elo por día >= 0")
    elo_shift = rest_diff * elo_per_day
    p_base = win_prob(base_diff, 0.0)
    p_rest = win_prob(base_diff + elo_shift, 0.0)
    return {"rest_diff": rest_diff, "elo_per_day": elo_per_day,
            "base_diff": base_diff, "elo_shift": elo_shift,
            "p_base": p_base, "p_rest": p_rest,
            "delta_pp": 100.0 * (p_rest - p_base),
            "delta_bp": 10000.0 * (p_rest - p_base),
            "fair_odds_base": 1.0 / p_base,
            "fair_odds_rest": 1.0 / p_rest}


def rest_from_pbp(cache_dir, seasons=range(2021, 2026)):
    """Descanso NFL real desde la caché hermana (solo lectura)."""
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
                    games[gid] = (row[idx["season"]],
                                  row[idx["season_type"]],
                                  row[idx["game_date"]],
                                  row[idx["home_team"]],
                                  row[idx["away_team"]],
                                  row[idx["result"]],
                                  row[idx["location"]])
    reg = [g for g in games.values() if g[1] == "REG"]
    last = {}
    rows = []  # (diff local-visita, descanso local, visita, margen)
    for season, _, gdate, home, away, result, loc in sorted(
            reg, key=lambda g: (g[2], g[0])):
        day = date.fromisoformat(gdate)
        home_rest = (day - last[(season, home)]).days \
            if (season, home) in last else None
        away_rest = (day - last[(season, away)]).days \
            if (season, away) in last else None
        last[(season, home)] = day
        last[(season, away)] = day
        if home_rest is not None and away_rest is not None \
                and loc == "Home":
            rows.append((home_rest - away_rest, home_rest,
                         away_rest, float(result)))

    def win_pct(subset, home_perspective=True):
        wins = 0.0
        for diff, _, _, margin in subset:
            won = margin > 0 if home_perspective else \
                (margin > 0) == (diff > 0)
            wins += 1.0 if won and margin != 0 else \
                0.5 if margin == 0 else 0.0
        return round(wins / len(subset), 4) if subset else None

    buckets = []
    for label, lo, hi in (("<=-4", -99, -4), ("-3..-1", -3, -1),
                          ("0", 0, 0), ("1..3", 1, 3),
                          (">=4", 4, 99)):
        subset = [r for r in rows if lo <= r[0] <= hi]
        buckets.append({
            "label": label, "n": len(subset),
            "home_win_pct": win_pct(subset),
            "mean_margin": round(
                sum(r[3] for r in subset) / len(subset), 2)})
    nonzero = [r for r in rows if r[0] != 0]
    big = [r for r in rows if abs(r[0]) >= 3]
    # Regresión lineal de probabilidad: gana local ~ diferencial.
    xs = [float(r[0]) for r in rows]
    ys = [1.0 if r[3] > 0 else 0.5 if r[3] == 0 else 0.0
          for r in rows]
    n = len(rows)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    intercept = my - slope * mx
    resid = [y - (intercept + slope * x) for x, y in zip(xs, ys)]
    se = math.sqrt(sum(e * e for e in resid) / (n - 2) / sxx)
    # Elo/día: pendiente dividida por dp/dElo en p = intercepto.
    dp_delo = math.log(10) / 400.0 * intercept * (1 - intercept)
    short = [r for r in rows if r[1] <= 6 and r[2] >= 7]
    bye = [r for r in rows if r[1] >= 13 and r[2] <= 8]
    return {"seasons": f"{min(seasons)}-{max(seasons)}",
            "games_with_rest": n,
            "more_rest_win_pct": win_pct(nonzero, False),
            "more_rest_n": len(nonzero),
            "big_diff_win_pct": win_pct(big, False),
            "big_diff_n": len(big),
            "slope_pp_per_day": round(100.0 * slope, 2),
            "slope_se_pp": round(100.0 * se, 2),
            "elo_per_day": round(slope / dp_delo, 1),
            "buckets": buckets,
            "home_short_week": {"n": len(short),
                                "home_win_pct": win_pct(short)},
            "home_off_bye": {"n": len(bye),
                             "home_win_pct": win_pct(bye)}}


def export_from_sibling(cache_dir, out_path):
    payload = {"source": SOURCE,
               "note": "Empate = media victoria. Descanso = días "
                       "desde el partido anterior de temporada "
                       "regular (misma temporada). Descriptivo, no "
                       "causal: calendario, localía y rivales no "
                       "controlados; cubos no monótonos.",
               "nfl_rest": rest_from_pbp(cache_dir)}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload
