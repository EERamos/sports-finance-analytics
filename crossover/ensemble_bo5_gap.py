"""Ensamble Bo5: temperatura por brecha (ola 34), real.

La ola 33 eligió UNA temperatura para todo Bo5 (a=1,52 en
validación) y el test bajó el Brier 0,184139 -> 0,179632.
Pregunta siguiente: ¿una temperatura distinta por brecha
de Elo dentro de Bo5 (0-100/100-200/200+) afina más?
Misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, caché
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, misma rejilla declarada
a=0,80..1,60 paso 0,01 y criterio log-loss, elegida SOLO
en validación 2018-2021 por celda Bo5 y confirmada en
test 2022-2026 contra la a única de la ola 33.

Titular honesto: validación elige a=1,50 (0-100),
a=1,36 (100-200) y a=1,60 (200+, en el TOPE de la
rejilla declarada), pero en test el Brier agrupado Bo5
es 0,179955 con temperaturas por brecha contra 0,179632
con la a única 1,52: partir por brecha NO gana fuera de
muestra (log-loss 0,535493 contra 0,534534). La celda
100-200 es donde la a propia (1,36) más pierde contra
1,52 en test (Brier 0,175767 contra 0,174850); en
200+ la a=1,60 del tope tampoco vence a 1,52
(0,090598 contra 0,090365). Más parámetros por celda,
celdas más chicas (n test 933/585/524): la validación
persigue ruido que el test no confirma. Confusores de
la ola 33 intactos: Bo5 vive casi todo en Grand Slam,
sin intervalos por celda, a elegida por log-loss.
Regenerable:
python3 -m crossover --export-bo5-gap docs/data/ensemble_bo5_gap.json
"""
import json

from .elo_mov import set_margin
from .ensemble_breakdown import _collect_meta
from .ensemble_elo_gap import elo_gap
from .ensemble_format_gap import (BINS, _metrics, choose_a,
                                  recalibrate)
from .ensemble_weights_by_year import FROZEN
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

SINGLE_A = 1.52  # temperatura Bo5 única de la ola 33
PERIODS = (("test 2022-2026", "test"),
           ("validación 2018-2021", "val"))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-bo5-gap (ver docstring).
