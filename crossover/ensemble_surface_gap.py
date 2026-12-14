"""Ensamble por superficie x brecha Elo (ola 32), real.

La ola 24 repartió por superficie y la 30 por brecha, la
31 cruzó nivel x brecha; aquí se cruzan superficie
(dura/arcilla/hierba) x brecha (0-100/100-200/200+, los
tramos de la ola 31, sin re-elegir pesos 0,50/0,05/0,45
ni tramos tras verlos) en la misma muestra común ATP
(Sackmann CC BY-NC-SA 4.0, caché hermana, corte
2026-05-25, 31.860 partidos), test 2022-2026 (n=11.287)
y validación 2018-2021 (n=8.445).

Titular: en brecha 0-100 el ensamble gana en las tres
superficies en ambos periodos (+0,0021 a +0,0037 de
Brier); la dura gana en sus seis celdas. Donde pierde es
con favorito claro fuera de dura: hierba 100-200 pierde
-0,004285 en test (n=309; predice 68,2 % al favorito, que
gana 74,8 %) y -0,002942 en validación (n=221), y arcilla
200+ pierde -0,001954 (n=558) y -0,001102 (n=319): el
ensamble es tímido con el favorito donde la superficie ya
premia al especialista. Confusores declarados: hierba es
corta y estacional (celdas chicas, sin intervalos por
celda) y superficie se correlaciona con nivel/formato.
Regenerable:
python3 -m crossover --export-surface-gap docs/data/ensemble_surface_gap.json
"""
import json

from .elo_mov import set_margin
from .ensemble_breakdown import _collect_meta
from .ensemble_elo_gap import elo_gap
from .ensemble_weights_by_year import FROZEN
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

SURFACES = (("Hard", "Dura"), ("Clay", "Arcilla"),
            ("Grass", "Hierba"))
BINS = ((0.0, 100.0, "0–100"), (100.0, 200.0, "100–200"),
        (200.0, float("inf"), "200+"))
