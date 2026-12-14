"""Ensamble Bo5 contra Bo3: recalibracion por formato (ola 33), real.

La ola 26 recalibró el gran ensamble (pesos congelados
0,50/0,05/0,45) con UNA temperatura global a=1,15 elegida
en validación; las olas 30-32 mostraron que la timidez con
el favorito vive en brecha grande y en Grand Slam. Aquí se
separa por formato real de la fuente (best_of 5 contra 3,
columna de Sackmann) en la misma muestra común ATP
(Sackmann CC BY-NC-SA 4.0, caché hermana, corte
2026-05-25, 31.860 partidos): temperatura por formato
elegida SOLO en validación 2018-2021 (misma rejilla
declarada a=0,80..1,60 paso 0,01, criterio log-loss de la
ola 26), congelada y confirmada en test 2022-2026, más el
corte formato x brecha (0-100/100-200/200+).

Titular: validación elige a=1,52 para Bo5 y a=1,03 para
Bo3, el 1,15 global era un compromiso entre dos formatos.
En test Bo5 (n=2.042) el Brier baja 0,184139 -> 0,179632
y el log-loss 0,548391 -> 0,534534; en Bo3 (n=9.245)
apenas se mueve (0,220411 -> 0,220410). El favorito Bo5
gana 72,2 % y el ensamble predecía 66,7 %; recalibrado
predice 72,6 %. Por brecha, Bo5 200+ pierde -0,002623
contra el Elo solo en test (n=524) mientras Bo3 gana en
sus tres tramos. Confusores declarados: Bo5 vive casi
todo en Grand Slam (1.998 de 2.042 en test) y el formato
se correlaciona con nivel/superficie; sin intervalos por
celda; a se eligió por log-loss, no por Brier.
Regenerable:
python3 -m crossover --export-format-gap docs/data/ensemble_format_gap.json
"""
import json
import math

from .elo_mov import set_margin
from .ensemble_breakdown import _collect_meta
from .ensemble_elo_gap import elo_gap
from .ensemble_weights_by_year import FROZEN
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

FORMATS = ((3, "Bo3"), (5, "Bo5"))
BINS = ((0.0, 100.0, "0–100"), (100.0, 200.0, "100–200"),
        (200.0, float("inf"), "200+"))
PERIODS = (("test 2022-2026", "test"),
           ("validación 2018-2021", "val"))
