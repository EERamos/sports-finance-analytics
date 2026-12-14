"""Estabilidad de los pesos del ensamble por año (ola 28), real.

La ola 22 eligió los pesos del gran ensamble (Elo apilado,
ranking, saque/resto) en validación 2018-2021: (0,50; 0,05;
0,45). ¿Ese triple es estable o un artefacto del periodo?
Aquí, sobre la MISMA muestra común y con los parámetros
internos heredados sin re-estimar, se re-elige el triple en
la rejilla del simplex (paso 0,05) año a año, 2018-2026
(2026 parcial hasta el corte), minimizando el Brier de ese
año. Es descriptivo e IN-SAMPLE por año: el óptimo anual
siempre gana o empata contra los pesos congelados en su
propio año, así que la ganancia anual es optimista por
construcción y se declara; lo que se lee es cuánto se mueve
el óptimo, no una recomendación de re-pesar cada año.

Titular: el peso del Elo es el estable (óptimos anuales
0,40-0,60, media 0,489, SD 0,057 en 9 años) y el reparto
ranking/saque-resto es el que baila (ranking 0,00-0,35,
saque/resto 0,20-0,55), sobre todo en 2026 parcial
(n=1.219, óptimo ranking 0,35, ganancia in-sample
+0,001090 optimista). En años completos 2018-2025 los
pesos congelados pierden como máximo 0,000255 de Brier
contra el óptimo de cada año: re-pesar cada año persigue
ruido, no señal. Caché ATP hermana, Sackmann CC BY-NC-SA 4.0,
corte 2026-05-25, 31.860 partidos; muestra común 2018-2026
con ambos 10+ previos y rankings presentes.
Regenerable: python3 -m crossover --export-weights-year
docs/data/ensemble_weights_by_year.json
"""
import collections
import json
import math

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob,
                             simplex_grid)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

FROZEN = (0.50, 0.05, 0.45)

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-weights-year.
REAL = {'cutoff': '2026-05-25',
 'frozen_weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45},
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'missing_rank': {'2018': 6,
                  '2019': 3,
                  '2020': 7,
                  '2021': 4,
                  '2022': 2,
                  '2023': 9,
                  '2024': 5,
                  '2025': 2},
 'missing_serve_stats': 1424,
 'rows': [{'brier_frozen': 0.21608,
           'brier_optimal': 0.21603,
           'gain_in_sample': 4.7e-05,
           'l1_distance': 0.1,
           'n': 2518,
           'weights': {'elo': 0.5, 'rank': 0.1, 'serve_return': 0.4},
           'year': 2018},
          {'brier_frozen': 0.21648,
           'brier_optimal': 0.21645,
           'gain_in_sample': 3.7e-05,
           'l1_distance': 0.1,
           'n': 2398,
           'weights': {'elo': 0.5, 'rank': 0.0, 'serve_return': 0.5},
           'year': 2019},
          {'brier_frozen': 0.20884,
           'brier_optimal': 0.20871,
           'gain_in_sample': 0.000132,
           'l1_distance': 0.2,
           'n': 1194,
           'weights': {'elo': 0.45, 'rank': 0.0, 'serve_return': 0.55},
           'year': 2020},
          {'brier_frozen': 0.2119,
           'brier_optimal': 0.2119,
           'gain_in_sample': 0.0,
           'l1_distance': 0.0,
           'n': 2335,
           'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45},
           'year': 2021},
          {'brier_frozen': 0.21076,
           'brier_optimal': 0.21068,
           'gain_in_sample': 7.9e-05,
           'l1_distance': 0.1,
           'n': 2515,
           'weights': {'elo': 0.55, 'rank': 0.0, 'serve_return': 0.45},
           'year': 2022},
          {'brier_frozen': 0.2154,
           'brier_optimal': 0.21537,
           'gain_in_sample': 3.3e-05,
           'l1_distance': 0.2,
           'n': 2463,
           'weights': {'elo': 0.4, 'rank': 0.1, 'serve_return': 0.5},
           'year': 2023},
          {'brier_frozen': 0.21236,
           'brier_optimal': 0.21214,
           'gain_in_sample': 0.00022,
           'l1_distance': 0.3,
           'n': 2662,
           'weights': {'elo': 0.6, 'rank': 0.1, 'serve_return': 0.3},
           'year': 2024},
          {'brier_frozen': 0.21652,
           'brier_optimal': 0.21627,
           'gain_in_sample': 0.000255,
           'l1_distance': 0.3,
           'n': 2428,
           'weights': {'elo': 0.45, 'rank': 0.2, 'serve_return': 0.35},
           'year': 2025},
          {'brier_frozen': 0.21502,
           'brier_optimal': 0.21393,
           'gain_in_sample': 0.00109,
           'l1_distance': 0.6,
           'n': 1219,
           'weights': {'elo': 0.45, 'rank': 0.35, 'serve_return': 0.2},
           'year': 2026}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'stability': {'elo': {'max': 0.6,
                       'mean': 0.4889,
                       'min': 0.4,
                       'sd': 0.0567},
               'rank': {'max': 0.35,
                        'mean': 0.1,
                        'min': 0.0,
                        'sd': 0.108},
               'serve_return': {'max': 0.55,
                                'mean': 0.4111,
                                'min': 0.2,
                                'sd': 0.1048}}}


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _collect_by_year(rows):
    """Replay idéntico al gran ensamble; triples por año."""
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = collections.defaultdict(list)
    missing_rank = collections.Counter()
    missing_serve = 0
    for r in rows:
        t = _ordinal(r["tourney_date"])
        for pid in (r["winner_id"], r["loser_id"]):
            if pid in elo:
                f = 0.5 ** (max(0, t - last[pid])
                            / (365.25 * HALF_LIFE))
                elo[pid] = 1500.0 + (elo[pid] - 1500.0) * f
                for s in surf.get(pid, {}):
                    surf[pid][s] = 1500.0 + (surf[pid][s]
                                             - 1500.0) * f
            last[pid] = t
        wn, ln = r["winner_id"], r["loser_id"]
        s = r["surface"] if r["surface"] in ("Hard", "Clay",
                                             "Grass") else "Hard"
        ew, el = elo.get(wn, 1500.0), elo.get(ln, 1500.0)
        sw = surf.get(wn, {}).get(s, 1500.0)
        sl = surf.get(ln, {}).get(s, 1500.0)
        diff = (1 - W_SURFACE) * (ew - el) \
            + W_SURFACE * (sw - sl)
        p_elo = 1.0 / (1.0 + 10.0 ** (-diff / 400.0))
        p_w_serve = serve_point_prob(serve.get(wn, 0.0),
                                     ret.get(ln, 0.0))
        p_l_serve = serve_point_prob(serve.get(ln, 0.0),
                                     ret.get(wn, 0.0))
        p_point = 0.5 * (p_w_serve + (1.0 - p_l_serve))
        p_sr = match_prob(p_point, BETA_SR)
        year = int(r["tourney_date"][:4])
        if year >= 2018 and played[wn] >= 10 \
                and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
            except (TypeError, ValueError):
                missing_rank[year] += 1
            else:
                data[year].append(
                    (p_elo, rank_prob(wr, lr, BETA_RANK), p_sr))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p_elo)
        elo[ln] = el - K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p_elo)
        played[wn] += 1
        played[ln] += 1
        updated = False
        for pid, opp, pre, expected in (
                (wn, ln, "w", p_w_serve), (ln, wn, "l", p_l_serve)):
            sv = _num(r.get(pre + "_svpt"))
            w1 = _num(r.get(pre + "_1stWon"))
            w2 = _num(r.get(pre + "_2ndWon"))
            if sv and w1 is not None and w2 is not None:
                err = (w1 + w2) / sv - expected
                serve[pid] = serve.get(pid, 0.0) + K_SR * err
                ret[opp] = ret.get(opp, 0.0) - K_SR * err
                updated = True
        if not updated:
            missing_serve += 1
    return data, missing_rank, missing_serve