REAL = {'chosen_a': {'0–100': 1.5, '100–200': 1.36, '200+': 1.6},
 'cutoff': '2026-05-25',
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'rows': [{'bin': '0–100',
           'chosen_a': 1.5,
           'gap': {'brier': 0.232767,
                   'fav_win_rate': 0.5959,
                   'log_loss': 0.657682,
                   'mean_p_fav': 0.608,
                   'n': 933},
           'hi': 100.0,
           'lo': 0.0,
           'period': 'test 2022-2026',
           'raw': {'brier': 0.234534,
                   'fav_win_rate': 0.5959,
                   'log_loss': 0.661622,
                   'mean_p_fav': 0.5737,
                   'n': 933},
           'single': {'brier': 0.232765,
                      'fav_win_rate': 0.5959,
                      'log_loss': 0.657677,
                      'mean_p_fav': 0.6093,
                      'n': 933},
           'single_a': 1.52},
          {'bin': '100–200',
           'chosen_a': 1.36,
           'gap': {'brier': 0.175767,
                   'fav_win_rate': 0.7692,
                   'log_loss': 0.534949,
                   'mean_p_fav': 0.7356,
                   'n': 585},
           'hi': 200.0,
           'lo': 100.0,
           'period': 'test 2022-2026',
           'raw': {'brier': 0.182304,
                   'fav_win_rate': 0.7692,
                   'log_loss': 0.5514,
                   'mean_p_fav': 0.6814,
                   'n': 585},
           'single': {'brier': 0.17485,
                      'fav_win_rate': 0.7692,
                      'log_loss': 0.532506,
                      'mean_p_fav': 0.7573,
                      'n': 585},
           'single_a': 1.52},
          {'bin': '200+',
           'chosen_a': 1.6,
           'gap': {'brier': 0.090598,
                   'fav_win_rate': 0.8931,
                   'log_loss': 0.318539,
                   'mean_p_fav': 0.9091,
                   'n': 524},
           'hi': None,
           'lo': 200.0,
           'period': 'test 2022-2026',
           'raw': {'brier': 0.096458,
                   'fav_win_rate': 0.8931,
                   'log_loss': 0.34342,
                   'mean_p_fav': 0.8171,
                   'n': 524},
           'single': {'brier': 0.090365,
                      'fav_win_rate': 0.8931,
                      'log_loss': 0.317537,
                      'mean_p_fav': 0.9002,
                      'n': 524},
           'single_a': 1.52},
          {'bin': '0–100',
           'chosen_a': 1.5,
           'gap': {'brier': 0.233117,
                   'fav_win_rate': 0.6059,
                   'log_loss': 0.6584,
                   'mean_p_fav': 0.6092,
                   'n': 774},
           'hi': 100.0,
           'lo': 0.0,
           'period': 'validación 2018-2021',
           'raw': {'brier': 0.234772,
                   'fav_win_rate': 0.6059,
                   'log_loss': 0.662103,
                   'mean_p_fav': 0.5745,
                   'n': 774},
           'single': {'brier': 0.23312,
                      'fav_win_rate': 0.6059,
                      'log_loss': 0.658404,
                      'mean_p_fav': 0.6106,
                      'n': 774},
           'single_a': 1.52},
          {'bin': '100–200',
           'chosen_a': 1.36,
           'gap': {'brier': 0.188433,
                   'fav_win_rate': 0.7486,
                   'log_loss': 0.563759,
                   'mean_p_fav': 0.7385,
                   'n': 533},
           'hi': 200.0,
           'lo': 100.0,
           'period': 'validación 2018-2021',
           'raw': {'brier': 0.191847,
                   'fav_win_rate': 0.7486,
                   'log_loss': 0.571788,
                   'mean_p_fav': 0.6839,
                   'n': 533},
           'single': {'brier': 0.18874,
                      'fav_win_rate': 0.7486,
                      'log_loss': 0.565165,
                      'mean_p_fav': 0.7603,
                      'n': 533},
           'single_a': 1.52},
          {'bin': '200+',
           'chosen_a': 1.6,
           'gap': {'brier': 0.073327,
                   'fav_win_rate': 0.9157,
                   'log_loss': 0.261696,
                   'mean_p_fav': 0.9141,
                   'n': 427},
           'hi': None,
           'lo': 200.0,
           'period': 'validación 2018-2021',
           'raw': {'brier': 0.081611,
                   'fav_win_rate': 0.9157,
                   'log_loss': 0.303682,
                   'mean_p_fav': 0.8233,
                   'n': 427},
           'single': {'brier': 0.073357,
                      'fav_win_rate': 0.9157,
                      'log_loss': 0.262933,
                      'mean_p_fav': 0.9053,
                      'n': 427},
           'single_a': 1.52}],
 'single_a': 1.52,
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'summaries': [{'chosen_a': {'0–100': 1.5,
                             '100–200': 1.36,
                             '200+': 1.6},
                'gap': {'brier': 0.179955,
                        'fav_win_rate': 0.7218,
                        'log_loss': 0.535493,
                        'mean_p_fav': 0.7218,
                        'n': 2042},
                'period': 'test 2022-2026',
                'raw': {'brier': 0.184139,
                        'fav_win_rate': 0.7218,
                        'log_loss': 0.548391,
                        'mean_p_fav': 0.667,
                        'n': 2042},
                'single': {'brier': 0.179632,
                           'fav_win_rate': 0.7218,
                           'log_loss': 0.534534,
                           'mean_p_fav': 0.7264,
                           'n': 2042},
                'single_a': 1.52},
               {'chosen_a': {'0–100': 1.5,
                             '100–200': 1.36,
                             '200+': 1.6},
                'gap': {'brier': 0.180034,
                        'fav_win_rate': 0.7261,
                        'log_loss': 0.53162,
                        'mean_p_fav': 0.724,
                        'n': 1734},
                'period': 'validación 2018-2021',
                'raw': {'brier': 0.183862,
                        'fav_win_rate': 0.7261,
                        'log_loss': 0.54608,
                        'mean_p_fav': 0.6694,
                        'n': 1734},
                'single': {'brier': 0.180137,
                           'fav_win_rate': 0.7261,
                           'log_loss': 0.532359,
                           'mean_p_fav': 0.7292,
                           'n': 1734},
                'single_a': 1.52}],
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _bo5_probs(entries, lo, hi):
    sel = [e for e in entries
           if e[5] == 5 and lo <= elo_gap(e[0]) < hi]
    return sel, [grand_prob(e[0], e[1], e[2], FROZEN)
                 for e in sel]


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_meta(rows)
    chosen = {}
    for lo, hi, label in BINS:
        _sel, ps = _bo5_probs(data["val"], lo, hi)
        chosen[label] = choose_a(ps)
    out_rows, summaries = [], []
    for period, key in PERIODS:
        pooled = {"raw": [], "gap": [], "single": []}
        for lo, hi, label in BINS:
            _sel, ps = _bo5_probs(data[key], lo, hi)
            a = chosen[label]
            gap_ps = [recalibrate(p, a) for p in ps]
            single_ps = [recalibrate(p, SINGLE_A) for p in ps]
            pooled["raw"] += ps
            pooled["gap"] += gap_ps
            pooled["single"] += single_ps
            out_rows.append({
                "period": period, "bin": label, "lo": lo,
                "hi": None if hi == float("inf") else hi,
                "chosen_a": a, "single_a": SINGLE_A,
                "raw": _metrics(ps), "gap": _metrics(gap_ps),
                "single": _metrics(single_ps)})
        summaries.append({
            "period": period, "chosen_a": dict(chosen),
            "single_a": SINGLE_A,
            "raw": _metrics(pooled["raw"]),
            "gap": _metrics(pooled["gap"]),
            "single": _metrics(pooled["single"])})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "chosen_a": chosen, "single_a": SINGLE_A,
            "rows": out_rows, "summaries": summaries}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, vía "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(caché repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "chosen_a": data["chosen_a"],
        "single_a": data["single_a"],
        "summaries": data["summaries"], "rows": data["rows"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=2):
    """Celda Bo5 del test por brecha (0-2; 2=200+)."""
    rows = [r for r in REAL.get("rows", [])
            if r["period"] == "test 2022-2026"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("celda fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "all_rows": REAL["rows"],
            "summaries": REAL["summaries"],
            "chosen_a": REAL["chosen_a"],
            "single_a": REAL["single_a"]}
