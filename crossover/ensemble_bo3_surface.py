"""Ensamble Bo3: temperatura por superficie (ola 35), real.

La ola 33 eligió UNA temperatura para Bo3 (a=1,03 en
validación) y el test apenas se movió (Brier 0,220411
-> 0,220410, n=9.245); la 34 partió Bo5 por brecha y
perdió. Pregunta simétrica: ¿una temperatura distinta
por superficie dentro de Bo3 (dura/arcilla/hierba)
afina más? Misma muestra común ATP (Sackmann
CC BY-NC-SA 4.0, caché hermana, corte 2026-05-25,
31.860 partidos), pesos congelados 0,50/0,05/0,45,
misma rejilla declarada a=0,80..1,60 paso 0,01 y
criterio log-loss, elegida SOLO en validación
2018-2021 por superficie Bo3 y confirmada en test
2022-2026 contra la a única Bo3=1,03 de la ola 33.

Titular honesto: validación elige a=1,05 dura,
a=0,95 arcilla y a=1,17 hierba, la hierba Bo3 pide
más filo, la arcilla menos, pero en test el Brier
agrupado Bo3 es 0,220410 por superficie contra
0,220410 con la a única 1,03 (log-loss 0,630136
contra 0,630088): partir por superficie tampoco gana
fuera de muestra. La hierba sí mejora su celda en
test (Brier 0,222712 contra 0,222848, n=669), pero
dura (n=5.602) y arcilla (n=2.974) empeoran lo justo
para borrarlo. Tres parámetros más para un empate:
la a única Bo3 ya estaba bien. Confusores: superficie
se correlaciona con nivel/calendario, hierba Bo3 es
corta y estacional, sin intervalos por celda, a
elegida por log-loss. Regenerable:
python3 -m crossover --export-bo3-surface docs/data/ensemble_bo3_surface.json
"""
import json

from .elo_mov import set_margin
from .ensemble_breakdown import _collect_meta
from .ensemble_format_gap import _metrics, choose_a, recalibrate
from .ensemble_weights_by_year import FROZEN
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

SINGLE_A = 1.03  # temperatura Bo3 única de la ola 33
SURFACES = (("Hard", "Dura"), ("Clay", "Arcilla"),
            ("Grass", "Hierba"))
PERIODS = (("test 2022-2026", "test"),
           ("validación 2018-2021", "val"))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-bo3-surface (ver docstring).