def _brier(entries, weights):
    return sum((grand_prob(*triple, weights) - 1.0) ** 2
               for triple in entries) / len(entries)


def year_row(year, entries):
    """Óptimo in-sample del año vs pesos congelados."""
    if not entries:
        raise ValueError("año sin partidos puntuables")
    best = min(simplex_grid(),
               key=lambda w: _brier(entries, w))
    b_best = _brier(entries, best)
    b_frozen = _brier(entries, FROZEN)
    return {"year": year, "n": len(entries),
            "weights": {"elo": best[0], "rank": best[1],
                        "serve_return": best[2]},
            "brier_optimal": round(b_best, 5),
            "brier_frozen": round(b_frozen, 5),
            "gain_in_sample": round(b_frozen - b_best, 6),
            "l1_distance": round(
                sum(abs(a - b) for a, b in zip(best, FROZEN)), 4)}


def stability(rows):
    """Rango y SD de cada peso óptimo entre años."""
    out = {}
    for key in ("elo", "rank", "serve_return"):
        xs = [r["weights"][key] for r in rows]
        mean = sum(xs) / len(xs)
        sd = math.sqrt(sum((x - mean) ** 2 for x in xs)
                       / len(xs))
        out[key] = {"min": min(xs), "max": max(xs),
                    "mean": round(mean, 4), "sd": round(sd, 4)}
    return out


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect_by_year(rows)
    years = [year_row(y, data[y]) for y in sorted(data)]
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "missing_rank": {str(y): missing_rank[y]
                             for y in sorted(missing_rank)},
            "missing_serve_stats": missing_serve,
            "rows": years, "stability": stability(years)}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_rank": data["missing_rank"],
        "missing_serve_stats": data["missing_serve_stats"],
        "rows": data["rows"], "stability": data["stability"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Fila real por año + estabilidad entre años."""
    rows = REAL["rows"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("año fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "frozen": {"elo": FROZEN[0], "rank": FROZEN[1],
                       "serve_return": FROZEN[2]},
            "stability": REAL["stability"],
            "total_n": sum(r["n"] for r in rows),
            "max_gain": max(rows,
                            key=lambda r: r["gain_in_sample"]),
            "min_gain": min(rows,
                            key=lambda r: r["gain_in_sample"])}
