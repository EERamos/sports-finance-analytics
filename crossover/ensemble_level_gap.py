"""Ensamble por nivel de torneo x brecha Elo (ola 31), real.

La ola 24 repartió por nivel y la ola 30 por brecha; aquí se
cruzan ambos ejes (sin re-elegir pesos 0,50/0,05/0,45 ni
tramos tras verlos: niveles G/M/A/Otros D+F+O, brechas
0-100/100-200/200+) en la misma muestra común ATP
(Sackmann CC BY-NC-SA 4.0, caché hermana, corte 2026-05-25,
31.860 partidos), test 2022-2026 (n=11.287) y validación
2018-2021 (n=8.445).

Titular: la timidez del ensamble en brecha grande (ola 30)
vive en Grand Slam: en G 200+ la ganancia contra el Elo solo
es -0,002443 de Brier en test (n=524) y -0,001617 en
validación (n=416), mientras en Masters 200+ es +0,002939
(n=648) y +0,002387: el mismo tramo, signo opuesto según el
nivel. En brecha 0-100 el ensamble gana en los tres niveles
grandes en ambos periodos. Confusor declarado: el formato
Bo5 vive en Grand Slam y el Elo no lo sabe; celdas Otros
chicas, sin intervalos por celda. Regenerable:
python3 -m crossover --export-level-gap docs/data/ensemble_level_gap.json
"""
import json

from .elo_mov import set_margin
from .ensemble_breakdown import _collect_meta
from .ensemble_elo_gap import elo_gap
from .ensemble_weights_by_year import FROZEN
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

LEVELS = (("G", "Grand Slam (G)"), ("M", "Masters 1000 (M)"),
          ("A", "ATP 250/500 (A)"), ("X", "Otros (D/F/O)"))
BINS = ((0.0, 100.0, "0–100"), (100.0, 200.0, "100–200"),
        (200.0, float("inf"), "200+"))
PERIODS = (("test 2022-2026", "test"),
           ("validación 2018-2021", "val"))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-level-gap (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'rows': [{'bin': '0–100',
           'brier_elo': 0.23646,
           'brier_ens': 0.23412,
           'fav_win_rate': 0.5954,
           'gain_brier': 0.002338,
           'hi': 100.0,
           'label': 'Grand Slam (G)',
           'level': 'G',
           'lo': 0.0,
           'mean_gap': 48.1,
           'mean_p_fav': 0.5737,
           'n': 907,
           'period': 'test 2022-2026',
           'share': 0.0804},
          {'bin': '100–200',
           'brier_elo': 0.18195,
           'brier_ens': 0.18213,
           'fav_win_rate': 0.7706,
           'gain_brier': -0.000178,
           'hi': 200.0,
           'label': 'Grand Slam (G)',
           'level': 'G',
           'lo': 100.0,
           'mean_gap': 146.3,
           'mean_p_fav': 0.6807,
           'n': 571,
           'period': 'test 2022-2026',
           'share': 0.0506},
          {'bin': '200+',
           'brier_elo': 0.095,
           'brier_ens': 0.09744,
           'fav_win_rate': 0.8912,
           'gain_brier': -0.002443,
           'hi': None,
           'label': 'Grand Slam (G)',
           'level': 'G',
           'lo': 200.0,
           'mean_gap': 308.6,
           'mean_p_fav': 0.8169,
           'n': 524,
           'period': 'test 2022-2026',
           'share': 0.0464},
          {'bin': '0–100',
           'brier_elo': 0.24639,
           'brier_ens': 0.24421,
           'fav_win_rate': 0.569,
           'gain_brier': 0.002182,
           'hi': 100.0,
           'label': 'Masters 1000 (M)',
           'level': 'M',
           'lo': 0.0,
           'mean_gap': 47.1,
           'mean_p_fav': 0.5703,
           'n': 1385,
           'period': 'test 2022-2026',
           'share': 0.1227},
          {'bin': '100–200',
           'brier_elo': 0.22187,
           'brier_ens': 0.22061,
           'fav_win_rate': 0.667,
           'gain_brier': 0.001254,
           'hi': 200.0,
           'label': 'Masters 1000 (M)',
           'level': 'M',
           'lo': 100.0,
           'mean_gap': 144.4,
           'mean_p_fav': 0.6719,
           'n': 892,
           'period': 'test 2022-2026',
           'share': 0.079},
          {'bin': '200+',
           'brier_elo': 0.16636,
           'brier_ens': 0.16342,
           'fav_win_rate': 0.7855,
           'gain_brier': 0.002939,
           'hi': None,
           'label': 'Masters 1000 (M)',
           'level': 'M',
           'lo': 200.0,
           'mean_gap': 293.2,
           'mean_p_fav': 0.7959,
           'n': 648,
           'period': 'test 2022-2026',
           'share': 0.0574},
          {'bin': '0–100',
           'brier_elo': 0.24652,
           'brier_ens': 0.24359,
           'fav_win_rate': 0.5589,
           'gain_brier': 0.002927,
           'hi': 100.0,
           'label': 'ATP 250/500 (A)',
           'level': 'A',
           'lo': 0.0,
           'mean_gap': 47.3,
           'mean_p_fav': 0.5698,
           'n': 3369,
           'period': 'test 2022-2026',
           'share': 0.2985},
          {'bin': '100–200',
           'brier_elo': 0.21324,
           'brier_ens': 0.21254,
           'fav_win_rate': 0.6859,
           'gain_brier': 0.000701,
           'hi': 200.0,
           'label': 'ATP 250/500 (A)',
           'level': 'A',
           'lo': 100.0,
           'mean_gap': 142.9,
           'mean_p_fav': 0.6748,
           'n': 1627,
           'period': 'test 2022-2026',
           'share': 0.1441},
          {'bin': '200+',
           'brier_elo': 0.15245,
           'brier_ens': 0.15245,
           'fav_win_rate': 0.8097,
           'gain_brier': -3e-06,
           'hi': None,
           'label': 'ATP 250/500 (A)',
           'level': 'A',
           'lo': 200.0,
           'mean_gap': 277.5,
           'mean_p_fav': 0.7906,
           'n': 846,
           'period': 'test 2022-2026',
           'share': 0.075},
          {'bin': '0–100',
           'brier_elo': 0.24237,
           'brier_ens': 0.23915,
           'fav_win_rate': 0.5851,
           'gain_brier': 0.003217,
           'hi': 100.0,
           'label': 'Otros (D/F/O)',
           'level': 'X',
           'lo': 0.0,
           'mean_gap': 44.2,
           'mean_p_fav': 0.5715,
           'n': 282,
           'period': 'test 2022-2026',
           'share': 0.025},
          {'bin': '100–200',
           'brier_elo': 0.23647,
           'brier_ens': 0.23132,
           'fav_win_rate': 0.6286,
           'gain_brier': 0.005155,
           'hi': 200.0,
           'label': 'Otros (D/F/O)',
           'level': 'X',
           'lo': 100.0,
           'mean_gap': 140.0,
           'mean_p_fav': 0.6808,
           'n': 140,
           'period': 'test 2022-2026',
           'share': 0.0124},
          {'bin': '200+',
           'brier_elo': 0.10374,
           'brier_ens': 0.10564,
           'fav_win_rate': 0.8854,
           'gain_brier': -0.001892,
           'hi': None,
           'label': 'Otros (D/F/O)',
           'level': 'X',
           'lo': 200.0,
           'mean_gap': 285.7,
           'mean_p_fav': 0.7996,
           'n': 96,
           'period': 'test 2022-2026',
           'share': 0.0085},
          {'bin': '0–100',
           'brier_elo': 0.23826,
           'brier_ens': 0.23455,
           'fav_win_rate': 0.6087,
           'gain_brier': 0.003714,
           'hi': 100.0,
           'label': 'Grand Slam (G)',
           'level': 'G',
           'lo': 0.0,
           'mean_gap': 46.6,
           'mean_p_fav': 0.5747,
           'n': 759,
           'period': 'validación 2018-2021',
           'share': 0.0899},
          {'bin': '100–200',
           'brier_elo': 0.19124,
           'brier_ens': 0.19169,
           'fav_win_rate': 0.7471,
           'gain_brier': -0.000444,
           'hi': 200.0,
           'label': 'Grand Slam (G)',
           'level': 'G',
           'lo': 100.0,
           'mean_gap': 145.1,
           'mean_p_fav': 0.6842,
           'n': 522,
           'period': 'validación 2018-2021',
           'share': 0.0618},
          {'bin': '200+',
           'brier_elo': 0.07969,
           'brier_ens': 0.08131,
           'fav_win_rate': 0.9159,
           'gain_brier': -0.001617,
           'hi': None,
           'label': 'Grand Slam (G)',
           'level': 'G',
           'lo': 200.0,
           'mean_gap': 305.5,
           'mean_p_fav': 0.8238,
           'n': 416,
           'period': 'validación 2018-2021',
           'share': 0.0493},
          {'bin': '0–100',
           'brier_elo': 0.24807,
           'brier_ens': 0.24653,
           'fav_win_rate': 0.5522,
           'gain_brier': 0.001544,
           'hi': 100.0,
           'label': 'Masters 1000 (M)',
           'level': 'M',
           'lo': 0.0,
           'mean_gap': 48.4,
           'mean_p_fav': 0.5725,
           'n': 833,
           'period': 'validación 2018-2021',
           'share': 0.0986},
          {'bin': '100–200',
           'brier_elo': 0.21683,
           'brier_ens': 0.21725,
           'fav_win_rate': 0.6744,
           'gain_brier': -0.000413,
           'hi': 200.0,
           'label': 'Masters 1000 (M)',
           'level': 'M',
           'lo': 100.0,
           'mean_gap': 143.6,
           'mean_p_fav': 0.6767,
           'n': 516,
           'period': 'validación 2018-2021',
           'share': 0.0611},
          {'bin': '200+',
           'brier_elo': 0.15496,
           'brier_ens': 0.15257,
           'fav_win_rate': 0.8005,
           'gain_brier': 0.002387,
           'hi': None,
           'label': 'Masters 1000 (M)',
           'level': 'M',
           'lo': 200.0,
           'mean_gap': 287.9,
           'mean_p_fav': 0.8012,
           'n': 376,
           'period': 'validación 2018-2021',
           'share': 0.0445},
          {'bin': '0–100',
           'brier_elo': 0.24475,
           'brier_ens': 0.24095,
           'fav_win_rate': 0.5743,
           'gain_brier': 0.003804,
           'hi': 100.0,
           'label': 'ATP 250/500 (A)',
           'level': 'A',
           'lo': 0.0,
           'mean_gap': 44.9,
           'mean_p_fav': 0.5679,
           'n': 2901,
           'period': 'validación 2018-2021',
           'share': 0.3435},
          {'bin': '100–200',
           'brier_elo': 0.21891,
           'brier_ens': 0.21788,
           'fav_win_rate': 0.6754,
           'gain_brier': 0.001022,
           'hi': 200.0,
           'label': 'ATP 250/500 (A)',
           'level': 'A',
           'lo': 100.0,
           'mean_gap': 141.8,
           'mean_p_fav': 0.6767,
           'n': 1220,
           'period': 'validación 2018-2021',
           'share': 0.1445},
          {'bin': '200+',
           'brier_elo': 0.15323,
           'brier_ens': 0.15179,
           'fav_win_rate': 0.8093,
           'gain_brier': 0.001444,
           'hi': None,
           'label': 'ATP 250/500 (A)',
           'level': 'A',
           'lo': 200.0,
           'mean_gap': 273.0,
           'mean_p_fav': 0.7944,
           'n': 561,
           'period': 'validación 2018-2021',
           'share': 0.0664},
          {'bin': '0–100',
           'brier_elo': 0.24551,
           'brier_ens': 0.24413,
           'fav_win_rate': 0.5876,
           'gain_brier': 0.001379,
           'hi': 100.0,
           'label': 'Otros (D/F/O)',
           'level': 'X',
           'lo': 0.0,
           'mean_gap': 42.9,
           'mean_p_fav': 0.5651,
           'n': 194,
           'period': 'validación 2018-2021',
           'share': 0.023},
          {'bin': '100–200',
           'brier_elo': 0.20449,
           'brier_ens': 0.20695,
           'fav_win_rate': 0.7176,
           'gain_brier': -0.00246,
           'hi': 200.0,
           'label': 'Otros (D/F/O)',
           'level': 'X',
           'lo': 100.0,
           'mean_gap': 147.4,
           'mean_p_fav': 0.6883,
           'n': 85,
           'period': 'validación 2018-2021',
           'share': 0.0101},
          {'bin': '200+',
           'brier_elo': 0.08812,
           'brier_ens': 0.09226,
           'fav_win_rate': 0.9032,
           'gain_brier': -0.004143,
           'hi': None,
           'label': 'Otros (D/F/O)',
           'level': 'X',
           'lo': 200.0,
           'mean_gap': 293.2,
           'mean_p_fav': 0.8143,
           'n': 62,
           'period': 'validación 2018-2021',
           'share': 0.0073}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'totals': {'test 2022-2026': 11287, 'validación 2018-2021': 8445},
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _level(code):
    return code if code in ("G", "M", "A") else "X"


def _rows(entries, period):
    out = []
    for code, label in LEVELS:
        for lo, hi, bin_label in BINS:
            sel = [e for e in entries
                   if _level(e[4]) == code
                   and lo <= elo_gap(e[0]) < hi]
            if not sel:
                continue
            n = len(sel)
            p_ens = [grand_prob(e[0], e[1], e[2], FROZEN)
                     for e in sel]
            brier_ens = sum((p - 1.0) ** 2 for p in p_ens) / n
            brier_elo = sum((e[0] - 1.0) ** 2 for e in sel) / n
            out.append({
                "period": period, "level": code, "label": label,
                "bin": bin_label, "lo": lo,
                "hi": None if hi == float("inf") else hi,
                "n": n, "share": round(n / len(entries), 4),
                "mean_gap": round(
                    sum(elo_gap(e[0]) for e in sel) / n, 1),
                "fav_win_rate": round(
                    sum(1 for p in p_ens if p >= 0.5) / n, 4),
                "mean_p_fav": round(
                    sum(max(p, 1.0 - p) for p in p_ens) / n, 4),
                "brier_ens": round(brier_ens, 5),
                "brier_elo": round(brier_elo, 5),
                "gain_brier": round(brier_elo - brier_ens, 6)})
    return out


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_meta(rows)
    out, totals = [], {}
    for period, key in PERIODS:
        out.extend(_rows(data[key], period))
        totals[period] = len(data[key])
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": out, "totals": totals}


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
        "totals": data["totals"], "rows": data["rows"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=2):
    """Celda real del test nivel x brecha (0-11; 2=G 200+)."""
    rows = [r for r in REAL.get("rows", [])
            if r["period"] == "test 2022-2026"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("celda fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "all_rows": REAL["rows"], "totals": REAL["totals"]}