PERIODS = (("test 2022-2026", "test"),
           ("validación 2018-2021", "val"))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-surface-gap (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'rows': [{'bin': '0–100',
           'brier_elo': 0.24576,
           'brier_ens': 0.24279,
           'fav_win_rate': 0.5658,
           'gain_brier': 0.002971,
           'hi': 100.0,
           'label': 'Dura',
           'lo': 0.0,
           'mean_gap': 47.9,
           'mean_p_fav': 0.5679,
           'n': 3261,
           'period': 'test 2022-2026',
           'share': 0.2889,
           'surface': 'Hard'},
          {'bin': '100–200',
           'brier_elo': 0.21175,
           'brier_ens': 0.21096,
           'fav_win_rate': 0.6909,
           'gain_brier': 0.000793,
           'hi': 200.0,
           'label': 'Dura',
           'lo': 100.0,
           'mean_gap': 145.1,
           'mean_p_fav': 0.674,
           'n': 1977,
           'period': 'test 2022-2026',
           'share': 0.1752,
           'surface': 'Hard'},
          {'bin': '200+',
           'brier_elo': 0.14717,
           'brier_ens': 0.14592,
           'fav_win_rate': 0.8144,
           'gain_brier': 0.001254,
           'hi': None,
           'label': 'Dura',
           'lo': 200.0,
           'mean_gap': 293.8,
           'mean_p_fav': 0.7978,
           'n': 1406,
           'period': 'test 2022-2026',
           'share': 0.1246,
           'surface': 'Hard'},
          {'bin': '0–100',
           'brier_elo': 0.24422,
           'brier_ens': 0.24211,
           'fav_win_rate': 0.5631,
           'gain_brier': 0.002109,
           'hi': 100.0,
           'label': 'Arcilla',
           'lo': 0.0,
           'mean_gap': 46.2,
           'mean_p_fav': 0.574,
           'n': 2028,
           'period': 'test 2022-2026',
           'share': 0.1797,
           'surface': 'Clay'},
          {'bin': '100–200',
           'brier_elo': 0.21655,
           'brier_ens': 0.21376,
           'fav_win_rate': 0.6801,
           'gain_brier': 0.002791,
           'hi': 200.0,
           'label': 'Arcilla',
           'lo': 100.0,
           'mean_gap': 141.4,
           'mean_p_fav': 0.6759,
           'n': 944,
           'period': 'test 2022-2026',
           'share': 0.0836,
           'surface': 'Clay'},
          {'bin': '200+',
           'brier_elo': 0.1316,
           'brier_ens': 0.13356,
           'fav_win_rate': 0.8423,
           'gain_brier': -0.001954,
           'hi': None,
           'label': 'Arcilla',
           'lo': 200.0,
           'mean_gap': 285.6,
           'mean_p_fav': 0.8008,
           'n': 558,
           'period': 'test 2022-2026',
           'share': 0.0494,
           'surface': 'Clay'},
          {'bin': '0–100',
           'brier_elo': 0.24141,
           'brier_ens': 0.23843,
           'fav_win_rate': 0.5948,
           'gain_brier': 0.002973,
           'hi': 100.0,
           'label': 'Hierba',
           'lo': 0.0,
           'mean_gap': 47.4,
           'mean_p_fav': 0.5731,
           'n': 654,
           'period': 'test 2022-2026',
           'share': 0.0579,
           'surface': 'Grass'},
          {'bin': '100–200',
           'brier_elo': 0.19025,
           'brier_ens': 0.19453,
           'fav_win_rate': 0.7476,
           'gain_brier': -0.004285,
           'hi': 200.0,
           'label': 'Hierba',
           'lo': 100.0,
           'mean_gap': 142.3,
           'mean_p_fav': 0.6815,
           'n': 309,
           'period': 'test 2022-2026',
           'share': 0.0274,
           'surface': 'Grass'},
          {'bin': '200+',
           'brier_elo': 0.10769,
           'brier_ens': 0.10925,
           'fav_win_rate': 0.8733,
           'gain_brier': -0.001551,
           'hi': None,
           'label': 'Hierba',
           'lo': 200.0,
           'mean_gap': 275.9,
           'mean_p_fav': 0.8054,
           'n': 150,
           'period': 'test 2022-2026',
           'share': 0.0133,
           'surface': 'Grass'},
          {'bin': '0–100',
           'brier_elo': 0.24378,
           'brier_ens': 0.24052,
           'fav_win_rate': 0.5752,
           'gain_brier': 0.003257,
           'hi': 100.0,
           'label': 'Dura',
           'lo': 0.0,
           'mean_gap': 46.2,
           'mean_p_fav': 0.5678,
           'n': 2674,
           'period': 'validación 2018-2021',
           'share': 0.3166,
           'surface': 'Hard'},
          {'bin': '100–200',
           'brier_elo': 0.2123,
           'brier_ens': 0.21216,
           'fav_win_rate': 0.6903,
           'gain_brier': 0.000137,
           'hi': 200.0,
           'label': 'Dura',
           'lo': 100.0,
           'mean_gap': 143.8,
           'mean_p_fav': 0.6764,
           'n': 1492,
           'period': 'validación 2018-2021',
           'share': 0.1767,
           'surface': 'Hard'},
          {'bin': '200+',
           'brier_elo': 0.1372,
           'brier_ens': 0.13646,
           'fav_win_rate': 0.8306,
           'gain_brier': 0.000745,
           'hi': None,
           'label': 'Dura',
           'lo': 200.0,
           'mean_gap': 286.5,
           'mean_p_fav': 0.803,
           'n': 986,
           'period': 'validación 2018-2021',
           'share': 0.1168,
           'surface': 'Hard'},
          {'bin': '0–100',
           'brier_elo': 0.24686,
           'brier_ens': 0.24368,
           'fav_win_rate': 0.5712,
           'gain_brier': 0.003184,
           'hi': 100.0,
           'label': 'Arcilla',
           'lo': 0.0,
           'mean_gap': 45.1,
           'mean_p_fav': 0.5712,
           'n': 1488,
           'period': 'validación 2018-2021',
           'share': 0.1762,
           'surface': 'Clay'},
          {'bin': '100–200',
           'brier_elo': 0.21336,
           'brier_ens': 0.21172,
           'fav_win_rate': 0.6889,
           'gain_brier': 0.001647,
           'hi': 200.0,
           'label': 'Arcilla',
           'lo': 100.0,
           'mean_gap': 142.4,
           'mean_p_fav': 0.6808,
           'n': 630,
           'period': 'validación 2018-2021',
           'share': 0.0746,
           'surface': 'Clay'},
          {'bin': '200+',
           'brier_elo': 0.11127,
           'brier_ens': 0.11238,
           'fav_win_rate': 0.8683,
           'gain_brier': -0.001102,
           'hi': None,
           'label': 'Arcilla',
           'lo': 200.0,
           'mean_gap': 294.2,
           'mean_p_fav': 0.8124,
           'n': 319,
           'period': 'validación 2018-2021',
           'share': 0.0378,
           'surface': 'Clay'},
          {'bin': '0–100',
           'brier_elo': 0.2399,
           'brier_ens': 0.23617,
           'fav_win_rate': 0.5981,
           'gain_brier': 0.003734,
           'hi': 100.0,
           'label': 'Hierba',
           'lo': 0.0,
           'mean_gap': 44.8,
           'mean_p_fav': 0.575,
           'n': 525,
           'period': 'validación 2018-2021',
           'share': 0.0622,
           'surface': 'Grass'},
          {'bin': '100–200',
           'brier_elo': 0.20359,
           'brier_ens': 0.20653,
           'fav_win_rate': 0.7195,
           'gain_brier': -0.002942,
           'hi': 200.0,
           'label': 'Hierba',
           'lo': 100.0,
           'mean_gap': 140.8,
           'mean_p_fav': 0.6892,
           'n': 221,
           'period': 'validación 2018-2021',
           'share': 0.0262,
           'surface': 'Grass'},
          {'bin': '200+',
           'brier_elo': 0.10969,
           'brier_ens': 0.1061,
           'fav_win_rate': 0.8727,
           'gain_brier': 0.00359,
           'hi': None,
           'label': 'Hierba',
           'lo': 200.0,
           'mean_gap': 275.7,
           'mean_p_fav': 0.8104,
           'n': 110,
           'period': 'validación 2018-2021',
           'share': 0.013,
           'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'totals': {'test 2022-2026': 11287, 'validación 2018-2021': 8445},
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _rows(entries, period):
    out = []
    for code, label in SURFACES:
        for lo, hi, bin_label in BINS:
            sel = [e for e in entries
                   if e[3] == code
                   and lo <= elo_gap(e[0]) < hi]
            if not sel:
                continue
            n = len(sel)
            p_ens = [grand_prob(e[0], e[1], e[2], FROZEN)
                     for e in sel]
            brier_ens = sum((p - 1.0) ** 2 for p in p_ens) / n
            brier_elo = sum((e[0] - 1.0) ** 2 for e in sel) / n
            out.append({
                "period": period, "surface": code,
                "label": label, "bin": bin_label, "lo": lo,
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


def analyze(index=7):
    """Celda real del test superficie x brecha (0-8; 7=hierba 100-200)."""
    rows = [r for r in REAL.get("rows", [])
            if r["period"] == "test 2022-2026"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("celda fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "all_rows": REAL["rows"], "totals": REAL["totals"]}
