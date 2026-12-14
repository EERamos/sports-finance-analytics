"""Paridad competitiva de una liga (ola 10): datos REALES derivados.

Fuente: nflverse open data (play-by-play de nflfastR), temporadas
2021-2025, caché del repo hermano sports-analytics (nfl/cache/).
Licencia: nflverse es CC-BY 4.0 salvo FTN (documentación de nflreadpy,
verificada en la ola 3); aquí solo se usa el resultado de cada partido
de temporada regular (season_type=REG), no charting FTN. Atribución en
sitio, README y JSON exportado.

Métricas (metodología clásica de economía del deporte):
  - SD del win% entre los 32 equipos (empate = 0,5 victorias).
  - Benchmark idealizado de Noll-Scully: si todos fueran iguales,
    SD(win%) = 0,5/sqrt(G) con G partidos por equipo; el ratio
    SD/ideal > 1 mide desigualdad de fuerza más allá del azar.
    Con G desigual (2022: un partido cancelado, 271 en vez de 272)
    el ideal usa la media de 0,25/G_i entre equipos.
  - Gini de victorias totales (0 = reparto igual).
Límites declarados: el benchmark supone partidos independientes e
idénticos (ignora calendario, localía y que ganarle a alguien es
perder contra alguien); 17 partidos es una muestra corta, así que el
ratio de una temporada es ruidoso, por eso se muestran cinco.
Exportación: python3 -m crossover --export-parity docs/data/nfl_parity.json
"""
import csv
import gzip
import json
import math
import os
import statistics

SOURCE = ("nflverse open data (play-by-play nflfastR) vía repo hermano "
          "sports-analytics, temporada regular; CC-BY 4.0 (salvo FTN, "
          "no usado aquí)")

# Derivados de la caché hermana el 2026-12-13; --export-parity los
# regenera y el test los contrasta contra el JSON exportado.
REAL_SEASONS = [
    {"season": 2021, "games": 272, "ties": 1, "sd_winpct": 0.1669,
     "ideal_sd": 0.1213, "noll_scully": 1.376, "gini_wins": 0.189,
     "best": 0.7647, "worst": 0.1765},
    {"season": 2022, "games": 271, "ties": 2, "sd_winpct": 0.1809,
     "ideal_sd": 0.1215, "noll_scully": 1.489, "gini_wins": 0.200,
     "best": 0.8235, "worst": 0.1765},
    {"season": 2023, "games": 272, "ties": 0, "sd_winpct": 0.1591,
     "ideal_sd": 0.1213, "noll_scully": 1.312, "gini_wins": 0.178,
     "best": 0.7647, "worst": 0.1176},
    {"season": 2024, "games": 272, "ties": 0, "sd_winpct": 0.2146,
     "ideal_sd": 0.1213, "noll_scully": 1.770, "gini_wins": 0.245,
     "best": 0.8824, "worst": 0.1765},
    {"season": 2025, "games": 272, "ties": 1, "sd_winpct": 0.2004,
     "ideal_sd": 0.1213, "noll_scully": 1.653, "gini_wins": 0.230,
     "best": 0.8235, "worst": 0.1765},
]


def parity_metrics(win_totals, games_per_team):
    """win_totals: victorias (empate=0,5) por equipo; G por equipo."""
    if len(win_totals) != len(games_per_team) or not win_totals:
        raise ValueError("listas de equipos inconsistentes")
    winpct = [w / g for w, g in zip(win_totals, games_per_team)]
    sd = statistics.pstdev(winpct)
    ideal = math.sqrt(statistics.mean(0.25 / g for g in games_per_team))
    total = sum(win_totals)
    gini = (sum(abs(a - b) for a in win_totals for b in win_totals)
            / (2 * len(win_totals) * total)) if total else 0.0
    return {"teams": len(win_totals), "sd_winpct": sd, "ideal_sd": ideal,
            "noll_scully": sd / ideal if ideal else float("inf"),
            "gini_wins": gini, "best": max(winpct), "worst": min(winpct),
            "mean_winpct": statistics.mean(winpct)}


def season_from_pbp(path):
    """Standings de temporada regular desde un play_by_play_YYYY.csv.gz."""
    games = {}
    with gzip.open(path, "rt", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        idx = {c: i for i, c in enumerate(header)}
        for row in reader:
            gid = row[idx["game_id"]]
            if gid not in games:
                games[gid] = (row[idx["season_type"]],
                              row[idx["home_team"]], row[idx["away_team"]],
                              row[idx["result"]])
    wins, played, ties = {}, {}, 0
    reg = [g for g in games.values() if g[0] == "REG"]
    for _, home, away, result in reg:
        for team in (home, away):
            wins.setdefault(team, 0.0)
            played[team] = played.get(team, 0) + 1
        result = float(result)
        if result > 0:
            wins[home] += 1
        elif result < 0:
            wins[away] += 1
        else:
            wins[home] += 0.5
            wins[away] += 0.5
            ties += 1
    teams = sorted(wins)
    metrics = parity_metrics([wins[t] for t in teams],
                             [played[t] for t in teams])
    metrics.update({"games": len(reg), "ties": ties,
                    "win_totals": {t: wins[t] for t in teams}})
    return metrics


def export_from_sibling(cache_dir, out_path, seasons=range(2021, 2026)):
    rows = []
    for season in seasons:
        path = os.path.join(cache_dir, f"play_by_play_{season}.csv.gz")
        m = season_from_pbp(path)
        rows.append({"season": season, **m})
    payload = {"source": SOURCE, "seasons": rows}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload
