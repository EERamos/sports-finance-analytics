"""Ensamble por brecha de Elo (ola 30), real.

La ola 25 repartió el error por fuerza del favorito (p del
ensamble); aquí el eje es la brecha de Elo mezclada (general +
superficie) que entra al ensamble, en tramos 0-25, 25-50,
50-100, 100-200, 200-300 y 300+ puntos, con los pesos
congelados (0,50/0,05/0,45) en la misma muestra común ATP
(Sackmann CC BY-NC-SA 4.0, caché hermana, corte 2026-05-25,
31.860 partidos). Descriptivo: sin re-elegir pesos ni tramos.

Titular en test 2022-2026 (n=11.287): la ganancia del
ensamble contra el Elo solo vive en brechas chicas y medias
(+0,0036 de Brier en 0-25 y 50-100, +0,0009 en 100-300) y
se invierte en 300+ (n=721): ganancia -0,0013 de Brier y
-0,0061 de log-loss, igual que en validación (-0,0010).
Ahí el ensamble es tímido: predice 86,3 % al favorito y este
gana 89,7 %, mientras el Elo solo dice 89,6 %. En partidos
parejos pasa lo contrario: el Elo casi no discrimina
(p favorito 51,8 %) y ranking + saque/resto aportan.
Límites: favorito definido por p del ensamble >= 50 %;
brecha derivada de p_elo (400*log10(p/(1-p))); tramo 300+
chico; sin intervalos por tramo. Regenerable:
python3 -m crossover --export-elo-gap docs/data/ensemble_elo_gap.json
"""
import json
import math

from .elo_mov import set_margin
from .ensemble_weights_by_year import FROZEN, _collect_by_year
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

BINS = ((0.0, 25.0, "0–25"), (25.0, 50.0, "25–50"),
        (50.0, 100.0, "50–100"), (100.0, 200.0, "100–200"),
        (200.0, 300.0, "200–300"), (300.0, float("inf"), "300+"))
