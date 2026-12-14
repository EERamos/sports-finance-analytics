"""Desglose del gran ensamble por superficie y nivel (ola 24).

La ola 22 midió la ganancia agregada del gran ensamble
(0,50/0,05/0,45) en test 2022-2026: +0,00170 de Brier contra
el Elo solo y +0,00008 contra Elo+saque/resto; la ola 23 le
puso intervalos bootstrap. ¿Dónde vive esa ganancia? Aquí se
reparte la MISMA muestra común (n=8.445 validación,
11.287 test) por superficie (dura/arcilla/hierba) y por
nivel de torneo (código tourney_level de la fuente: G Grand
Slam, M Masters 1000, A ATP 250/500, D Davis Cup, F Finales,
O otros), sin re-elegir pesos ni parámetros: desglose
descriptivo fuera de muestra, no una búsqueda de subgrupos
para re-optimizar. Cada fila trae n, Brier del gran ensamble,
ganancia contra Elo solo y contra Elo+saque/resto, y la
contribución a la ganancia agregada (ganancia x n/N), que
suma exactamente el total de la ola 22.

Titular en test: contra el Elo solo el ensamble gana en las
tres superficies, pero por partido la hierba aporta poco
(+0,00035, n=1.113) frente a dura (+0,00196) y arcilla
(+0,00165); la dura domina la contribución por volumen.
La migaja contra Elo+saque/resto vive en arcilla
(+0,00022) y es negativa en hierba (-0,00017) y en Grand
Slam (-0,00015): el ranking ayuda donde el saque/resto
sabe menos, no donde ya manda. Por nivel, ATP 250/500 y
Masters concentran casi toda la contribución contra Elo;
los grupos F (n=79) y O (n=59) son demasiado chicos para
leerlos. Límites: subgrupos correlacionados con formato
(Bo5 vive en Grand Slam), sin intervalos por subgrupo, el
bootstrap de la ola 23 es del agregado, y superficie
desconocida/alfombra se mapea a dura en el rating como en
la ola 22 (en la muestra común no aparece ninguna).
Caché ATP hermana, Sackmann CC BY-NC-SA 4.0, corte
2026-05-25, 31.860 partidos. Regenerable:
python3 -m crossover --export-breakdown docs/data/ensemble_breakdown.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

GRAND_WEIGHTS = (0.5, 0.05, 0.45)
ELO_WEIGHTS = (1.0, 0.0, 0.0)
SR_WEIGHTS = (0.55, 0.0, 0.45)
SURFACE_LABELS = {"Hard": "Dura", "Clay": "Arcilla",
                  "Grass": "Hierba"}
LEVEL_LABELS = {"G": "Grand Slam (G)", "M": "Masters 1000 (M)",
                "A": "ATP 250/500 (A)", "D": "Davis Cup (D)",
                "F": "Finales (F)",
                "O": "Nivel O (código de la fuente)"}
VIEWS = [("test 2022-2026", "superficie"),
         ("test 2022-2026", "nivel"),
         ("validación 2018-2021", "superficie"),
         ("validación 2018-2021", "nivel")]

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-breakdown (ver docstring).
REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "weights": {"elo": 0.5, "rank": 0.05,
                "serve_return": 0.45},
    "totals": {'test 2022-2026': {'n': 11287,
                    'brier_grand': 0.21385,
                    'gain_vs_elo': 0.001704,
                    'gain_vs_sr': 7.9e-05},
 'validación 2018-2021': {'n': 8445,
                          'brier_grand': 0.21402,
                          'gain_vs_elo': 0.001987,
                          'gain_vs_sr': 4e-06}},
    "rows": [{'period': 'test 2022-2026',
  'cut': 'superficie',
  'group': 'Hard',
  'label': 'Dura',
  'n': 6644,
  'share': 0.5886,
  'brier_grand': 0.21282,
  'brier_elo': 0.21478,
  'gain_vs_elo': 0.00196,
  'brier_sr': 0.21286,
  'gain_vs_sr': 4.2e-05,
  'contribution_vs_elo': 0.001154,
  'accuracy': 0.6556},
 {'period': 'test 2022-2026',
  'cut': 'superficie',
  'group': 'Clay',
  'label': 'Arcilla',
  'n': 3530,
  'share': 0.3127,
  'brier_grand': 0.21737,
  'brier_elo': 0.21902,
  'gain_vs_elo': 0.001649,
  'brier_sr': 0.2176,
  'gain_vs_sr': 0.000224,
  'contribution_vs_elo': 0.000516,
  'accuracy': 0.6385},
 {'period': 'test 2022-2026',
  'cut': 'superficie',
  'group': 'Grass',
  'label': 'Hierba',
  'n': 1113,
  'share': 0.0986,
  'brier_grand': 0.20883,
  'brier_elo': 0.20918,
  'gain_vs_elo': 0.000348,
  'brier_sr': 0.20867,
  'gain_vs_sr': -0.000165,
  'contribution_vs_elo': 3.4e-05,
  'accuracy': 0.6748},
 {'period': 'test 2022-2026',
  'cut': 'nivel',
  'group': 'A',
  'label': 'ATP 250/500 (A)',
  'n': 5842,
  'share': 0.5176,
  'brier_grand': 0.22174,
  'brier_elo': 0.22363,
  'gain_vs_elo': 0.001883,
  'brier_sr': 0.22186,
  'gain_vs_sr': 0.000114,
  'contribution_vs_elo': 0.000974,
  'accuracy': 0.6306},
 {'period': 'test 2022-2026',
  'cut': 'nivel',
  'group': 'M',
  'label': 'Masters 1000 (M)',
  'n': 2925,
  'share': 0.2591,
  'brier_grand': 0.21911,
  'brier_elo': 0.22118,
  'gain_vs_elo': 0.002067,
  'brier_sr': 0.21924,
  'gain_vs_sr': 0.000126,
  'contribution_vs_elo': 0.000536,
  'accuracy': 0.6468},
 {'period': 'test 2022-2026',
  'cut': 'nivel',
  'group': 'G',
  'label': 'Grand Slam (G)',
  'n': 2002,
  'share': 0.1774,
  'brier_grand': 0.18352,
  'brier_elo': 0.18388,
  'gain_vs_elo': 0.000369,
  'brier_sr': 0.18337,
  'gain_vs_sr': -0.000148,
  'contribution_vs_elo': 6.5e-05,
  'accuracy': 0.7228},
 {'period': 'test 2022-2026',
  'cut': 'nivel',
  'group': 'D',
  'label': 'Davis Cup (D)',
  'n': 380,
  'share': 0.0337,
  'brier_grand': 0.21998,
  'brier_elo': 0.22326,
  'gain_vs_elo': 0.00328,
  'brier_sr': 0.22032,
  'gain_vs_sr': 0.000348,
  'contribution_vs_elo': 0.00011,
  'accuracy': 0.6368},
 {'period': 'test 2022-2026',
  'cut': 'nivel',
  'group': 'F',
  'label': 'Finales (F)',
  'n': 79,
  'share': 0.007,
  'brier_grand': 0.20739,
  'brier_elo': 0.21088,
  'gain_vs_elo': 0.003492,
  'brier_sr': 0.20756,
  'gain_vs_sr': 0.000169,
  'contribution_vs_elo': 2.4e-05,
  'accuracy': 0.6835},
 {'period': 'test 2022-2026',
  'cut': 'nivel',
  'group': 'O',
  'label': 'Nivel O (código de la fuente)',
  'n': 59,
  'share': 0.0052,
  'brier_grand': 0.16936,
  'brier_elo': 0.16809,
  'gain_vs_elo': -0.001272,
  'brier_sr': 0.16943,
  'gain_vs_sr': 7e-05,
  'contribution_vs_elo': -7e-06,
  'accuracy': 0.7119},
 {'period': 'validación 2018-2021',
  'cut': 'superficie',
  'group': 'Hard',
  'label': 'Dura',
  'n': 5152,
  'share': 0.6101,
  'brier_grand': 0.21239,
  'brier_elo': 0.21426,
  'gain_vs_elo': 0.001873,
  'brier_sr': 0.21239,
  'gain_vs_sr': 0.0,
  'contribution_vs_elo': 0.001142,
  'accuracy': 0.6574},
 {'period': 'validación 2018-2021',
  'cut': 'superficie',
  'group': 'Clay',
  'label': 'Arcilla',
  'n': 2437,
  'share': 0.2886,
  'brier_grand': 0.21823,
  'brier_elo': 0.22045,
  'gain_vs_elo': 0.002226,
  'brier_sr': 0.21825,
  'gain_vs_sr': 2e-05,
  'contribution_vs_elo': 0.000642,
  'accuracy': 0.6405},
 {'period': 'validación 2018-2021',
  'cut': 'superficie',
  'group': 'Grass',
  'label': 'Hierba',
  'n': 856,
  'share': 0.1014,
  'brier_grand': 0.2118,
  'brier_elo': 0.21379,
  'gain_vs_elo': 0.001992,
  'brier_sr': 0.21178,
  'gain_vs_sr': -1.9e-05,
  'contribution_vs_elo': 0.000202,
  'accuracy': 0.6647},
 {'period': 'validación 2018-2021',
  'cut': 'nivel',
  'group': 'A',
  'label': 'ATP 250/500 (A)',
  'n': 4682,
  'share': 0.5544,
  'brier_grand': 0.22425,
  'brier_elo': 0.22705,
  'gain_vs_elo': 0.002796,
  'brier_sr': 0.22426,
  'gain_vs_sr': 1e-05,
  'contribution_vs_elo': 0.00155,
  'accuracy': 0.6288},
 {'period': 'validación 2018-2021',
  'cut': 'nivel',
  'group': 'M',
  'label': 'Masters 1000 (M)',
  'n': 1725,
  'share': 0.2043,
  'brier_grand': 0.21729,
  'brier_elo': 0.21843,
  'gain_vs_elo': 0.001142,
  'brier_sr': 0.21737,
  'gain_vs_sr': 8e-05,
  'contribution_vs_elo': 0.000233,
  'accuracy': 0.6429},
 {'period': 'validación 2018-2021',
  'cut': 'nivel',
  'group': 'G',
  'label': 'Grand Slam (G)',
  'n': 1697,
  'share': 0.2009,
  'brier_grand': 0.1838,
  'brier_elo': 0.18493,
  'gain_vs_elo': 0.001128,
  'brier_sr': 0.18361,
  'gain_vs_sr': -0.000191,
  'contribution_vs_elo': 0.000227,
  'accuracy': 0.7266},
 {'period': 'validación 2018-2021',
  'cut': 'nivel',
  'group': 'D',
  'label': 'Davis Cup (D)',
  'n': 253,
  'share': 0.03,
  'brier_grand': 0.20237,
  'brier_elo': 0.20092,
  'gain_vs_elo': -0.001447,
  'brier_sr': 0.20288,
  'gain_vs_sr': 0.000504,
  'contribution_vs_elo': -4.3e-05,
  'accuracy': 0.6838},
 {'period': 'validación 2018-2021',
  'cut': 'nivel',
  'group': 'F',
  'label': 'Finales (F)',
  'n': 88,
  'share': 0.0104,
  'brier_grand': 0.22128,
  'brier_elo': 0.22319,
  'gain_vs_elo': 0.001906,
  'brier_sr': 0.22177,
  'gain_vs_sr': 0.000489,
  'contribution_vs_elo': 2e-05,
  'accuracy': 0.6591}],
}


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _collect_meta(rows):
    """Replay idéntico a grand_ensemble._collect + metadatos.

    Cada entrada: (p_elo, p_rank, p_sr, superficie, nivel,
    best_of), best_of añadido en ola 33, compatible.
    del ganador, predichos antes de actualizar. Misma
    muestra común: ambos con 10+ partidos previos y ambos
    rankings presentes.
    """
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = {"val": [], "test": []}
    missing_rank = {"val": 0, "test": 0}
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
        period = "val" if "20180101" <= r["tourney_date"] \
            < "20220101" else \
            "test" if r["tourney_date"] >= "20220101" else None
        if period and played[wn] >= 10 and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
            except (TypeError, ValueError):
                missing_rank[period] += 1
            else:
                try:
                    best_of = int(r.get("best_of") or 3)
                except (TypeError, ValueError):
                    best_of = 3
                data[period].append(
                    (p_elo, rank_prob(wr, lr, BETA_RANK), p_sr,
                     r["surface"], r["tourney_level"], best_of))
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
    return sum((grand_prob(e[0], e[1], e[2], weights) - 1.0) ** 2
               for e in entries) / len(entries)


def breakdown_rows(entries, period_label):
    """Filas por superficie y nivel; contribuciones suman total."""
    total_n = len(entries)
    out = []
    for cut, idx, labels in (("superficie", 3, SURFACE_LABELS),
                             ("nivel", 4, LEVEL_LABELS)):
        groups = collections.defaultdict(list)
        for e in entries:
            groups[e[idx]].append(e)
        for key in sorted(groups, key=lambda k: -len(groups[k])):
            g = groups[key]
            b_grand = _brier(g, GRAND_WEIGHTS)
            b_elo = _brier(g, ELO_WEIGHTS)
            b_sr = _brier(g, SR_WEIGHTS)
            out.append({
                "period": period_label,
                "cut": cut,
                "group": key,
                "label": labels.get(key, key or "sin dato"),
                "n": len(g),
                "share": round(len(g) / total_n, 4),
                "brier_grand": round(b_grand, 5),
                "brier_elo": round(b_elo, 5),
                "gain_vs_elo": round(b_elo - b_grand, 6),
                "brier_sr": round(b_sr, 5),
                "gain_vs_sr": round(b_sr - b_grand, 6),
                "contribution_vs_elo": round(
                    (b_elo - b_grand) * len(g) / total_n, 6),
                "accuracy": round(
                    sum(1 for e in g
                        if grand_prob(e[0], e[1], e[2],
                                      GRAND_WEIGHTS) > 0.5)
                    / len(g), 4),
            })
    return out


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect_meta(rows)
    out_rows = []
    totals = {}
    for period, label in (("test", "test 2022-2026"),
                          ("val", "validación 2018-2021")):
        entries = data[period]
        out_rows.extend(breakdown_rows(entries, label))
        totals[label] = {
            "n": len(entries),
            "brier_grand": round(_brier(entries, GRAND_WEIGHTS), 5),
            "gain_vs_elo": round(
                _brier(entries, ELO_WEIGHTS)
                - _brier(entries, GRAND_WEIGHTS), 6),
            "gain_vs_sr": round(
                _brier(entries, SR_WEIGHTS)
                - _brier(entries, GRAND_WEIGHTS), 6),
        }
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "missing_rank": missing_rank,
            "missing_serve_stats": missing_serve,
            "totals": totals,
            "rows": out_rows}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_rank": data["missing_rank"],
        "missing_serve_stats": data["missing_serve_stats"],
        "totals": data["totals"],
        "rows": data["rows"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Vista real por corte (defecto: test por superficie)."""
    if not 0 <= index < len(VIEWS):
        raise ValueError("vista fuera de la tabla")
    period, cut = VIEWS[index]
    rows = [r for r in REAL["rows"]
            if r["period"] == period and r["cut"] == cut]
    if not rows:
        raise ValueError("tabla real sin cargar")
    return {"index": index, "period": period, "cut": cut,
            "rows": rows, "all_rows": REAL["rows"],
            "weights": REAL["weights"],
            "best_gain_vs_elo": max(
                rows, key=lambda r: r["gain_vs_elo"]),
            "best_contribution": max(
                rows, key=lambda r: r["contribution_vs_elo"]),
            "worst_gain_vs_sr": min(
                rows, key=lambda r: r["gain_vs_sr"])}