REAL = {'chosen_a': {'Clay': 0.95, 'Grass': 1.17, 'Hard': 1.05},
 'cutoff': '2026-05-25',
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'rows': [{'chosen_a': 1.05,
           'label': 'Dura',
           'period': 'test 2022-2026',
           'raw': {'brier': 0.218473,
                   'fav_win_rate': 0.643,
                   'log_loss': 0.625985,
                   'mean_p_fav': 0.6432,
                   'n': 5602},
           'single': {'brier': 0.21847,
                      'fav_win_rate': 0.643,
                      'log_loss': 0.625973,
                      'mean_p_fav': 0.6468,
                      'n': 5602},
           'single_a': 1.03,
           'surface': 'Hard',
           'surface_m': {'brier': 0.218487,
                         'fav_win_rate': 0.643,
                         'log_loss': 0.626018,
                         'mean_p_fav': 0.6492,
                         'n': 5602}},
          {'chosen_a': 0.95,
           'label': 'Arcilla',
           'period': 'test 2022-2026',
           'raw': {'brier': 0.223489,
                   'fav_win_rate': 0.6244,
                   'log_loss': 0.636487,
                   'mean_p_fav': 0.632,
                   'n': 2974},
           'single': {'brier': 0.223517,
                      'fav_win_rate': 0.6244,
                      'log_loss': 0.636508,
                      'mean_p_fav': 0.6354,
                      'n': 2974},
           'single_a': 1.03,
           'surface': 'Clay',
           'surface_m': {'brier': 0.223514,
                         'fav_win_rate': 0.6244,
                         'log_loss': 0.636639,
                         'mean_p_fav': 0.6263,
                         'n': 2974}},
          {'chosen_a': 1.17,
           'label': 'Hierba',
           'period': 'test 2022-2026',
           'raw': {'brier': 0.222955,
                   'fav_win_rate': 0.6398,
                   'log_loss': 0.636264,
                   'mean_p_fav': 0.6223,
                   'n': 669},
           'single': {'brier': 0.222848,
                      'fav_win_rate': 0.6398,
                      'log_loss': 0.636003,
                      'mean_p_fav': 0.6255,
                      'n': 669},
           'single_a': 1.03,
           'surface': 'Grass',
           'surface_m': {'brier': 0.222712,
                         'fav_win_rate': 0.6398,
                         'log_loss': 0.63572,
                         'mean_p_fav': 0.6401,
                         'n': 669}},
          {'chosen_a': 1.05,
           'label': 'Dura',
           'period': 'validación 2018-2021',
           'raw': {'brier': 0.218445,
                   'fav_win_rate': 0.6447,
                   'log_loss': 0.626009,
                   'mean_p_fav': 0.638,
                   'n': 4230},
           'single': {'brier': 0.218396,
                      'fav_win_rate': 0.6447,
                      'log_loss': 0.62589,
                      'mean_p_fav': 0.6415,
                      'n': 4230},
           'single_a': 1.03,
           'surface': 'Hard',
           'surface_m': {'brier': 0.218381,
                         'fav_win_rate': 0.6447,
                         'log_loss': 0.625859,
                         'mean_p_fav': 0.6438,
                         'n': 4230}},
          {'chosen_a': 0.95,
           'label': 'Arcilla',
           'period': 'validación 2018-2021',
           'raw': {'brier': 0.228694,
                   'fav_win_rate': 0.6126,
                   'log_loss': 0.647074,
                   'mean_p_fav': 0.6223,
                   'n': 1980},
           'single': {'brier': 0.228794,
                      'fav_win_rate': 0.6126,
                      'log_loss': 0.647234,
                      'mean_p_fav': 0.6255,
                      'n': 1980},
           'single_a': 1.03,
           'surface': 'Clay',
           'surface_m': {'brier': 0.228592,
                         'fav_win_rate': 0.6126,
                         'log_loss': 0.646976,
                         'mean_p_fav': 0.617,
                         'n': 1980}},
          {'chosen_a': 1.17,
           'label': 'Hierba',
           'period': 'validación 2018-2021',
           'raw': {'brier': 0.222964,
                   'fav_win_rate': 0.6347,
                   'log_loss': 0.636026,
                   'mean_p_fav': 0.6163,
                   'n': 501},
           'single': {'brier': 0.222829,
                      'fav_win_rate': 0.6347,
                      'log_loss': 0.635682,
                      'mean_p_fav': 0.6194,
                      'n': 501},
           'single_a': 1.03,
           'surface': 'Grass',
           'surface_m': {'brier': 0.222543,
                         'fav_win_rate': 0.6347,
                         'log_loss': 0.63496,
                         'mean_p_fav': 0.6333,
                         'n': 501}}],
 'single_a': 1.03,
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'summaries': [{'chosen_a': {'Clay': 0.95, 'Grass': 1.17, 'Hard': 1.05},
                'period': 'test 2022-2026',
                'raw': {'brier': 0.220411,
                        'fav_win_rate': 0.6368,
                        'log_loss': 0.630107,
                        'mean_p_fav': 0.6381,
                        'n': 9245},
                'single': {'brier': 0.22041,
                           'fav_win_rate': 0.6368,
                           'log_loss': 0.630088,
                           'mean_p_fav': 0.6416,
                           'n': 9245},
                'single_a': 1.03,
                'surface_m': {'brier': 0.22041,
                              'fav_win_rate': 0.6368,
                              'log_loss': 0.630136,
                              'mean_p_fav': 0.6412,
                              'n': 9245}},
               {'chosen_a': {'Clay': 0.95, 'Grass': 1.17, 'Hard': 1.05},
                'period': 'validación 2018-2021',
                'raw': {'brier': 0.221807,
                        'fav_win_rate': 0.6345,
                        'log_loss': 0.632972,
                        'mean_p_fav': 0.6318,
                        'n': 6711},
                'single': {'brier': 0.221795,
                           'fav_win_rate': 0.6345,
                           'log_loss': 0.632918,
                           'mean_p_fav': 0.6351,
                           'n': 6711},
                'single_a': 1.03,
                'surface_m': {'brier': 0.221705,
                              'fav_win_rate': 0.6345,
                              'log_loss': 0.632769,
                              'mean_p_fav': 0.6351,
                              'n': 6711}}],
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _bo3_probs(entries, surface):
    sel = [e for e in entries
           if e[5] == 3 and e[3] == surface]
    return [grand_prob(e[0], e[1], e[2], FROZEN) for e in sel]


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_meta(rows)
    chosen = {}
    for code, _label in SURFACES:
        chosen[code] = choose_a(_bo3_probs(data["val"], code))
    out_rows, summaries = [], []
    for period, key in PERIODS:
        pooled = {"raw": [], "surface": [], "single": []}
        for code, label in SURFACES:
            ps = _bo3_probs(data[key], code)
            a = chosen[code]
            surf_ps = [recalibrate(p, a) for p in ps]
            single_ps = [recalibrate(p, SINGLE_A) for p in ps]
            pooled["raw"] += ps
            pooled["surface"] += surf_ps
            pooled["single"] += single_ps
            out_rows.append({
                "period": period, "surface": code, "label": label,
                "chosen_a": a, "single_a": SINGLE_A,
                "raw": _metrics(ps), "surface_m": _metrics(surf_ps),
                "single": _metrics(single_ps)})
        summaries.append({
            "period": period, "chosen_a": dict(chosen),
            "single_a": SINGLE_A,
            "raw": _metrics(pooled["raw"]),
            "surface_m": _metrics(pooled["surface"]),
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
    """Celda Bo3 del test por superficie (0-2; 2=hierba)."""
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