A_GRID = tuple(round(0.80 + 0.01 * i, 2) for i in range(81))
GLOBAL_A = 1.15

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-format-gap (ver docstring).
REAL = {'chosen_a': {'3': 1.03, '5': 1.52},
 'cutoff': '2026-05-25',
 'global_a': 1.15,
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'rows': [{'bin': '0–100',
           'brier_elo': 0.24624,
           'brier_ens': 0.24348,
           'fav_win_rate': 0.5629,
           'format': 3,
           'gain_brier': 0.002761,
           'hi': 100.0,
           'label': 'Bo3',
           'lo': 0.0,
           'mean_gap': 47.1,
           'mean_p_fav': 0.57,
           'n': 5010,
           'period': 'test 2022-2026',
           'share': 0.4439},
          {'bin': '100–200',
           'brier_elo': 0.2175,
           'brier_ens': 0.21638,
           'fav_win_rate': 0.6764,
           'format': 3,
           'gain_brier': 0.001123,
           'hi': 200.0,
           'label': 'Bo3',
           'lo': 100.0,
           'mean_gap': 143.2,
           'mean_p_fav': 0.6739,
           'n': 2645,
           'period': 'test 2022-2026',
           'share': 0.2343},
          {'bin': '200+',
           'brier_elo': 0.15556,
           'brier_ens': 0.15442,
           'fav_win_rate': 0.8038,
           'format': 3,
           'gain_brier': 0.001141,
           'hi': None,
           'label': 'Bo3',
           'lo': 200.0,
           'mean_gap': 284.4,
           'mean_p_fav': 0.7933,
           'n': 1590,
           'period': 'test 2022-2026',
           'share': 0.1409},
          {'bin': '0–100',
           'brier_elo': 0.23676,
           'brier_ens': 0.23453,
           'fav_win_rate': 0.5959,
           'format': 5,
           'gain_brier': 0.002228,
           'hi': 100.0,
           'label': 'Bo5',
           'lo': 0.0,
           'mean_gap': 47.9,
           'mean_p_fav': 0.5737,
           'n': 933,
           'period': 'test 2022-2026',
           'share': 0.0827},
          {'bin': '100–200',
           'brier_elo': 0.18215,
           'brier_ens': 0.1823,
           'fav_win_rate': 0.7692,
           'format': 5,
           'gain_brier': -0.000157,
           'hi': 200.0,
           'label': 'Bo5',
           'lo': 100.0,
           'mean_gap': 146.4,
           'mean_p_fav': 0.6814,
           'n': 585,
           'period': 'test 2022-2026',
           'share': 0.0518},
          {'bin': '200+',
           'brier_elo': 0.09384,
           'brier_ens': 0.09646,
           'fav_win_rate': 0.8931,
           'format': 5,
           'gain_brier': -0.002623,
           'hi': None,
           'label': 'Bo5',
           'lo': 200.0,
           'mean_gap': 308.6,
           'mean_p_fav': 0.8171,
           'n': 524,
           'period': 'test 2022-2026',
           'share': 0.0464},
          {'bin': '0–100',
           'brier_elo': 0.24551,
           'brier_ens': 0.24227,
           'fav_win_rate': 0.5707,
           'format': 3,
           'gain_brier': 0.003238,
           'hi': 100.0,
           'label': 'Bo3',
           'lo': 0.0,
           'mean_gap': 45.5,
           'mean_p_fav': 0.5687,
           'n': 3913,
           'period': 'validación 2018-2021',
           'share': 0.4634},
          {'bin': '100–200',
           'brier_elo': 0.21797,
           'brier_ens': 0.2173,
           'fav_win_rate': 0.6762,
           'format': 3,
           'gain_brier': 0.000671,
           'hi': 200.0,
           'label': 'Bo3',
           'lo': 100.0,
           'mean_gap': 142.6,
           'mean_p_fav': 0.6773,
           'n': 1810,
           'period': 'validación 2018-2021',
           'share': 0.2143},
          {'bin': '200+',
           'brier_elo': 0.15054,
           'brier_ens': 0.149,
           'fav_win_rate': 0.8107,
           'format': 3,
           'gain_brier': 0.001532,
           'hi': None,
           'label': 'Bo3',
           'lo': 200.0,
           'mean_gap': 280.0,
           'mean_p_fav': 0.7981,
           'n': 988,
           'period': 'validación 2018-2021',
           'share': 0.117},
          {'bin': '0–100',
           'brier_elo': 0.2383,
           'brier_ens': 0.23477,
           'fav_win_rate': 0.6059,
           'format': 5,
           'gain_brier': 0.003533,
           'hi': 100.0,
           'label': 'Bo5',
           'lo': 0.0,
           'mean_gap': 46.5,
           'mean_p_fav': 0.5745,
           'n': 774,
           'period': 'validación 2018-2021',
           'share': 0.0917},
          {'bin': '100–200',
           'brier_elo': 0.19068,
           'brier_ens': 0.19185,
           'fav_win_rate': 0.7486,
           'format': 5,
           'gain_brier': -0.001165,
           'hi': 200.0,
           'label': 'Bo5',
           'lo': 100.0,
           'mean_gap': 145.0,
           'mean_p_fav': 0.6839,
           'n': 533,
           'period': 'validación 2018-2021',
           'share': 0.0631},
          {'bin': '200+',
           'brier_elo': 0.07989,
           'brier_ens': 0.08161,
           'fav_win_rate': 0.9157,
           'format': 5,
           'gain_brier': -0.001725,
           'hi': None,
           'label': 'Bo5',
           'lo': 200.0,
           'mean_gap': 304.6,
           'mean_p_fav': 0.8233,
           'n': 427,
           'period': 'validación 2018-2021',
           'share': 0.0506}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'summaries': [{'after': {'brier': 0.22041,
                          'fav_win_rate': 0.6368,
                          'log_loss': 0.630088,
                          'mean_p_fav': 0.6416,
                          'n': 9245},
                'before': {'brier': 0.220411,
                           'fav_win_rate': 0.6368,
                           'log_loss': 0.630107,
                           'mean_p_fav': 0.6381,
                           'n': 9245},
                'brier_elo': 0.222425,
                'chosen_a': 1.03,
                'format': 3,
                'global_a': {'brier': 0.220714,
                             'fav_win_rate': 0.6368,
                             'log_loss': 0.63088,
                             'mean_p_fav': 0.6551,
                             'n': 9245},
                'label': 'Bo3',
                'period': 'test 2022-2026'},
               {'after': {'brier': 0.179632,
                          'fav_win_rate': 0.7218,
                          'log_loss': 0.534534,
                          'mean_p_fav': 0.7264,
                          'n': 2042},
                'before': {'brier': 0.184139,
                           'fav_win_rate': 0.7218,
                           'log_loss': 0.548391,
                           'mean_p_fav': 0.667,
                           'n': 2042},
                'brier_elo': 0.184439,
                'chosen_a': 1.52,
                'format': 5,
                'global_a': {'brier': 0.181736,
                             'fav_win_rate': 0.7218,
                             'log_loss': 0.54128,
                             'mean_p_fav': 0.686,
                             'n': 2042},
                'label': 'Bo5',
                'period': 'test 2022-2026'},
               {'after': {'brier': 0.221795,
                          'fav_win_rate': 0.6345,
                          'log_loss': 0.632918,
                          'mean_p_fav': 0.6351,
                          'n': 6711},
                'before': {'brier': 0.221807,
                           'fav_win_rate': 0.6345,
                           'log_loss': 0.632972,
                           'mean_p_fav': 0.6318,
                           'n': 6711},
                'brier_elo': 0.224101,
                'chosen_a': 1.03,
                'format': 3,
                'global_a': {'brier': 0.222038,
                             'fav_win_rate': 0.6345,
                             'log_loss': 0.633516,
                             'mean_p_fav': 0.6481,
                             'n': 6711},
                'label': 'Bo3',
                'period': 'validación 2018-2021'},
               {'after': {'brier': 0.180137,
                          'fav_win_rate': 0.7261,
                          'log_loss': 0.532359,
                          'mean_p_fav': 0.7292,
                          'n': 1734},
                'before': {'brier': 0.183862,
                           'fav_win_rate': 0.7261,
                           'log_loss': 0.54608,
                           'mean_p_fav': 0.6694,
                           'n': 1734},
                'brier_elo': 0.184656,
                'chosen_a': 1.52,
                'format': 5,
                'global_a': {'brier': 0.181682,
                             'fav_win_rate': 0.7261,
                             'log_loss': 0.538965,
                             'mean_p_fav': 0.6886,
                             'n': 1734},
                'label': 'Bo5',
                'period': 'validación 2018-2021'}],
 'totals': {'test 2022-2026': 11287, 'validación 2018-2021': 8445},
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def recalibrate(p, a):
    """p' = sigmoid(a * logit(p)); simétrico, sin intercepto."""
    if not 0.0 < p < 1.0 or a <= 0:
        raise ValueError("p en (0,1) y a > 0")
    return 1.0 / (1.0 + math.exp(-a * math.log(p / (1.0 - p))))


def _metrics(ps):
    n = len(ps)
    return {"n": n,
            "brier": round(sum((p - 1.0) ** 2 for p in ps) / n, 6),
            "log_loss": round(
                sum(-math.log(p) for p in ps) / n, 6),
            "fav_win_rate": round(
                sum(1 for p in ps if p >= 0.5) / n, 4),
            "mean_p_fav": round(
                sum(max(p, 1.0 - p) for p in ps) / n, 4)}


def choose_a(ps):
    """a de la rejilla declarada que minimiza log-loss."""
    return min(A_GRID, key=lambda a: _metrics(
        [recalibrate(p, a) for p in ps])["log_loss"])


def _probs(entries, fmt):
    sel = [e for e in entries if e[5] == fmt]
    return sel, [grand_prob(e[0], e[1], e[2], FROZEN)
                 for e in sel]


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_meta(rows)
    chosen = {}
    for fmt, _label in FORMATS:
        _sel, ps = _probs(data["val"], fmt)
        chosen[fmt] = choose_a(ps)
    summaries, out_rows, totals = [], [], {}
    for period, key in PERIODS:
        totals[period] = len(data[key])
        for fmt, label in FORMATS:
            sel, ps = _probs(data[key], fmt)
            a = chosen[fmt]
            summaries.append({
                "period": period, "format": fmt, "label": label,
                "chosen_a": a, "before": _metrics(ps),
                "after": _metrics([recalibrate(p, a) for p in ps]),
                "global_a": _metrics(
                    [recalibrate(p, GLOBAL_A) for p in ps]),
                "brier_elo": _metrics([e[0] for e in sel])["brier"]})
            for lo, hi, bin_label in BINS:
                cell = [e for e in sel
                        if lo <= elo_gap(e[0]) < hi]
                cps = [grand_prob(e[0], e[1], e[2], FROZEN)
                       for e in cell]
                m = _metrics(cps)
                out_rows.append({
                    "period": period, "format": fmt,
                    "label": label, "bin": bin_label, "lo": lo,
                    "hi": None if hi == float("inf") else hi,
                    "n": len(cell),
                    "share": round(len(cell) / len(data[key]), 4),
                    "mean_gap": round(
                        sum(elo_gap(e[0]) for e in cell)
                        / len(cell), 1),
                    "fav_win_rate": m["fav_win_rate"],
                    "mean_p_fav": m["mean_p_fav"],
                    "brier_ens": round(m["brier"], 5),
                    "brier_elo": round(_metrics(
                        [e[0] for e in cell])["brier"], 5),
                    "gain_brier": round(
                        _metrics([e[0] for e in cell])["brier"]
                        - m["brier"], 6)})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "chosen_a": {str(k): v for k, v in chosen.items()},
            "summaries": summaries, "rows": out_rows,
            "totals": totals}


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
        "chosen_a": data["chosen_a"], "global_a": GLOBAL_A,
        "totals": data["totals"],
        "summaries": data["summaries"], "rows": data["rows"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=5):
    """Celda real del test formato x brecha (0-5; 5=Bo5 200+)."""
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
            "totals": REAL["totals"]}