PERIODS = (("test 2022-2026", range(2022, 2027)),
           ("validación 2018-2021", range(2018, 2022)))

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-elo-gap (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'rows': [{'bin': '0–25',
           'brier_elo': 0.24974,
           'brier_ens': 0.24612,
           'calibration_gap': 0.003,
           'fav_win_rate': 0.5412,
           'gain_brier': 0.003619,
           'gain_log_loss': 0.007304,
           'hi': 25.0,
           'lo': 0.0,
           'mean_gap': 12.7,
           'mean_p_fav': 0.5381,
           'mean_p_fav_elo': 0.5182,
           'n': 1663,
           'period': 'test 2022-2026',
           'share': 0.1473},
          {'bin': '25–50',
           'brier_elo': 0.24782,
           'brier_ens': 0.24773,
           'calibration_gap': -0.0142,
           'fav_win_rate': 0.5418,
           'gain_brier': 9.3e-05,
           'gain_log_loss': 0.000194,
           'hi': 50.0,
           'lo': 25.0,
           'mean_gap': 37.2,
           'mean_p_fav': 0.5561,
           'mean_p_fav_elo': 0.5534,
           'n': 1554,
           'period': 'test 2022-2026',
           'share': 0.1377},
          {'bin': '50–100',
           'brier_elo': 0.23997,
           'brier_ens': 0.23639,
           'calibration_gap': 0.0008,
           'fav_win_rate': 0.5994,
           'gain_brier': 0.003575,
           'gain_log_loss': 0.007426,
           'hi': 100.0,
           'lo': 50.0,
           'mean_gap': 74.0,
           'mean_p_fav': 0.5986,
           'mean_p_fav_elo': 0.6048,
           'n': 2726,
           'period': 'test 2022-2026',
           'share': 0.2415},
          {'bin': '100–200',
           'brier_elo': 0.2111,
           'brier_ens': 0.21021,
           'calibration_gap': 0.0179,
           'fav_win_rate': 0.6932,
           'gain_brier': 0.000891,
           'gain_log_loss': 0.002078,
           'hi': 200.0,
           'lo': 100.0,
           'mean_gap': 143.8,
           'mean_p_fav': 0.6753,
           'mean_p_fav_elo': 0.6948,
           'n': 3230,
           'period': 'test 2022-2026',
           'share': 0.2862},
          {'bin': '200–300',
           'brier_elo': 0.16553,
           'brier_ens': 0.16454,
           'calibration_gap': 0.0227,
           'fav_win_rate': 0.7889,
           'gain_brier': 0.000987,
           'gain_log_loss': 0.003065,
           'hi': 300.0,
           'lo': 200.0,
           'mean_gap': 241.2,
           'mean_p_fav': 0.7662,
           'mean_p_fav_elo': 0.7991,
           'n': 1393,
           'period': 'test 2022-2026',
           'share': 0.1234},
          {'bin': '300+',
           'brier_elo': 0.09144,
           'brier_ens': 0.09274,
           'calibration_gap': 0.0345,
           'fav_win_rate': 0.8974,
           'gain_brier': -0.001297,
           'gain_log_loss': -0.006071,
           'hi': None,
           'lo': 300.0,
           'mean_gap': 385.4,
           'mean_p_fav': 0.8628,
           'mean_p_fav_elo': 0.8957,
           'n': 721,
           'period': 'test 2022-2026',
           'share': 0.0639},
          {'bin': '0–25',
           'brier_elo': 0.24992,
           'brier_ens': 0.24604,
           'calibration_gap': 0.0107,
           'fav_win_rate': 0.5501,
           'gain_brier': 0.00388,
           'gain_log_loss': 0.007823,
           'hi': 25.0,
           'lo': 0.0,
           'mean_gap': 12.5,
           'mean_p_fav': 0.5394,
           'mean_p_fav_elo': 0.518,
           'n': 1387,
           'period': 'validación 2018-2021',
           'share': 0.1642},
          {'bin': '25–50',
           'brier_elo': 0.24588,
           'brier_ens': 0.2435,
           'calibration_gap': 0.0133,
           'fav_win_rate': 0.5698,
           'gain_brier': 0.002375,
           'gain_log_loss': 0.004872,
           'hi': 50.0,
           'lo': 25.0,
           'mean_gap': 37.3,
           'mean_p_fav': 0.5565,
           'mean_p_fav_elo': 0.5534,
           'n': 1253,
           'period': 'validación 2018-2021',
           'share': 0.1484},
          {'bin': '50–100',
           'brier_elo': 0.23958,
           'brier_ens': 0.23613,
           'calibration_gap': 0.0001,
           'fav_win_rate': 0.5984,
           'gain_brier': 0.003443,
           'gain_log_loss': 0.007215,
           'hi': 100.0,
           'lo': 50.0,
           'mean_gap': 73.3,
           'mean_p_fav': 0.5983,
           'mean_p_fav_elo': 0.6038,
           'n': 2047,
           'period': 'validación 2018-2021',
           'share': 0.2424},
          {'bin': '100–200',
           'brier_elo': 0.21176,
           'brier_ens': 0.21151,
           'calibration_gap': 0.0139,
           'fav_win_rate': 0.6927,
           'gain_brier': 0.000253,
           'gain_log_loss': 0.000869,
           'hi': 200.0,
           'lo': 100.0,
           'mean_gap': 143.2,
           'mean_p_fav': 0.6788,
           'mean_p_fav_elo': 0.694,
           'n': 2343,
           'period': 'validación 2018-2021',
           'share': 0.2774},
          {'bin': '200–300',
           'brier_elo': 0.15636,
           'brier_ens': 0.15499,
           'calibration_gap': 0.0316,
           'fav_win_rate': 0.8049,
           'gain_brier': 0.001362,
           'gain_log_loss': 0.00416,
           'hi': 300.0,
           'lo': 200.0,
           'mean_gap': 240.7,
           'mean_p_fav': 0.7733,
           'mean_p_fav_elo': 0.7986,
           'n': 938,
           'period': 'validación 2018-2021',
           'share': 0.1111},
          {'bin': '300+',
           'brier_elo': 0.07585,
           'brier_ens': 0.0769,
           'calibration_gap': 0.0466,
           'fav_win_rate': 0.9161,
           'gain_brier': -0.001047,
           'gain_log_loss': -0.004469,
           'hi': None,
           'lo': 300.0,
           'mean_gap': 379.2,
           'mean_p_fav': 0.8695,
           'mean_p_fav_elo': 0.8941,
           'n': 477,
           'period': 'validación 2018-2021',
           'share': 0.0565}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'totals': {'test 2022-2026': 11287, 'validación 2018-2021': 8445},
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def elo_gap(p_elo):
    """Brecha Elo mezclada implícita en p_elo, en puntos."""
    if not 0.0 < p_elo < 1.0:
        raise ValueError("p_elo fuera de (0, 1)")
    return abs(400.0 * math.log10(p_elo / (1.0 - p_elo)))


def _bin_rows(period, entries):
    rows = []
    for lo, hi, label in BINS:
        sel = [t for t in entries if lo <= elo_gap(t[0]) < hi]
        if not sel:
            continue
        p_ens = [grand_prob(*t, FROZEN) for t in sel]
        n = len(sel)
        fav_win = sum(1 for p in p_ens if p >= 0.5) / n
        mean_p_fav = sum(max(p, 1.0 - p) for p in p_ens) / n
        mean_p_fav_elo = sum(max(t[0], 1.0 - t[0])
                             for t in sel) / n
        brier_ens = sum((p - 1.0) ** 2 for p in p_ens) / n
        brier_elo = sum((t[0] - 1.0) ** 2 for t in sel) / n
        ll_ens = sum(-math.log(min(max(p, 1e-12), 1.0 - 1e-12))
                     for p in p_ens) / n
        ll_elo = sum(-math.log(t[0]) for t in sel) / n
        rows.append({
            "period": period, "bin": label, "lo": lo,
            "hi": None if hi == float("inf") else hi,
            "n": n, "share": round(n / len(entries), 4),
            "mean_gap": round(sum(elo_gap(t[0]) for t in sel)
                              / n, 1),
            "fav_win_rate": round(fav_win, 4),
            "mean_p_fav": round(mean_p_fav, 4),
            "mean_p_fav_elo": round(mean_p_fav_elo, 4),
            "calibration_gap": round(fav_win - mean_p_fav, 4),
            "brier_ens": round(brier_ens, 5),
            "brier_elo": round(brier_elo, 5),
            "gain_brier": round(brier_elo - brier_ens, 6),
            "gain_log_loss": round(ll_elo - ll_ens, 6)})
    return rows


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_by_year(rows)
    out = []
    totals = {}
    for period, years in PERIODS:
        entries = [t for y in years for t in data[y]]
        out.extend(_bin_rows(period, entries))
        totals[period] = len(entries)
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


def analyze(index=5):
    """Fila real del test por tramo de brecha (0-5)."""
    rows = [r for r in REAL.get("rows", [])
            if r["period"] == "test 2022-2026"]
    if not rows:
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(rows):
        raise ValueError("tramo fuera de la tabla")
    return {"index": index, "row": rows[index], "rows": rows,
            "all_rows": REAL["rows"], "totals": REAL["totals"]}
